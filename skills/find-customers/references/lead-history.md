# Lead history: never deliver the same lead twice

Every lead the skill delivers, in `leads.csv` or `leads-incomplete.csv`, is recorded for life in two files:

| File | For | What's in it |
|---|---|---|
| `drs-lead-history.csv` | The user | Date, run (website and country searched), status, company, website, country, city, email, phone, WhatsApp, social, score, source. Opens in Excel or Google Sheets. |
| `drs-lead-index.md` | The skill | One short line per lead: match keys only, then company and date. Small, so lookups cost very few tokens. |

## Where the files live: the user chooses

**Never pick the folder yourself.** On the first run, `lead_history.py folder` prints `NO_FOLDER`. Then ask the user:

> Where should I keep your lead history? It's what stops you getting the same lead twice, so a folder that syncs is safest. For example:
> 1. A OneDrive, Google Drive or Dropbox folder, such as `C:\Users\<you>\OneDrive\drs`: backed up, and the same history on every computer
> 2. A folder on this computer, such as `D:\Leads\drs`
> 3. Another folder you name
>
> Paste the folder path. If you already have a history from another computer, give the folder that holds `drs-lead-history.csv`.

Then run `python scripts/lead_history.py folder "<path>"`. The choice is saved, so later runs don't ask again. To change it later, the user types `drs-history folder <new path>`; both files move to the new folder, and a history already in the new folder is used, never overwritten.

| Tool | Location | How it stays current |
|---|---|---|
| Claude Code | The folder the user chose | Automatic: the script reads and writes it |
| Claude.ai | Uploaded to the Project, or attached to the chat | At the end of a run, give the user both updated files and ask them to replace the old ones |
| ChatGPT | Attached to the chat | The same: the user downloads both files and attaches them next time |

If no history is found, say so once, and ask: "Is this your first run, or do you have `drs-lead-history.csv` and `drs-lead-index.md` to attach?" Don't block the run if they have none.

## How a match is found

A candidate is a duplicate if **any one** key matches a delivered lead:
- `d:` website domain (`www.` and the path removed), or the email's domain unless it's a free provider such as Gmail or Yahoo
- `e:` exact email address
- `p:` last 10 digits of any phone or WhatsApp number
- `n:` company name without legal words (Pvt, Ltd, LLP and so on) plus the first word of the city

## Using it without spending tokens

**Never read the whole history into the chat.** Use the script, which prints only the matches:

```
python scripts/lead_history.py check candidates.csv      # before Step 4 (activity) and Step 5 (contacts)
python scripts/lead_history.py check --site example.com  # one quick check
python scripts/lead_history.py add leads.csv leads-incomplete.csv --run "example.com India"   # after the run
python scripts/lead_history.py stats                     # for drs-history
python scripts/lead_history.py folder ["<path>"]       # show, choose or change the folder
```

If `add` prints `LOCKED`, the history file is open in another program, usually Excel. Ask the user to close it, then run `add` again; nothing was written in the meantime.

`candidates.csv` needs whatever columns are known at that point (at least `company`, `website`, `city`). Check again after Step 5 with the contacts found, because a new email or phone can reveal a duplicate the domain didn't.

**If the script can't run** (no code tool): search `drs-lead-index.md` for each candidate's domain and phone digits, one at a time. Never paste the file into the reply.

## Why not a vector database

Vector search finds things that are *similar in meaning*. Duplicate checking needs *exact* matches on a domain, email or phone number. A key lookup is faster, costs nothing, needs no embedding model or database, and doesn't produce false "similar" matches (two different pump makers in the same town would look alike as vectors). The index stays small: about 100 characters per lead, so 10,000 leads is about 1 MB, and a check still prints only the matches.

## Rules

- Skip every candidate already in the history before spending effort on its activity check or contact search.
- Record leads only after delivering them, both active and incomplete.
- `drs-more` uses the same history, so it never repeats leads from any earlier run, for any website or country.
- Report the number skipped in the summary: "N candidates skipped: already delivered on <dates>".
- Remind the user to back up the history folder (for example to OneDrive or Google Drive). The guarantee only holds while the files are kept.
