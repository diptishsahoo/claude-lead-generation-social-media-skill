# Timing signals and decision-makers

Two things lift reply rates most: writing when the company has a reason to buy now, and writing to the person who decides.

## Timing signals ("why now")

While checking activity (Step 4), look for any of these from the **last 6 months**, with a dated link:

| Signal | Where to look | Why it matters |
|---|---|---|
| Hiring for a role the product helps (accountant, production planner, sales, marketing, IT) | Company careers page, job boards, its social posts | They feel the pain now and have budget for it |
| New plant, branch, warehouse, outlet or export market | News, company site, social posts, local business press | Growth breaks old systems |
| New product line or big order | Company news, trade fair launches | More volume, more admin |
| Funding, investment, government scheme approval or subsidy | News, registry filings, scheme lists | Money to spend |
| Tender won or applied for | Government procurement portals | Needs paperwork and capacity |
| Leadership change (new owner, director, CFO, second generation joining) | Registry director changes, LinkedIn search snippets, news | New people change tools |
| Complaints about the problem the product solves | Reviews, forums, social posts | Felt pain |
| Regulation or deadline that affects them | Tax, compliance or industry rule changes | A date forces a decision |
| Exhibiting at an upcoming trade fair | Exhibitor lists | Wants new business; a natural meeting place |

Record the best one in `signal` (a few words plus the date) and `signal_url`. In scoring, a timing signal from the last 6 months gives the full 3 points for "visible need or buying signal". Sort leads with a signal to the top.

**Use it in the first line** of the first message: "Saw you're hiring a production planner in Chakan…". Never invent a signal, and never use one older than 12 months as "news".

## Decision-makers

At small and medium firms, write to the owner or managing director; at larger ones, the head of the function the product serves (finance, operations, sales, marketing, IT).

Where to find a **name and role** (published sources only):
1. The company's own About, Team or Leadership page, and press releases.
2. The business registry's list of directors or partners, where public (for example, India's company registry, through public viewers; the UK's Companies House).
3. Trade association committee lists, award and event speaker pages, news quotes.
4. LinkedIn **only through what a normal web search shows** (`site:linkedin.com/in "<company>" owner OR director`): read the snippet, never open or scrape profiles in bulk.

Record `contact_name`, `contact_role` and `contact_source_url`.

Email for that person: only if it is **published** (on the site, in a brochure, a directory, a press release). Never build one from a pattern such as `firstname@company.com`. If only a general address exists, write to it and address the person by name ("Attn: Mr Ramesh Patil, Managing Director").
