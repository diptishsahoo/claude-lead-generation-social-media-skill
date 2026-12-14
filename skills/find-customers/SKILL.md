---
name: find-customers
description: Given a business website and a target country, work out who the ideal customer is, find real prospects that are still active in business, with the published contact details the user picks (email, phone, WhatsApp, social profile, contact form), score them, draft outreach, suggest 10 social media platforms to choose from, and write ready-to-post content for the chosen ones (such as LinkedIn, X, Facebook, Instagram, YouTube) with tactics to reach more people. Use when the user says "find customers", "find leads in <country>", "who should I sell to in <country>", "social media posts for my business", or shares a website and a country and asks for clients or marketing help. Also use when the user types a drs command: drs-help, drs-find, drs-leads, drs-icp, drs-outreach, drs-posts, drs-platforms, drs-more, drs-similar, drs-social, drs-today, drs-reply, drs-pipeline, drs-autoreply (or /drs:find and so on). Also use when the user pastes a reply from a prospect, asks what to follow up today, or wants automated replies for Instagram, Facebook, X or LinkedIn. Also use when the user names a company (such as "XYZ Pvt Ltd" or "XYZ LLP") and asks for similar companies, lookalikes or competitors near it.
---

# Find Customers

Turn a website and a target country into: **active** prospects **with the published contact details the user needs**, outreach drafts, and ready-to-post social media content for the platforms the user picks. Use free public sources first. Never send or publish anything yourself: the user reviews and sends.

## Inputs

- **Website URL**: required.
- **Target country**: required. A region or city is optional.
- **Contact details wanted**: ask the user to choose which to collect, and which ones a lead **must** have to count:
  - Email
  - Phone number
  - WhatsApp number
  - LinkedIn or other social profile of the company or decision-maker
  - Contact form URL

  If the user doesn't choose: email is a must-have, and phone, WhatsApp and social profile are collected when found.
