#!/usr/bin/env python3
"""drs lead history: never deliver the same lead twice.

Two files live in the history folder THE USER CHOOSES (saved with `folder <path>`; or $DRS_HOME, or --home):
  drs-lead-history.csv  full record for the user to read in Excel or Google Sheets
  drs-lead-index.md     one short line of match keys per lead, for the skill

Commands (all print short results, so the history never has to be read into the chat):
  folder [<path>]                     show the chosen folder, or choose / change it (moves the files)
  check  <candidates.csv>             print candidates already delivered, with the matching key
  check  --site <domain> [...]        quick check of one or more websites
  add    <leads.csv> [more.csv ...] --run "<website> <country>"   record delivered leads
  stats                               totals by country and date, and the file locations
  selftest                            run the built-in tests

Candidate and lead CSVs use the skill's columns (company, website, city, email, phone, whatsapp ...).
Missing columns are fine.
"""
import argparse, csv, datetime, os, re, shutil, sys, tempfile
from collections import Counter
from urllib.parse import urlparse

FREE_MAIL = {"gmail.com", "yahoo.com", "yahoo.co.in", "yahoo.in", "hotmail.com", "outlook.com", "live.com",
             "rediffmail.com", "icloud.com", "aol.com", "protonmail.com", "zoho.com", "ymail.com", "msn.com"}
# platforms and directories: their domain says nothing about which company a lead is
PLATFORMS = ("indiamart.com", "tradeindia.com", "justdial.com", "exportersindia.com", "dial4trade.com", "clutch.co",
             "linkedin.com", "facebook.com", "instagram.com", "youtube.com", "x.com", "twitter.com", "google.com",
             "kompass.com", "europages.com", "zoominfo.com", "tofler.in", "zaubacorp.com", "sulekha.com",
             "yellowpages.in", "textileinfomedia.com", "registerkaro.in", "bizcommunity.com", "wa.me", "whatsapp.com")
LEGAL = r"\b(private|pvt|limited|ltd|llp|inc|incorporated|co|company|corp|corporation|the|and|gmbh|plc|llc|pte|sa|srl|bv)\b"
CSV_COLS = ["date_delivered", "run", "status", "company", "website", "country", "city", "email", "phone",
            "whatsapp", "linkedin_or_social_url", "score", "source_url"]


POINTER = os.path.join(os.path.expanduser("~"), ".drs-folder")  # one line: the folder the user chose


def saved_folder():
    return open(POINTER, encoding="utf-8").read().strip() if os.path.exists(POINTER) else ""


def home(arg=None):
    h = arg or os.environ.get("DRS_HOME") or saved_folder()
    if not h:  # never pick a folder for the user
        sys.exit("NO_FOLDER: no lead history folder chosen yet. Ask the user where to keep it, "
                 "then run: lead_history.py folder \"<path>\"")
    os.makedirs(h, exist_ok=True)
    return h


def set_folder(new):
    """Save the user's chosen folder. Files from the previous folder move with it."""
    new = os.path.abspath(os.path.expanduser(new))
    os.makedirs(new, exist_ok=True)
    old, notes = saved_folder(), []
    if old and os.path.normcase(os.path.abspath(old)) != os.path.normcase(new):
        for f in paths(old) + (os.path.join(old, "drs-pipeline.csv"),):  # the pipeline lives here too
            dest = os.path.join(new, os.path.basename(f))
            if not os.path.exists(f):
                continue
            if os.path.exists(dest):  # never overwrite: the new folder may hold a synced copy
                notes.append(f"Kept the {os.path.basename(f)} already in the new folder; old copy left at {f}")
            else:
                shutil.move(f, dest)
                notes.append(f"Moved {os.path.basename(f)} from {old}")
    with open(POINTER, "w", encoding="utf-8") as fh:
        fh.write(new)
    return "\n".join([f"History folder: {new}"] + notes)


def domain(url):
    url = (url or "").strip().lower()
    if not url:
        return ""
    if "://" not in url:
        url = "http://" + url
    d = urlparse(url).netloc.split("@")[-1].split(":")[0]
    return d[4:] if d.startswith("www.") else d


def phone_key(p):
    digits = re.sub(r"\D", "", p or "")
    return digits[-10:] if len(digits) >= 8 else ""  # last 10 digits ignore +91 / 0 prefixes


