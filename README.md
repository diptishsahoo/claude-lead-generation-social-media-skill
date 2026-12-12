# Social Media Management and Marketing Skills

AI skills that help a business find customers and grow on social media. Give the skill your website and a target country, and it returns:

- a business summary and ideal customer profile for that country, including partners who could refer customers
- a scored list of real prospects that are **still active in business** (registry status, live website, and at least 2 dated signs of activity in the last 12 months) with **the contact details you choose** (email, phone, WhatsApp, LinkedIn or social profile, contact form) and where each was found (`leads.csv`), plus prospects missing a must-have detail (`leads-incomplete.csv`)
- outreach drafts (email sequence and LinkedIn notes) in the local language
- 10 suggested social media platforms ranked for your country and audience; you pick, and it writes **3 ready-to-post posts for each platform you chose** with reach tactics, a 4-week calendar and a low-cost ad test

It never sends or publishes anything by itself. You review and send.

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
4. Turn on **Web Search** and **Code Interpreter** (for the CSV files). For pages that need clicking, use ChatGPT's agent mode.

### Any other AI assistant

Paste `SKILL.md` and the 3 reference files into the chat or the system prompt. They're plain Markdown and don't depend on any one tool.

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
