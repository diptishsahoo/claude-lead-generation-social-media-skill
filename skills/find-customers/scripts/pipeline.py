#!/usr/bin/env python3
"""drs pipeline: track each lead from first message to won or lost, and list what to do today.

One file, drs-pipeline.csv, in the same folder as the lead history (the folder the user chose;
see lead_history.py folder). It opens in Excel or Google Sheets.

Stages: new, contacted, replied, meeting, proposal, won, lost, nurture (said "not now").

Commands (short output, so the pipeline never has to be read into the chat):
  add <leads.csv> [...] --run "<label>"      add leads as "new" (skips ones already in the pipeline)
  add --company "<name>" [--channel instagram --social <url or @handle> --email --phone --whatsapp
      --city --note]                          add one lead, for example someone who messaged on social media
  set "<company, website or email>" --stage <stage> [--next YYYY-MM-DD|+N] [--note "..."]
                                              move a lead; the next follow-up date is set for you
  today [--new 10]                            what to do today, most urgent first
  stats                                       leads per stage and conversion rates
  selftest                                    run the built-in tests
"""
import argparse, csv, datetime, os, sys, tempfile
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lead_history as lh  # noqa: E402  same folder logic and match keys as the lead history

FILE = "drs-pipeline.csv"
COLS = ["company", "website", "city", "segment", "contact_name", "email", "phone", "whatsapp", "social", "channel",
        "stage", "touches", "last_contact", "next_date", "next_action", "notes", "source", "added"]
STAGES = ["new", "contacted", "replied", "meeting", "proposal", "won", "lost", "nurture"]
ORDER = {"replied": 0, "meeting": 1, "proposal": 2, "contacted": 3, "won": 4, "nurture": 5, "new": 6}
TODAY = datetime.date.today


def path(h):
    return os.path.join(h, FILE)


def load(h):
    return lh.read_rows(path(h)) if os.path.exists(path(h)) else []


def save(h, rows):
    """Write to a temp file, then swap it in: a crash or a locked file never leaves a half-written pipeline."""
    tmp = path(h) + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, COLS, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    try:
        os.replace(tmp, path(h))
    except PermissionError:
        os.remove(tmp)
        sys.exit(f"LOCKED: {path(h)} is open in another program (often Excel). Close it, then run again. "
                 "Nothing was written.")


def social_key(row):
    s = (row.get("social") or row.get("linkedin_or_social_url") or "").strip().lower().rstrip("/")
    return {"s:" + s.split("?")[0]} if s else set()


def all_keys(row):
    return lh.keys(row) | social_key(row)


def day(d):
    return (TODAY() + datetime.timedelta(days=d)).isoformat()


def add(h, new_rows, run):
    rows = load(h)
    seen = set().union(*(all_keys(r) for r in rows)) if rows else set()
    added = skipped = 0
    for r in new_rows:
        ks = all_keys(r)
        if not ks or ks & seen:
            skipped += 1
            continue
        seen |= ks
        rows.append({c: r.get(c, "") for c in COLS} | {
            "segment": r.get("segment") or r.get("industry", ""),
            "social": r.get("social") or r.get("linkedin_or_social_url", ""),
            "stage": "new", "touches": "0", "next_date": TODAY().isoformat(), "next_action": "Send first message",
            "source": run or r.get("source", ""), "added": TODAY().isoformat()})
        added += 1
    save(h, rows)
    return added, skipped


def find(rows, query):
    q = query.strip().lower()
    qk = lh.keys({"website": q} if "." in q and "@" not in q and " " not in q else {}) | (
        {"e:" + q} if "@" in q and not q.startswith("@") else set())
    hits = [r for r in rows if (qk and qk & all_keys(r)) or q in (r.get("company") or "").lower()
            or q == (r.get("social") or "").lower().rstrip("/")]
    return hits


def set_stage(h, query, stage, nxt=None, note=""):
    if stage not in STAGES:
        sys.exit(f"Unknown stage '{stage}'. Use one of: {', '.join(STAGES)}")
    rows = load(h)
    hits = find(rows, query)
    if len(hits) != 1:
        names = "; ".join(r["company"] for r in hits[:8]) or "none"
        sys.exit(f"{len(hits)} leads match '{query}' ({names}). Use the website or email to pick one.")
    r = hits[0]
    touches = int(r.get("touches") or 0)
    if stage == "contacted":
        touches += 1
        r["last_contact"] = TODAY().isoformat()
        # cadence: first message, follow-up on day 3, last follow-up on day 7, then rest for 90 days
        plan = {1: (3, "Follow-up 2: new angle (a useful tip)"), 2: (4, "Follow-up 3: proof or a polite close")}
        if touches in plan:
            d, action = plan[touches]
        else:
            stage, d, action = "nurture", 90, "Check in again: new reason to talk"
    else:
        d, action = {"new": (0, "Send first message"), "replied": (0, "Answer the reply (drs-reply)"),
                     "meeting": (1, "Prepare for the meeting"), "proposal": (3, "Follow up on the proposal"),
                     "won": (30, "Ask for a testimonial and a referral"), "lost": (None, ""),
                     "nurture": (75, "Check in again: new reason to talk")}[stage]
    if nxt:
        r["next_date"] = day(int(nxt[1:])) if nxt.startswith("+") else datetime.date.fromisoformat(nxt).isoformat()
    else:
        r["next_date"] = "" if d is None else day(d)
    r.update(stage=stage, touches=str(touches), next_action=action)
    if note:
        r["notes"] = (r.get("notes", "") + f" [{TODAY().isoformat()}] {note}").strip()
    save(h, rows)
    return f"{r['company']}: {stage}" + (f", next {r['next_date']}: {action}" if r["next_date"] else "")