def name_key(company, city):
    n = re.sub(LEGAL, " ", (company or "").lower())
    n = re.sub(r"\(.*?\)", " ", n)
    n = re.sub(r"[^a-z0-9]", "", n)
    c = re.sub(r"[^a-z]", "", re.split(r"[,(]", (city or "").lower())[0])
    return f"{n}@{c}" if n else ""


def keys(row):
    """All match keys for one lead. Any shared key means it's the same lead."""
    k = set()
    d = domain(row.get("website"))  # never source_url: it is often a directory page
    if d and not any(d == p or d.endswith("." + p) for p in PLATFORMS):
        k.add("d:" + d)
    for e in re.split(r"[;, ]+", (row.get("email") or "").lower()):
        if "@" in e:
            k.add("e:" + e)
            ed = e.split("@", 1)[1]
            if ed not in FREE_MAIL:
                k.add("d:" + (ed[4:] if ed.startswith("www.") else ed))
    for field in ("phone", "whatsapp"):
        for p in re.split(r"[;,/]+", row.get(field) or ""):
            if phone_key(p):
                k.add("p:" + phone_key(p))
    nk = name_key(row.get("company"), row.get("city"))
    if nk:
        k.add("n:" + nk)
    return k


def paths(h):
    return os.path.join(h, "drs-lead-history.csv"), os.path.join(h, "drs-lead-index.md")


def load_index(h):
    seen = {}
    _, idx = paths(h)
    if os.path.exists(idx):
        for line in open(idx, encoding="utf-8"):
            if line.startswith(("d:", "e:", "p:", "n:")):
                ks, _, label = line.partition(" | ")
                for k in ks.split():
                    seen.setdefault(k, label.strip())
    return seen


