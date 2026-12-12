---
name: find-customers
description: Given a business website and a target country, work out who the ideal customer is, find real prospects in that country from free public sources, score them, and draft outreach plus a 30-day social media plan. Use when the user says "find customers", "find leads in <country>", "who should I sell to in <country>", or shares a website and a country and asks for clients or marketing help.
---

# Find Customers

Turn a website and a target country into a ranked list of real prospects, ready-to-send outreach drafts, and a social media plan. Use free public sources first. Never send anything yourself: the user reviews and sends.

## Inputs

- **Website URL**: required.
- **Target country**: required. A region or city is optional.
- **Optional**: number of leads wanted (default 25), language for the outreach (default: the main business language of the country), B2B or B2C (default: work it out from the website).

If the URL or the country is missing, ask for it before starting.

## Step 1: Understand the business

Read the homepage, plus the pricing, about, product or services, and testimonials pages if they exist. Write a short **Business summary**:
- What they sell, in one sentence.
- Price point (or "not published").
- B2B, B2C, or both.
- Proof: testimonials, client logos, case studies.
- Who they seem to sell to today.

## Step 2: Ideal customer profile

Write an **Ideal customer profile (ICP)** for the target country:
- B2B: industries, company size, buyer job titles, top 3 pains the product solves, buying signals (for example: hiring for a related role, a new location, poor reviews about the problem).
- B2C: demographics, interests, where they spend time online in that country, top 3 pains.
- Note anything local that matters: language, currency, holidays, popular platforms (for example, WhatsApp in India and Brazil, LINE in Japan, XING alongside LinkedIn in Germany).

## Step 3: Find prospects (free sources first)

**B2B:** use web search and read pages. Work through these in order until you have about twice the number of leads wanted:
1. Search: `<industry> companies in <city/country>`, `<industry> <country> directory`, and the same in the country's language.
2. Directories: chamber of commerce member lists, industry associations, trade fair exhibitor lists, review sites (Clutch, G2, Capterra), local business listings, Google Maps results.
3. Government company registries for that country, where they are public.
4. Buying signals: job posts for roles related to the product (`"hiring" <role> <country>`) and recent news (funding, expansion).
5. Intent: forum and Reddit posts where people in that country ask for what the business sells (`site:reddit.com <problem> <country>`).

For each company, read its website for **published** business contact details only: the contact page, a general email, phone number, team page names, and company social profiles.

**B2C:** do not build lists of private individuals. Instead, find where the audience gathers: communities, groups, forums, hashtags, local influencers and creators, events, and marketplaces. Turn these into a channel list for Step 6.

**Optional paid sources:** if a lead database tool is connected, such as a B2B contact database, only use it after the user agrees to spend credits. Use it to add decision-maker names and verified emails for the top-scored leads only.

## Step 4: Score and clean

Score each lead from 1 to 10 against the ICP:
- Fit (industry, size, location): up to 4 points.
- Visible need or buying signal: up to 3 points.
- Ability to pay (size, signs of revenue, current spend on similar tools): up to 2 points.
- Reachable (published contact): up to 1 point.

Remove duplicates, closed businesses and competitors. Keep the top leads, up to the number asked for.

## Step 5: Outreach drafts

For each lead scoring 7 or more, write:
- **Email 1**: under 120 words, with one specific observation about their business, one relevant outcome, and one soft question as the call to action.
- **Follow-ups 2 and 3**: under 80 words each, with a new angle each time (proof, then a short useful tip). Space them 3 and 7 days apart.
- **LinkedIn connection note**: under 300 characters, for the user to send by hand.

Write in the outreach language. Match the local business tone (for example, more formal in Germany and Japan, warmer in the US and Brazil). No fake familiarity, no invented facts about the lead, no spam words.

## Step 6: 30-day social media plan

Pick the 2 or 3 platforms that matter most for this audience in this country, and say why. Give:
- 3 to 4 content pillars tied to the ICP's pains.
- A posting rhythm the user can keep (for example, 3 posts a week).
- 12 post ideas, each with a hook line, format (carousel, short video, text post) and pillar.
- Local hashtags and keywords in the country's language.
- One low-cost paid test idea (budget, audience, offer), for when organic reach is not enough.

## Output

Create these files (or, where files can't be saved, output each as a clearly titled section):
1. `business-and-icp.md`: the Step 1 and Step 2 results.
2. `leads.csv`: columns `company, website, country, city, industry, contact_name, contact_role, published_email, phone, source_url, score, reason`.
3. `outreach.md`: drafts grouped by lead.
4. `social-plan.md`: the Step 6 plan.

End with a summary: how many leads were found, the top 5 leads, the next 3 actions for the user, and what you could not check.

## Rules

- **Published business contacts only.** Never guess, generate or pattern-match personal emails. Every lead row needs a `source_url`.
- **Do not scrape LinkedIn or automate actions on it**; that breaks its terms and gets accounts banned. Draft messages for the user to send by hand.
- **Never send emails or messages yourself.** The user reviews and sends.
- **Flag the local law** in the summary. EU/UK (GDPR, PECR): B2B cold email needs a legitimate interest and a clear opt-out. US (CAN-SPAM): a real postal address and an unsubscribe link. Canada (CASL): stricter, consent is usually needed. India (DPDP Act): respect consent and opt-out. For other countries, tell the user to check the local rules.
- **Recommend a safe sending setup**: a separate sending domain, warm-up, and fewer than 30 cold emails a day at first.
- **Never invent** leads, numbers, reviews or facts. If a source didn't say it, don't write it.
