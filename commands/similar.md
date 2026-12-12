---
description: Active companies like the one you name, near it, as prospects
argument-hint: "<company name>" [city] [near:25km] [as:customers|competitors]
---

Using the find-customers skill, run the **drs-similar** mode: follow its `references/similar-companies.md`. Find active companies similar to the company named below, near its location, as prospects for the user's business (the website from earlier in this conversation; ask for it if there is none).

Input: $ARGUMENTS

Read the input using the skill's **short options** (`n:`, `must:`, `get:`, `near:`, `as:`, `ind:`, `lang:`). If the company name matches more than one company, ask which one. Ask only for required details that are missing.