def read_rows(f):
    with open(f, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def check(h, rows):
    seen = load_index(h)
    hits = []
    for r in rows:
        match = next((k for k in sorted(keys(r)) if k in seen), None)
        if match:
            hits.append((r.get("company") or r.get("website"), match, seen[match]))
    return hits


def add(h, files, run):
    hist, idx = paths(h)
    seen = load_index(h)
    today = datetime.date.today().isoformat()
    new_csv, new_idx, skipped = [], [], 0
    for f in files:
        status = "incomplete" if "incomplete" in os.path.basename(f) else "active"
        for r in read_rows(f):
            ks = keys(r)
            old = next((seen[k] for k in ks if k in seen), None)
            if not ks or old:
                skipped += 1
                extra = [k for k in ks if k not in seen]
                if old and extra:  # same lead, new details: remember them too
                    for k in extra:
                        seen[k] = old
                    new_idx.append(" ".join(sorted(extra)) + " | " + old)
                continue
            label = f"{r.get('company', '').strip()} | {today}"
            for k in ks:
                seen[k] = label
            new_idx.append(" ".join(sorted(ks)) + " | " + label)
            new_csv.append({c: r.get(c, "") for c in CSV_COLS} | {"date_delivered": today, "run": run, "status": status})
    first, new_index = not os.path.exists(hist), not os.path.exists(idx)
    try:  # open both before writing either, so a locked file leaves both untouched
        fc = open(hist, "a", encoding="utf-8", newline="")
        fi = open(idx, "a", encoding="utf-8")
    except PermissionError:
        sys.exit(f"LOCKED: {hist} or {idx} is open in another program (often Excel). "
                 "Close it, then run add again. Nothing was written.")
    with fc, fi:
        w = csv.DictWriter(fc, CSV_COLS)
        if first:
            w.writeheader()
        w.writerows(new_csv)
        if new_index:
            fi.write("# drs lead index\n\nOne line per delivered lead: match keys, then company and date. "
                     "Written by lead_history.py; don't edit by hand. "
                     "Keys: d: website or email domain, e: email, p: last 10 digits of phone, n: name@city.\n\n")
        fi.writelines(line + "\n" for line in new_idx)
    return len(new_csv), skipped


def stats(h):
    hist, idx = paths(h)
    rows = read_rows(hist) if os.path.exists(hist) else []
    out = [f"Leads delivered: {len(rows)}", f"History (for you): {hist}", f"Index (for the skill): {idx}"]
    if rows:
        out.append("By country: " + ", ".join(f"{c} {n}" for c, n in Counter(r["country"] or "?" for r in rows).most_common()))
        out.append("By date: " + ", ".join(f"{d} {n}" for d, n in sorted(Counter(r["date_delivered"] for r in rows).items())))
    return "\n".join(out)


def selftest():
    with tempfile.TemporaryDirectory() as t:
        a = os.path.join(t, "leads.csv")
        with open(a, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, ["company", "website", "city", "email", "phone", "country"])
            w.writeheader()
            w.writerow(dict(company="Acme Pumps Pvt Ltd", website="https://www.acmepumps.example/", city="Coimbatore",
                            email="info@acmepumps.example", phone="+91 98765 43210", country="India"))
            w.writerow(dict(company="Small Shop", website="", city="Pune", email="smallshop@gmail.com",
                            phone="", country="India"))
        assert add(t, [a], "test") == (2, 0)
        assert add(t, [a], "test") == (0, 2), "re-adding the same leads must add nothing"
        cases = [
            (dict(website="acmepumps.example"), True),                         # same domain, other format
            (dict(email="sales@acmepumps.example"), True),                     # same email domain
            (dict(phone="09876543210"), True),                              # same phone, local format
            (dict(company="ACME PUMPS PRIVATE LIMITED", city="Coimbatore, TN"), True),  # same name + city
            (dict(email="other@gmail.com"), False),                         # free mail domain isn't a match
            (dict(company="Acme Pumps", city="Pune"), False),              # same name, other city
            (dict(email="smallshop@gmail.com"), True),                      # exact free-mail address is
        ]
        for row, expected in cases:
            assert bool(check(t, [row])) == expected, (row, expected)
        assert "Leads delivered: 2" in stats(t)
        # directory pages must not make different companies look the same
        b = os.path.join(t, "dir.csv")
        with open(b, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, ["company", "website", "source_url", "city"])
            w.writeheader()
            w.writerow(dict(company="Alpha Works", website="", source_url="https://m.indiamart.com/alpha", city="Pune"))
            w.writerow(dict(company="Beta Works", website="https://m.indiamart.com/beta", source_url="", city="Pune"))
        assert add(t, [b], "test") == (2, 0), "two different directory-listed companies are two leads"
        # a repeat found by name must also teach the index its website
        c = os.path.join(t, "again.csv")
        with open(c, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, ["company", "website", "city"])
            w.writeheader()
            w.writerow(dict(company="Alpha Works Pvt Ltd", website="alphaworks.in", city="Pune"))
        assert add(t, [c], "test") == (0, 1)
        assert check(t, [dict(website="https://www.alphaworks.in/contact")]), "website learned from a repeat"
        # choosing a folder: saved, and files move with it; never overwrites
        global POINTER
        real, POINTER = POINTER, os.path.join(t, "pointer")
        try:
            assert saved_folder() == ""
            set_folder(t)
            moved = os.path.join(t, "synced")
            assert "Moved drs-lead-history.csv" in set_folder(moved) and saved_folder() == moved
            assert check(moved, [dict(website="acmepumps.example")]), "history works from the new folder"
            open(os.path.join(t, "drs-lead-index.md"), "w").close()
            assert "Kept the drs-lead-index.md" in set_folder(t), "an existing file in the new folder is never overwritten"
        finally:
            POINTER = real
    return "selftest passed"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--home", help="history folder for this command only (else the chosen folder, or $DRS_HOME)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check"); c.add_argument("files", nargs="*"); c.add_argument("--site", nargs="*", default=[])
    a = sub.add_parser("add"); a.add_argument("files", nargs="+"); a.add_argument("--run", default="")
    sub.add_parser("stats"); sub.add_parser("selftest")
    fo = sub.add_parser("folder"); fo.add_argument("path", nargs="?")
    o = ap.parse_args()
    if o.cmd == "selftest":
        print(selftest()); return
    if o.cmd == "folder":
        print(set_folder(o.path) if o.path else (f"History folder: {saved_folder()}" if saved_folder()
              else "NO_FOLDER: no lead history folder chosen yet.")); return
    h = home(o.home)
    if o.cmd == "check":
        rows = [dict(website=s) for s in o.site] + [r for f in o.files for r in read_rows(f)]
        hits = check(h, rows)
        print(f"{len(hits)} of {len(rows)} already delivered")
        for name, key, label in hits:
            print(f"- {name}  (matches {key}, delivered: {label})")
    elif o.cmd == "add":
        n, s = add(h, o.files, o.run)
        print(f"Added {n} new leads to history; skipped {s} already there. Folder: {h}")
    else:
        print(stats(h))


if __name__ == "__main__":
    main()
