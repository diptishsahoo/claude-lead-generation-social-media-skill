# Checking a business is still active

Only suggest businesses that are trading today. A lead counts as **active** when it passes every hard check below **and** shows **at least 2 dated signs of activity from the last 12 months**, each with a source URL.

## 1. Hard checks: if any one fails, drop the lead

| Check | How | Drop the lead if |
|---|---|---|
| Registry status | The country's business registry, or a site that shows its data. Examples: India's MCA company status and GST status; UK Companies House; the national commercial register elsewhere. | "Struck off", "dissolved", "under liquidation", "dormant", "inactive", or a cancelled tax registration |
| Website | Open it | Down, parked, "domain for sale", or redirects to an unrelated business |
| Maps listing | Google Maps or the local equivalent | Marked "permanently closed" |

- If a registry needs a CAPTCHA or login (India's MCA and GST portals do), don't bypass it. Write "registry not checked" in `activity_evidence` and list it in the summary for the user to check by hand.
- A sole trader or small firm may have no registry entry or website. That alone isn't a fail: rely on the activity signs below.

## 2. Signs of recent activity: need at least 2 from the last 12 months

Each must have a visible date:
- A post on the company's own LinkedIn, Facebook, Instagram, X or YouTube
- A job opening
- News, a press release, a new product, or a new catalogue or price list
- An exhibitor listing at a trade fair this year or last year
- Recent Google reviews, or the business replying to reviews
- A registry filing, such as annual accounts or an annual return filed within the last 18 months
- A government tender award or supplier listing
- A directory listing or customer review updated recently

**These don't count on their own:**
- The copyright year in a website footer (often updated automatically)
- Simply being listed in a directory
- An undated page

## 3. Recording it

- `last_activity_date`: the date of the most recent sign found (YYYY-MM-DD)
- `activity_evidence`: each sign with its date and link, for example `Job post 2026-10-14 (url); Facebook post 2026-11-30 (url)`

## 4. Where leads go

| Result | Where |
|---|---|
| Passes hard checks and has 2 or more signs | `leads.csv` |
| Passes hard checks but has only 1 sign | `leads-incomplete.csv`, reason "activity unconfirmed" |
| Fails a hard check, or has no sign in 24 months | Dropped. List the count and reasons in the summary. |

A sign from the last 3 months also counts as a buying signal when scoring.
