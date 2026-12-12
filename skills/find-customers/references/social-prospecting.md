# Finding prospects on social media (`drs-social`)

Social platforms add two kinds of lead:
- **Business profiles**: companies that fit the ideal customer and publish contact details on Instagram or Facebook.
- **"Asking now" posts**: people publicly asking for what the user sells. These are the warmest leads there are.

All of them then go through the normal steps: lead history check, activity check, contact details, scoring.

## Rules

- Read **public** pages only, at a normal reading pace, as a person would: a handful of profiles at a time, not thousands.
- If a page needs a login, a CAPTCHA or "verify you are human", stop and skip it, or ask the user. Never bypass it.
- Never scrape follower or member lists, never join private groups to collect members, never auto-follow, auto-like, auto-comment or auto-DM.
- LinkedIn: only what a normal web search shows (search result snippets). Never open profiles in bulk or automate anything there.
- Collect business details only. A private person who posted a question is not a lead record: record the post link and what they asked, and draft a helpful public reply for the user to post. Their personal email or phone is never collected.

## Where to look

**Instagram business profiles**
- Search the web: `site:instagram.com "<industry>" "<city>"`, and hashtags of the trade and the city (for example `#puneindustries`, `#coimbatoremanufacturers`).
- Open each profile with the browser tool if available. Business profiles often show a category, an email, a phone and a WhatsApp button, plus a website link. Recent posts are activity signs with dates.

**Facebook pages and groups**
- `site:facebook.com "<industry>" "<city>"` for business pages: contact details, recent posts.
- Public groups where owners talk (city business groups, trade groups): look for posts asking for the product, and note the group as a place for the user to join and help.

**X: intent search**
- Search for people asking: `"recommend" OR "suggest" OR "any good" <product type>`, `"looking for" <product type>`, `"alternative to" <competitor>`, `"<competitor> is" (slow OR expensive OR down)`, with the country or city where it helps. Use X search in the browser if the user is logged in there, or the web with `site:x.com`.
- Keep posts from the last 30 days.

**LinkedIn**
- `site:linkedin.com/company "<industry>" "<city>"` for companies, and `site:linkedin.com/in "<company>" owner OR director` for decision-makers (snippets only).
- Posts asking for recommendations: `site:linkedin.com/posts "looking for" <product type> <country>`.

**Also**: Reddit and Quora questions about the product type in the country.

## What to record

Add social leads to the normal lead files with `source_url` pointing at the profile or post, `linkedin_or_social_url` set, and:
- `signal`: "asking now: <what they asked>" with the post date, for intent posts.
- `channel`: the platform.

For "asking now" posts, write in `outreach.md` a **helpful public reply** for the user to post themselves: answer the question honestly (it's fine to name other options), mention the user's product once, and offer to help by DM. No hard sell.

Sort "asking now" leads to the top of `leads.csv` and add them to the pipeline after the run.
