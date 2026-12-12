# Pipeline, daily list and replies

The skill finds leads; sales come from following up and answering well. This guide covers `drs-pipeline`, `drs-today` and `drs-reply`.

## The pipeline file

`drs-pipeline.csv` lives in the same folder as the lead history (the folder the user chose). It opens in Excel. Manage it only with `scripts/pipeline.py`, which prints short results, so the file never has to be read into the chat. If it prints `LOCKED`, ask the user to close the file (usually open in Excel) and run the command again.

| Stage | Meaning | Next step the script sets |
|---|---|---|
| `new` | Found, not contacted yet | Send the first message today |
| `contacted` | Message sent | 1st: follow up in 3 days. 2nd: last follow-up 4 days later. 3rd with no reply: moves to `nurture` for 90 days |
| `replied` | They answered | Answer today |
| `meeting` | Call or demo booked | Prepare the day before (or the date given) |
| `proposal` | Quote or proposal sent | Follow up in 3 days |
| `won` | Paying customer | In 30 days, ask for a testimonial and a referral |
| `lost` | Said no, or asked not to be contacted | Nothing |
| `nurture` | "Not now" | Check in again in about 75 days, with a new reason |

Commands:
- After a run: `python scripts/pipeline.py add leads.csv --run "<website> <country>"`. Only `leads.csv`, not the incomplete file.
- A lead from a social DM or comment: `python scripts/pipeline.py add --company "<name or @handle>" --channel instagram --social <profile url> --note "<what they asked>"`.
- When the user sends a message, gets a reply and so on: `python scripts/pipeline.py set "<company, website or email>" --stage <stage> [--note "..."] [--next YYYY-MM-DD or +N]`.
- `today` and `stats` as below.

In tools without a script runner, give the user the updated `drs-pipeline.csv` to save, and ask them to attach it next time.

## `drs-today`

Run `python scripts/pipeline.py today`, then for each line:
- `replied`: draft the answer (see `drs-reply` below).
- `meeting`: give a short call brief: who they are, what they make, the signal found, 5 questions to ask, the 3 points to show, and the next step to propose.
- `contacted`: draft the follow-up from the lead's segment sequence in `outreach.md` (follow-up 2 is a useful tip, follow-up 3 is proof or a polite close). Keep it in the same email thread.
- `proposal`: a short check-in that answers the most likely worry (price, time, switching effort).
- `won`: a request for a testimonial and a referral.
- `nurture`: look for a new reason to talk (a new timing signal, a product update, a seasonal deadline) before writing.
- `new`: the first message from `outreach.md`.

Show the list with the drafts, then remind the user to mark each one done with `set ... --stage contacted` once sent, or offer to do it when they confirm.

## `drs-reply`

The user pastes a reply from email, WhatsApp, Instagram, Facebook, X or LinkedIn (a DM or a comment).

1. **Sort it** into one of:
   - **Interested:** asks for price, a demo, details.
   - **Question:** wants to know something first.
   - **Objection:** price, "we already use X", "no time", "not the right person", "send details".
   - **Not now:** timing, budget later.
   - **No / unsubscribe:** not interested, stop, remove me.
   - **Out of office or auto-reply.**
2. **Draft the answer**, in the language and tone of the reply. Keep it shorter than their message plus three lines, answer what they asked first, and end with one clear next step (a time for a call, a trial link, a price list).
3. **Objection answers** come from the user's own website and the business summary: never invent features, prices, customers or results. If an answer needs a fact the site doesn't give, ask the user.
   - Price: the cost of the problem today, the free plan or trial, and paying per module or user.
   - "We already use X": one specific difference from X, and an easy way to try it next to X.
   - "Not the right person": thank them and ask who is.
   - "Send details": a short summary plus one question that keeps the conversation going.
4. **Update the pipeline:** interested, question or objection → `replied`; a call agreed → `meeting`; not now → `nurture`; no or unsubscribe → `lost`, with a note. **An unsubscribe request is final:** say so, and never draft another message to that lead.
5. For a social media DM or comment from someone not yet in the pipeline, add them with `add --company ... --channel ...` first.

The skill never sends anything. The user sends the reply and confirms.
