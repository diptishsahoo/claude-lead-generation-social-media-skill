---
description: Leads by stage, or move one lead to a new stage
argument-hint: [lead] [stage] [note]
---

Using the find-customers skill, run **drs-pipeline**. With no input: `scripts/pipeline.py stats`. With a lead and a stage (new, contacted, replied, meeting, proposal, won, lost, nurture): `scripts/pipeline.py set "<lead>" --stage <stage> --note "<rest of the input>"`. With CloseLark connected, use its tools instead, as `references/closelark.md` says.

Input: $ARGUMENTS
