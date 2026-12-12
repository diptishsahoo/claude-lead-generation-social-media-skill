# Social Media Management and Marketing Skills

AI skills that help a business find customers and grow on social media. Give the skill your website and a target country, and it returns:

- a business summary and ideal customer profile for that country, including partners who could refer customers
- a scored list of real prospects that are **still active in business** (registry status, live website, and at least 2 dated signs of activity in the last 12 months) with **the contact details you choose** (email, phone, WhatsApp, LinkedIn or social profile, contact form) and where each was found (`leads.csv`), plus prospects missing a must-have detail (`leads-incomplete.csv`)
- outreach drafts (email sequence and LinkedIn notes) in the local language
- 10 suggested social media platforms ranked for your country and audience; you pick, and it writes **3 ready-to-post posts for each platform you chose** with reach tactics, a 4-week calendar and a low-cost ad test

It never sends or publishes anything by itself. You review and send.

**Quick start:** [install it](#install), then type `help` or *"Find customers in India for https://example.com"*. See [How to use](#how-to-use) for modes, options and example requests.

## Skills

| Skill | What it does |
|---|---|
| [`find-customers`](skills/find-customers/SKILL.md) | Website + country → ideal customer, active leads with your chosen contact details, outreach, social posts |

Reference guides the skill follows:
- [`activity-check.md`](skills/find-customers/references/activity-check.md): how the skill confirms a business is still trading
- [`contact-finding.md`](skills/find-customers/references/contact-finding.md): where to find published emails, phone and WhatsApp numbers, in order
- [`social-posts.md`](skills/find-customers/references/social-posts.md): platform menu, post format and reach rules for each platform

## Install

### Claude Code

```
/plugin marketplace add diptishsahoo/Social-Media-Management-and-Marketing-Skill
/plugin install social-marketing-skills@social-marketing-skills
```

The plugin also adds the **Playwright browser tool** ([Playwright MCP](https://github.com/microsoft/playwright-mcp)), so the skill can open contact pages and directory listings that need JavaScript or a click. It needs [Node.js](https://nodejs.org) installed. To let it work in your own Chrome tabs instead of a separate browser, install the "Playwright Extension" for Chrome and add the server with the `--extension` flag:

```
claude mcp add playwright-chrome -- npx @playwright/mcp@latest --extension
```

Then ask: *"Find customers in Germany for https://example.com"*.

### Claude.ai (web and desktop)

1. Download the [`skills/find-customers`](skills/find-customers) folder as a ZIP. It holds `SKILL.md` and the `references` folder.
2. In Claude, go to **Settings → Capabilities → Skills**, then upload the ZIP.
3. Turn on web search. To let it open pages in a browser, use [Claude in Chrome](https://claude.com/chrome).

### ChatGPT

1. Create a custom GPT (**Explore GPTs → Create → Configure**).
2. Under **Knowledge**, upload `SKILL.md` and the 3 files in `references/` (`activity-check.md`, `contact-finding.md`, `social-posts.md`).
3. In **Instructions**, paste:
   > Follow SKILL.md from your knowledge files exactly, and the reference files it points to. Start by asking for the website and target country.
4. Under **Conversation starters**, add:
   - `help`
   - `Find customers for my website in my country`
   - `Leads only: must have email and WhatsApp`
   - `Social posts only: suggest platforms for my business`
5. Turn on **Web Search** and **Code Interpreter** (for the CSV files). For pages that need clicking, use ChatGPT's agent mode.

### Any other AI assistant

Paste `SKILL.md` and the 3 reference files into the chat or the system prompt. They're plain Markdown and don't depend on any one tool.

## How to use

### 1. Start it

Type your request in plain words. The skill starts on its own when you mention finding customers, leads or social media posts along with a website and a country:

```
Find customers in India for https://example.com
```

Or call it directly:
- **Claude Code:** `/social-marketing-skills:find-customers Find customers in India for https://example.com`
- **Claude.ai:** mention the skill: *"Use the find-customers skill for https://example.com in India"*
- **ChatGPT:** open your custom GPT and type the request, or tap a conversation starter

If you leave out the website or country, it asks for them.

### 2. Get help inside the chat

Type **`help`** (or "options", "what can you do") at any time. It shows the modes, options and example requests below.

### 3. Modes

Just say the words in your message:

| Say | You get |
|---|---|
| *(nothing extra)* or **full run** | Customer profile, active leads, outreach drafts, social posts |
| **leads only** | Customer profile and active leads with contact details |
| **outreach only** | Email and LinkedIn drafts for leads you paste or upload |
| **social posts only** | 10 suggested platforms, posts for the ones you pick, reach tips, 4-week calendar |
| **customer profile only** | Who to target, their pains, and where to find them |

### 4. Options

Add any of these to your message:

| Option | Example | Default |
|---|---|---|
| Contact details | `contacts: email, phone, WhatsApp` | Email, plus phone, WhatsApp and social when found |
| Must-have contacts | `must have: email and WhatsApp` | Email |
| Number of leads | `30 leads` | 25 |
| City or region | `in Pune and Ahmedabad` | Whole country |
| Industry focus | `only manufacturers` | Worked out from your website |
| Social platforms | `platforms: LinkedIn, Instagram, YouTube` or `suggest platforms` | It suggests 10 and asks you to pick |
| Language | `in Hindi and English` | The country's main business language |

### 5. Example requests

```
Find 30 customers in Germany for https://example.com, contacts: email and phone, must have email
```
```
Leads only: manufacturers in Pune and Ahmedabad for https://example.com, must have email and WhatsApp
```
```
Social posts only for https://example.com in the UAE, platforms: LinkedIn, Instagram, YouTube
```
```
Customer profile only for https://example.com in Brazil, in Portuguese
```

### 6. After a run

Ask for more without starting again:
- `more leads` or `10 more leads in Mumbai` (skips leads already found)
- `rewrite the emails shorter` or `make the emails more formal`
- `3 more posts for Instagram` or `posts in Hindi`
- `explain the score for <company>`
- `suggest platforms again`

### 7. Files you get

| File | What's in it |
|---|---|
| `business-and-icp.md` | Business summary, proof check, ideal customer profile, partners |
| `leads.csv` | Active leads with every must-have contact, sources, activity evidence and score. Opens in Excel or Google Sheets. |
| `leads-incomplete.csv` | Leads missing a contact detail or with activity unconfirmed, for you to check |
| `outreach.md` | Email sequence and LinkedIn notes per segment, with a personal line for each lead |
| `social-posts.md` | Platform picks, ready-to-post posts, reach checklist, calendar, ad test |

In ChatGPT and Claude.ai these may appear as downloadable files or as sections in the chat.

### Claude Code plugin commands

| Command | What it does |
|---|---|
| `/plugin marketplace update social-marketing-skills` | Get the latest version of the skill |
| `/plugin` | See installed plugins, turn this one on or off |
| `/plugin uninstall social-marketing-skills@social-marketing-skills` | Remove it |

## Good to know

- **Active businesses only:** every lead shows its last activity date and the evidence (job posts, social posts, news, filings) with links. Closed, struck-off or dormant businesses are dropped; anything unclear goes to the incomplete list for you to check.
- **You choose the contact details:** email, phone, WhatsApp, LinkedIn or social profile, contact form, and which ones a lead must have (email by default). The skill keeps searching until it has the number of leads you asked for with every must-have detail, checking up to 3 times as many companies. It tells you if it falls short.
- **Published business contact details only.** It never guesses emails, never assumes a phone number is on WhatsApp, never buys or scrapes bulk lists, never scrapes LinkedIn, and never bypasses logins or CAPTCHAs, even with a browser tool.
- **Check the law where you send.** GDPR (EU/UK), CAN-SPAM (US), CASL (Canada), DPDP and TRAI rules (India) and others apply to cold outreach.

## Roadmap

- [x] `find-customers` v0.1: ideal customer profile, free lead search, scoring, outreach, social plan
- [x] v0.2: active-business check, choose contact details (email, phone, WhatsApp, social, form), browser support (Playwright), partner leads, 10-platform menu with ready-to-post content and reach tactics
- [ ] `outreach-followup`: track replies and write the next message
- [ ] `weekly-report`: summarise results and suggest next week's actions
- [ ] Country notes: local platforms, tone and laws per country

## Contributing

Pull requests are welcome. Keep each skill in its own folder under `skills/`, with a `SKILL.md` that has `name` and `description` in its header. Bump `version` in `.claude-plugin/plugin.json` when you change a skill.

## License

[MIT](LICENSE)
