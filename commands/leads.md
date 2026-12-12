---
description: Active leads with the contact details you choose
argument-hint: <website> <country> [n:25] [must:email] [get:phone,wa,li,form] [city:] [ind:]
---

Run the find-customers skill in **leads only** mode (Steps 1–6).

Input: $ARGUMENTS

Read the input using the skill's **short options** (`n:`, `must:`, `get:`, `city:`, `ind:`, `on:`, `lang:`). Ask only for required details that are missing.
