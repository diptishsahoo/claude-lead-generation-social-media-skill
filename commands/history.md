---
description: How many leads you've received, and where your lead history files are
argument-hint: [folder <path>] [export]
---

Using the find-customers skill's lead history ([references/lead-history.md](../skills/find-customers/references/lead-history.md)), run `python scripts/lead_history.py stats` from the skill's folder and show the result. If it prints `NO_FOLDER`, ask the user which folder to keep the history in (suggest a OneDrive, Google Drive or Dropbox folder so it's backed up) and never choose one yourself. If the input says "folder <path>", run `python scripts/lead_history.py folder "<path>"` and show the result. If the input says "export", also give the user the paths of `drs-lead-history.csv` and `drs-lead-index.md`, and remind them to back up that folder. With CloseLark connected, use its tools instead, as `references/closelark.md` says.

Input: $ARGUMENTS
