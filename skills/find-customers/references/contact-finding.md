# Finding published business contact details

Collect only the contact types the user chose: email, phone, WhatsApp, LinkedIn or social profile, contact form. Each must be something the business published itself, with proof of where it was found. Work through the sources in order. Once every chosen type is found for a candidate, move on, and record each detail's source URL.

## What counts for each type

| Type | Counts when | Doesn't count |
|---|---|---|
| Email | Published on the business's site, profile, directory listing or registry entry | An address guessed from a naming pattern |
| Phone | A business landline or mobile published by the business or its directory listing | A private person's personal number |
| WhatsApp | Published as WhatsApp: a `wa.me/…` or `api.whatsapp.com` link, a WhatsApp button or icon, "WhatsApp: +…" text, or a WhatsApp Business listing | Any phone number assumed to be on WhatsApp |
| LinkedIn / social | The company page or profile linked from its website, or found by searching the company name | Profiles you'd need to log in or scrape to see |
| Contact form | The URL of the form on the company's own site or its directory "send enquiry" page | — |

Write phone and WhatsApp numbers in international format (`+91 98xxxxxxx`, `+44 20…`).

## Email ranking

When several emails are found, prefer:
1. A named decision-maker's business email (owner, director, head of the relevant team)
2. A department address that fits the offer: `sales@`, `purchase@`, `accounts@`, `marketing@`
3. A general address: `info@`, `contact@`, `enquiry@`

## 1. The company's own website

Most emails are found here. Check:
- The contact page, and contact pages in other languages (`/contact`, `/contact-us`, `/kontakt`, `/contacto`)
- The footer on the homepage
- About, team and leadership pages
- The privacy policy, terms, imprint or legal notice (EU sites must name a contact), and the cookie policy
- Careers or jobs pages (an HR address, useful to confirm the domain and naming)
- PDF brochures, catalogues, price lists, company profiles
- The page source: `mailto:`, `tel:` and `wa.me` links, WhatsApp chat widgets, and addresses written to hide from bots, such as `info [at] company [dot] com` or `info(at)company.com`. Convert these to a normal address.

If the contact details only show after JavaScript runs or a button is clicked, **use a browser tool if one is available** (Playwright MCP, Claude in Chrome, ChatGPT agent mode). Without one, note "contact form only" and give the form URL.

## 2. Search engines

- `"@company.com"`: finds the domain's addresses published anywhere
- `"Company Name" WhatsApp` and `"Company Name" phone`
- `"Company Name" email` and `"Company Name" "contact"`
- `site:company.com email` or `site:company.com "@"`
- `"Company Name" filetype:pdf`: brochures and tenders often list emails

## 3. The company's own social profiles

- **Facebook page**: "About" or "Intro" often shows the email, phone and a WhatsApp button. This is common for small businesses.
- **Instagram business profile**: the "Email", "Call" and WhatsApp contact buttons.
- **YouTube channel "About"**: some show "business inquiries"; if it asks for a CAPTCHA, skip it.
- **X or Threads bio**, and the link-in-bio page.
- **LinkedIn company page**: use only the website link shown on the public page. Don't scrape profiles.

## 4. Directories and member lists

- Trade associations and chambers of commerce: member directories often list emails
- Export promotion councils and trade fair exhibitor lists
- B2B directories: Kompass, Europages, Yellow Pages-style sites, and local ones. Some hide emails behind "send enquiry"; note the enquiry URL instead.
- Government tender portals and supplier lists

## 5. Business registries

Some countries publish a company's registered email in their business registry. India's MCA company master data is one example, though it shows a CAPTCHA, so the user must open it themselves. Check what the target country's registry shows, and note when it needs a human.

## 6. Paid tools (only with the user's consent)

If a paid email finder or lead database is connected and the user agrees to spend credits, use it only for top-scoring leads that still have no email.

## Checking what you found

- The address's domain should match the company website (or be a common free provider for very small businesses, which is common in some countries).
- If shell access is available, check the domain has mail servers: `nslookup -type=mx company.com`. No MX record means email to it will bounce.
- Don't send test emails, place calls or send WhatsApp messages to check a contact.
- If the same number appears in two independent sources (the website and a directory), note it in the reason column. It's more likely to be current.

## Never

- Never guess an address from a naming pattern (`firstname.lastname@`) and present it as found
- Never mark a number as WhatsApp unless the business published it as WhatsApp
- Never scrape LinkedIn or log into any site to see contact details
- Never bypass a CAPTCHA, login or paywall
- Never collect personal (non-business) emails or phone numbers of private individuals
