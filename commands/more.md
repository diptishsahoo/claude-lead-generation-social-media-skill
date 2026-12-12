---
description: More leads after a run, skipping ones already found
argument-hint: [number] [city]
---

Using the find-customers skill, rerun Steps 3–6 for more leads with the same website, country and options as the last run in this conversation. Skip leads already found. If there was no earlier run, ask for the website and country.

Input: $ARGUMENTS

Read the input using the skill's **short options** (`n:`, `must:`, `get:`, `city:`, `ind:`, `on:`, `lang:`). Ask only for required details that are missing.
