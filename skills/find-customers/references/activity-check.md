# Checking a business is still active

Only suggest businesses that are trading today. A lead counts as **active** when **all** of these hold:
1. It passes every **hard check** below.
2. Its **website is live**, or, for a business with no website, an active marketplace or social listing.
3. Every **must-have contact detail** the user chose is published.
4. It shows **at least 1 dated sign of activity from the last 12 months**, with a source URL.

## 1. Hard checks: if any one fails, drop the lead

| Check | How | Drop the lead if |
|---|---|---|
| Registry status | The country's business registry, or a site that shows its data. Examples: India's MCA company status and GST status; UK Companies House; the national commercial register elsewhere. | "Struck off", "dissolved", "under liquidation", "dormant", "inactive", or a cancelled tax registration |
| Website | Open it | Down, parked, "domain for sale", redirects to an unrelated business, or full of injected spam (gambling, pharma) that suggests it's hacked or abandoned |
| Maps listing | Google Maps or the local equivalent | Marked "permanently closed" |

- If a registry needs a CAPTCHA or login (India's MCA and GST portals do), don't bypass it. Write "registry not checked" in `activity_evidence` and list it in the summary for the user to check by hand.
- "Amalgamated" or "merged" doesn't mean closed. Note which company it merged into, and keep the lead in `leads-incomplete.csv` until the user confirms who trades now.
- A sole trader or small firm may have no registry entry. That alone isn't a fail.

## 2. Signs of recent activity: need at least 1 from the last 12 months

Each must have a visible date within the last 12 months:
- **Website updated:** a `lastmod` date in the site's `sitemap.xml`, a page's `dateModified`, or a dated news, blog or product page on the site
- **Registry shows "active":** a registry record or registry-data page dated within the last 12 months showing the company as active (not just an old incorporation date)
- A post on the company's own LinkedIn, Facebook, Instagram, X or YouTube
- A job opening
- News, a press release, a new product, or a new catalogue or price list
- An exhibitor listing at a trade fair this year or last year
- Recent Google reviews, or the business replying to reviews
- A registry filing, such as annual accounts or an annual return filed within the last 18 months
- A government tender award or supplier listing
- A directory listing or customer review updated recently

**These don't count:**
- The copyright year in a website footer (often updated automatically)
- Simply being listed in a directory
- An undated page

More signs make a lead stronger: when scoring, prefer leads with 2 or more signs, and treat a sign from the last 3 months as a buying signal.

## 3. Recording it

- `last_activity_date`: the date of the most recent sign found (YYYY-MM-DD, or YYYY-MM if only the month is shown)
- `activity_evidence`: each sign with its date and link, for example `Sitemap updated 2026-10-24 (url); Job post 2026-10-14 (url)`

## 4. Where leads go

| Result | Where |
|---|---|
| Passes everything above, with 1 or more signs | `leads.csv` |
| Passes the hard checks, but no dated sign was found | `leads-incomplete.csv`, reason "activity unconfirmed" |
| A must-have contact detail is missing | `leads-incomplete.csv`, reason naming the missing detail |
| Fails a hard check | Dropped. List the count and reasons in the summary. |