def today(h, new_limit=10):
    now = TODAY().isoformat()
    due = [r for r in load(h) if r.get("stage") not in ("lost", "") and r.get("next_date") and r["next_date"] <= now]
    fresh = [r for r in due if r["stage"] == "new"]
    rest = sorted((r for r in due if r["stage"] != "new"), key=lambda r: (ORDER.get(r["stage"], 9), r["next_date"]))
    out = [f"Today {now}: {len(rest)} follow-ups and replies due, {len(fresh)} new leads not contacted yet"]
    for r in rest + fresh[:new_limit]:
        contact = r.get("email") or r.get("whatsapp") or r.get("phone") or r.get("social") or ""
        late = f" (due {r['next_date']})" if r["next_date"] < now else ""
        out.append(f"- [{r['stage']}] {r['company']}: {r['next_action']}{late} | {contact}")
    if len(fresh) > new_limit:
        out.append(f"...and {len(fresh) - new_limit} more new leads")
    return "\n".join(out)


def stats(h):
    rows = load(h)
    c = Counter(r.get("stage") for r in rows)
    reached = sum(c[s] for s in STAGES if s != "new")

    def pct(n):
        return f"{100 * n / reached:.0f}%" if reached else "-"
    replied = sum(c[s] for s in ("replied", "meeting", "proposal", "won"))
    meetings = sum(c[s] for s in ("meeting", "proposal", "won"))
    return "\n".join([
        f"Pipeline: {len(rows)} leads ({path(h)})",
        "By stage: " + ", ".join(f"{s} {c[s]}" for s in STAGES if c[s]),
        f"Of {reached} contacted: replied {pct(replied)}, meeting {pct(meetings)}, won {pct(c['won'])}"
        " (leads that said 'not now' or 'no' count as contacted, not replied)"])


def selftest():
    global TODAY
    real = TODAY
    with tempfile.TemporaryDirectory() as t:
        TODAY = lambda: datetime.date(2030, 1, 1)  # noqa: E731
        try:
            leads = [dict(company="Acme Pumps Pvt Ltd", website="acmepumps.example", city="Pune", industry="pumps",
                          email="info@acmepumps.example"),
                     dict(company="Beta Tools", website="betatools.example", city="Pune", email="sales@betatools.example")]
            assert add(t, leads, "test") == (2, 0)
            assert add(t, leads, "test") == (0, 2), "a lead already in the pipeline is not added twice"
            assert add(t, [dict(company="Gamma Cafe", social="https://instagram.com/gammacafe", channel="instagram")],
                       "dm") == (1, 0)
            assert "3 new leads" in today(t)
            assert "next 2030-01-04" in set_stage(t, "acmepumps.example", "contacted")
            assert "next 2030-01-05" in set_stage(t, "info@acmepumps.example", "contacted")
            assert "nurture, next 2030-04-01" in set_stage(t, "Acme", "contacted"), "3 messages, no reply: rest 90 days"
            assert "next 2030-01-01" in set_stage(t, "Beta", "replied", note="asked for price")
            assert "asked for price" in load(t)[1]["notes"]
            assert "next 2030-01-11" in set_stage(t, "Beta", "meeting", nxt="+10")
            out = today(t)
            assert "Gamma Cafe" in out and "Beta" not in out and "Acme" not in out
            assert "lost" in set_stage(t, "https://instagram.com/gammacafe", "lost")
            try:
                set_stage(t, "nothing-like-this", "won")
                raise AssertionError("an unknown lead must stop with a message")
            except SystemExit as e:
                assert "0 leads match" in str(e)
            assert "won 0%" in stats(t) and "meeting 33%" in stats(t)
        finally:
            TODAY = real
    return "selftest passed"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--home", help="folder for this command only (else the folder chosen for the lead history)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add")
    a.add_argument("files", nargs="*"); a.add_argument("--run", default="")
    for f in ("company", "website", "city", "segment", "contact_name", "email", "phone", "whatsapp", "social",
              "channel", "note"):
        a.add_argument("--" + f, default="")
    s = sub.add_parser("set")
    s.add_argument("lead"); s.add_argument("--stage", required=True); s.add_argument("--next"); s.add_argument("--note", default="")
    tdy = sub.add_parser("today"); tdy.add_argument("--new", type=int, default=10)
    sub.add_parser("stats"); sub.add_parser("selftest")
    o = ap.parse_args()
    if o.cmd == "selftest":
        print(selftest()); return
    h = lh.home(o.home)
    if o.cmd == "add":
        rows = [r for f in o.files for r in lh.read_rows(f)]
        if o.company:
            rows.append({k: getattr(o, k) for k in ("company", "website", "city", "segment", "contact_name", "email",
                                                    "phone", "whatsapp", "social", "channel")} | {"notes": o.note})
        if not rows:
            sys.exit("Nothing to add: give a leads CSV or --company.")
        n, sk = add(h, rows, o.run)
        print(f"Added {n} leads to the pipeline as 'new'; skipped {sk} already there. File: {path(h)}")
    elif o.cmd == "set":
        print(set_stage(h, o.lead, o.stage, o.next, o.note))
    elif o.cmd == "today":
        print(today(h, o.new))
    else:
        print(stats(h))


if __name__ == "__main__":
    main()