- **Optional**: leads wanted (default 25, **counting only leads with every must-have contact detail**), outreach language (default: the country's main business language), B2B or B2C (default: work it out from the website).
- **Social platforms**: the user may name the platforms they want. If they don't, suggest them in Step 2.

If the URL or country is missing, ask for it first.

## Help and commands

Users can type a short command. In Claude Code they're slash commands (`/drs:leads`). Everywhere else, users type the same word with a dash (`drs-leads`), with or without a leading `/`. Treat both forms the same.

If the user types **`drs-help`** or **"help"**, or starts the skill without a website, show this menu, then ask for the website and country:

> **drs: find customers and grow on social media**
>
> | Command | What you get |
> |---|---|
> | `drs-find <website> <country>` | Full run: customer profile, active leads, outreach, social posts |
> | `drs-leads <website> <country>` | Active leads with the contact details you choose |
> | `drs-icp <website> <country>` | Ideal customer profile only |
> | `drs-outreach` | Email and LinkedIn drafts for leads you paste or upload |
> | `drs-posts <website> <country>` | Social posts, reach tips and a 4-week calendar |
> | `drs-platforms <website> <country>` | 10 suggested social platforms to choose from |
> | `drs-more [number] [city]` | More leads after a run, skipping ones already found |
> | `drs-similar "<company>" [city]` | Active companies like that one, near it, as prospects for your business |
> | `drs-social <website> <country>` | Leads from Instagram and Facebook business profiles, plus people on X, LinkedIn, Facebook groups, Reddit and Quora asking for what you sell |
> | `drs-today` | Today's follow-ups, replies and meetings, with drafts ready |
> | `drs-reply` | Paste a reply, DM or comment: I sort it, draft your answer and update the pipeline |
> | `drs-pipeline` | Your leads by stage (new, contacted, replied, meeting, proposal, won, lost). `drs-pipeline <company> <stage>` moves one |
> | `drs-autoreply [platforms]` | Automated replies for Instagram, Facebook and WhatsApp, saved replies for X and LinkedIn, with setup steps |
> | `drs-history` | How many leads you've received, and where your history files are. `drs-history folder <path>` changes the folder |
> | `drs-help` | This menu |
>
> **Options** (add after any command):
> `n:30` number of leads · `must:email,wa` contacts every lead needs · `get:phone,li,form` extra contacts to collect · `city:Pune,Ahmedabad` · `ind:manufacturing` · `on:li,ig,yt` platforms · `lang:hi,en` language · `near:25km` search radius for drs-similar · `as:competitors` treat the example as a competitor (default `as:customers`)
>
> Contact codes: `email`, `phone`, `wa` (WhatsApp), `li` (LinkedIn or social profile), `form`.
> Platform codes: `li` LinkedIn, `x` X, `fb` Facebook, `ig` Instagram, `yt` YouTube, `tt` TikTok, `th` Threads, `pin` Pinterest, `wa` WhatsApp, `rd` Reddit, `qa` Quora, `tg` Telegram.
>
> **Examples:** `drs-leads example.com India n:30 must:email,wa city:Pune` · `drs-similar "XYZ Pvt Ltd" Pune near:30km`
>
> Plain words work too: *"Find customers in India for example.com"*. After a run you can also ask: "rewrite the emails shorter", "3 more posts for Instagram", "explain the score for <company>".
>
> You never get the same lead twice: every lead is saved in your lead history (`drs-lead-history.csv` for you, `drs-lead-index.md` for me). Keep a backup of both.
>
> Every active lead goes into your pipeline, and `drs-today` tells you who to follow up each day.
>
> I never send emails or messages or publish posts, and I never automate cold DMs. You review and send.

**Commands map to steps:**

| Command | Steps |
|---|---|
| `drs-find` (or plain request) | 1–8 |
| `drs-leads` | 1–6 |
| `drs-icp` | 1–2 |
| `drs-outreach` | 7 (ask for the leads and website first) |
| `drs-posts` | 1, 2 and 8 |
| `drs-platforms` | 1–2 briefly, then the 10 platform suggestions only |
| `drs-more` | 3–6 again, same inputs as the last run, skipping leads already found |
| `drs-similar` | Follow [references/similar-companies.md](references/similar-companies.md): identify the example company, confirm the "similar" profile, search nearby, then 4–7 (no outreach with `as:competitors`). Needs the user's website from earlier in the chat; ask for it if there is none |
| `drs-social` | Steps 3–7 using only the social sources in [references/social-prospecting.md](references/social-prospecting.md). Needs Steps 1–2 from earlier in the chat, or runs them briefly |
| `drs-today` | `scripts/pipeline.py today`, then draft each action as [references/pipeline-and-replies.md](references/pipeline-and-replies.md) says |
| `drs-reply` | Sort the pasted reply, draft the answer, update the pipeline, as [references/pipeline-and-replies.md](references/pipeline-and-replies.md) says |
| `drs-pipeline` | `scripts/pipeline.py stats`. With `<lead> <stage> [note]`, run `pipeline.py set "<lead>" --stage <stage> --note "<note>"` |
| `drs-autoreply` | Follow [references/social-autoreply.md](references/social-autoreply.md) for the platforms named, or the ones chosen in Step 2 |
| `drs-history` | Show `lead_history.py stats`. With `folder <path>`, run `lead_history.py folder "<path>"`. With `export`, give the user both history files |

**Reading options:**
- A bare domain (`example.com`) means `https://example.com`.
- `must:` sets the must-have contacts and `get:` the extra ones. If neither is given, use the defaults under Inputs.
- `on:` sets the platforms and skips the platform question. If it's not given, suggest 10 in Step 2.
- `n:`, `city:`, `ind:` and `lang:` set leads wanted, location, industry focus and language.
- `near:` and `as:` are for `drs-similar`: search radius (default `25km`, or `city`) and whether the example company is a typical customer (default) or a competitor. A quoted name, or a name ending in Pvt Ltd, Ltd, LLP, Inc, GmbH and so on, is the example company.
- Ignore unknown options, and say which ones were ignored.

## Tools

- **Web search** and **page reading** are enough to run this skill.
- **CloseLark:** if the CloseLark tools (`leads_check`, `leads_add`, `draft_save` and others) are connected, follow [references/closelark.md](references/closelark.md): they replace the lead history and pipeline scripts below, and outreach drafts are saved beside each contact for the user to send.
- **Scripts:** paths such as `scripts/lead_history.py` are inside this skill's folder. Run them with Python 3.9 or later where a code tool exists (Claude Code, Claude.ai code execution, ChatGPT Code Interpreter).
- **If a browser tool is available, use it.** Examples: Playwright MCP, Claude in Chrome, ChatGPT agent mode. Use it for pages that need JavaScript or a click to show the contact details: contact pages, directory listings, Facebook and Instagram business profiles.
- If a page asks for a login, a CAPTCHA or "verify you are human", stop on that page. Ask the user to handle it, or skip it. Never bypass it.

## Step 1: Understand the business

Read the homepage, plus the pricing, about, product or services, and testimonials pages. Write a **Business summary**: what they sell (one sentence), price point, B2B/B2C, who they sell to today, and their top 3 differentiators against named competitors.

**Proof check:** list the testimonials, client logos, case studies and reviews the business has. If there are none, say so at the top of the summary. Advise collecting 3 short customer stories, because outreach without proof converts poorly.

## Step 2: Ideal customer profile

- **B2B:** industries, company size, buyer job titles, top 3 pains, buying signals (hiring for a related role, new location, funding, bad reviews about the problem), and the main cities or industrial clusters in the country.
- **B2C:** demographics, interests, where they spend time online in that country, top 3 pains.
- **Partners and channels:** list who could resell or refer the product to many customers at once. Examples: accountants for business software, agencies, distributors, consultants, associations. Treat partners as a separate lead segment.
- **Local notes:** language, currency, holidays and seasons, popular platforms, and the competitors buyers use today.

**Choose social platforms.** Unless the user already named theirs, suggest **10 platforms** ranked for this country and audience. Pick from the list in [references/social-posts.md](references/social-posts.md), including local ones such as LINE, XING, VK or ShareChat where they matter, and leave out any platform banned or unused in that country. Show each with one line on why it fits, then ask the user to pick. If the user doesn't answer, or can't be asked, use the top 5.

## Step 3: Find candidates

**First, load the lead history** ([references/lead-history.md](references/lead-history.md); with CloseLark connected, use its tools instead, as [references/closelark.md](references/closelark.md) says). Never deliver a lead the user has received before, from any earlier run. In Claude Code, run `python scripts/lead_history.py stats`. If it prints `NO_FOLDER`, ask the user which folder to keep the history in, as the guide describes; never choose one yourself. In other tools, ask for the attached `drs-lead-index.md`. Don't read the whole history into the chat; check candidates with `scripts/lead_history.py check` and skip every match.

Collect about **3 times** the number of leads wanted, because many won't publish the contact details the user needs. Use these sources, in the country's language too:
1. Search: `<industry> companies in <city/country>`, `<industry> manufacturers <city> email`, `<industry> <country> directory`.
2. Trade association and chamber of commerce member lists, export council directories, and trade fair exhibitor lists. These often publish emails.
3. B2B directories and review sites (Kompass, Europages, Yellow Pages-style sites, Clutch, G2, and local ones such as IndiaMART or TradeIndia).
4. Buying signals: job posts for related roles and recent news.
5. Intent: people asking for what the business sells on X, LinkedIn, Facebook groups, Reddit and Quora.
6. Instagram and Facebook business profiles. For 5 and 6, follow [references/social-prospecting.md](references/social-prospecting.md).
7. Partners from Step 2.

**Skip anyone already in the lead history** before doing any more work on them. **Open each candidate's listing or website** before keeping it. Don't rely on search-result summaries. Record the company website, city, what it does and the source URL.

**B2C:** never list private individuals. Find communities, groups, creators, events and marketplaces where the audience gathers, and use them in Step 8.

## Step 4: Check the business is active

Follow [references/activity-check.md](references/activity-check.md). Only suggest businesses that are trading today:
- **Hard checks:** drop the candidate if the business registry shows it struck off, dissolved, dormant or in liquidation, or its tax registration cancelled; if its website is down, parked or for sale; or if maps show it "permanently closed". If a registry needs a CAPTCHA or login, write "registry not checked" and leave it for the user.
- **Active means:** hard checks passed, a live website, every must-have contact published, and **at least 1 dated sign from the last 12 months**, with a link. Signs include: website updated (sitemap `lastmod`, page `dateModified`, dated news or product pages), a registry record showing "active", its own social media posts, job openings, news or new products, trade fair exhibitor listings, recent reviews, registry filings, tenders. A website footer's copyright year doesn't count.
- **Timing signals:** also look for a reason to buy now (hiring for a related role, expansion, new product, funding, tender, leadership change), as [references/timing-signals.md](references/timing-signals.md) describes. Record the best in `signal` and `signal_url`.
- Record `last_activity_date` and `activity_evidence`. With no dated sign found, the candidate goes to `leads-incomplete.csv` as "activity unconfirmed"; don't drop it.

## Step 5: Find the contact details the user chose

Follow [references/contact-finding.md](references/contact-finding.md). For each candidate, look for every **chosen** contact type in this order of sources:
1. Company website: contact page, footer, about, privacy policy, terms or imprint, careers, PDF brochures, `mailto:`, `tel:` and `wa.me` links, and WhatsApp chat buttons.
2. Search: `"@<domain>"`, `"<company name>" email`, `"<company name>" WhatsApp`, `site:<domain> contact`.
3. The company's own Facebook page, Instagram business profile, YouTube "About" and X bio.
4. Directories, member lists and exhibitor lists from Step 3.
5. Business registries that publish contact details.
6. Only if the user agrees to spend credits: a connected paid finder or lead database.

**Find the decision-maker:** the owner or managing director at small and medium firms, otherwise the head of the function the product serves. Use only published names, as [references/timing-signals.md](references/timing-signals.md) describes, and record `contact_name`, `contact_role` and `contact_source_url`. Never build an email from a name pattern.

Record **where** each detail was found (`email_source_url`, `phone_source_url`, `whatsapp_source_url`). For email, prefer a named person's published business address, then a sales address, then a general one such as `info@`. Only record a WhatsApp number when the business itself publishes it as WhatsApp, for example a `wa.me` link, a WhatsApp button or "WhatsApp: +…".

**Keep going until you have the number of leads wanted with every must-have detail**, or until you've checked 3 times that many candidates. If you fall short, say how many you found and why. Candidates missing a must-have detail go to a separate file with whatever details they do have, so they aren't lost. Run the history check again with the contacts found: a shared email or phone can reveal a duplicate the website didn't.

## Step 6: Score and clean

Score each lead from 1 to 10: fit (industry, size, location) up to 4; visible need or buying signal up to 3 (a timing signal from the last 6 months or an "asking now" post gives all 3; otherwise 2 or more activity signs, or one from the last 3 months, counts); ability to pay up to 2; all chosen contact details found up to 1. Only active businesses (Step 4) are scored. Remove duplicates and competitors. Keep the best, up to the number wanted.

## Step 7: Outreach drafts

Group leads into 3–6 segments (by industry or city). For each segment write one sequence, and a **personal first line for each lead**: its timing signal if it has one, otherwise something specific from its site or listing. Address the decision-maker by name when known. For "asking now" posts, write a helpful public reply instead, as [references/social-prospecting.md](references/social-prospecting.md) says:
- **Email 1:** under 120 words: personal first line, one pain, one outcome, proof if you have any, one soft question.
- **Follow-ups 2 and 3:** under 80 words each, sent on days 3 and 7, each with a new angle (a useful tip, then proof or a polite close).
- **LinkedIn note:** under 300 characters, for the user to send by hand.
- **Partners:** a separate partnership pitch, not a sales pitch.

Write in the outreach language, in the local business tone. Never invent facts about the lead or the business.

With CloseLark connected, also save each active lead's email 1 with `draft_save`, as [references/closelark.md](references/closelark.md) says.

## Step 8: Social media posts and reach

Follow [references/social-posts.md](references/social-posts.md). For **each platform the user chose** in Step 2, write **3 ready-to-post posts**, built from the customer profile's pains. Each post needs: the full text, a visual or video brief, hashtags, and the best day and time in the target country's timezone. Then add:
- a **reach checklist** for each platform (what each one rewards right now)
- a **4-week calendar** that turns each idea into posts on every chosen platform
- **one low-cost paid test** (platform, budget in local currency, audience, offer, what to measure)

## Output

Save these files, or print each as a titled section where files can't be saved:
1. `business-and-icp.md`: Steps 1–2.
2. `leads.csv`: leads with every must-have detail. Columns: `company, website, country, city, industry, contact_name, contact_role, contact_source_url, email, email_source_url, phone, phone_source_url, whatsapp, whatsapp_source_url, linkedin_or_social_url, contact_form_url, source_url, last_activity_date, activity_evidence, signal, signal_url, channel, score, reason`. Sort leads with a signal to the top. Leave a column empty if that detail wasn't chosen or found.
3. `leads-incomplete.csv`: same columns, for candidates missing a must-have detail or with activity unconfirmed.
4. `outreach.md`: Step 7.
5. `social-posts.md`: Step 8.

**With CloseLark connected,** record the leads with `leads_add` instead of the next two steps ([references/closelark.md](references/closelark.md)).

**Then update the lead history:** `python scripts/lead_history.py add leads.csv leads-incomplete.csv --run "<website> <country>"`. In tools without a script runner, give the user updated `drs-lead-history.csv` and `drs-lead-index.md` files to save and attach next time.

**Then add the active leads to the pipeline:** `python scripts/pipeline.py add leads.csv --run "<website> <country>"`, and tell the user to type `drs-today` each working day ([references/pipeline-and-replies.md](references/pipeline-and-replies.md)).

For `drs-similar`, add `similar_because` and `distance` columns after `reason`.

End with: leads with every must-have detail against the number wanted, how many candidates were skipped as already delivered, how many have each contact type, how many candidates were dropped as inactive and why, the top 5 leads, the next 3 actions, and what you could not check.

## Rules

- **Published business contact details only**, each with its source URL. Never guess an email from a pattern (such as `firstname@company.com`), and never treat a phone number as WhatsApp unless the business says it is. Never buy or scrape bulk lists, and never collect private individuals' personal numbers or emails.
- **Don't scrape LinkedIn or automate actions on it**, even with a browser tool. It breaks LinkedIn's terms and gets accounts banned. Read only what a normal search shows, and draft messages for the user to send by hand.
- **Never bypass logins, CAPTCHAs or paywalls.**
- **Never send emails, messages or posts yourself.** Never set up automated messages to people who haven't contacted the business first: no automated cold DMs, follows, likes or comments on any platform.
- **Unsubscribe is final:** a lead who asks not to be contacted is marked `lost`, and no further message is drafted for them.
- **Flag the local law** in the summary. EU/UK (GDPR, PECR): legitimate interest and a clear opt-out. US (CAN-SPAM): a postal address and an unsubscribe link. Canada (CASL): consent is usually needed. India (DPDP Act, and TRAI rules on commercial calls and messages): honour opt-outs, and no WhatsApp or calls to people who haven't agreed. Elsewhere, tell the user to check.
- **Safe sending:** a separate sending domain, warm-up, and fewer than 30 cold emails a day at first.
- **WhatsApp and calls:** WhatsApp's business rules require the person's opt-in before you message them. Draft a short call or first-contact message for the user, and send WhatsApp only to people who agreed.
- **No repeats:** never deliver a lead that's in the lead history, from any earlier run.
- **Active businesses only:** never suggest a lead without the activity evidence from Step 4.
- **Never invent** leads, emails, numbers, dates, reviews or results.
