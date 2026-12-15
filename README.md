# Claude Lead Generation & Social Media Skill

A free **Claude skill** (also works in **ChatGPT**) for **B2B lead generation**, prospecting and **social media marketing**. Give it your website and a target country, and it finds active customers with verified contact details, drafts outreach, and writes social media posts. It returns:

- a business summary and ideal customer profile for that country, including partners who could refer customers
- a scored list of real prospects that are **still active in business** (live website, registry status, and at least 1 dated sign of activity in the last 12 months) with **the contact details you choose** (email, phone, WhatsApp, LinkedIn or social profile, contact form) and where each was found (`leads.csv`), plus prospects missing a must-have detail (`leads-incomplete.csv`)
- outreach drafts (email sequence and LinkedIn notes) in the local language
- 10 suggested social media platforms ranked for your country and audience; you pick, and it writes **3 ready-to-post posts for each platform you chose** with reach tactics, a 4-week calendar and a low-cost ad test

It never sends or publishes anything by itself. You review and send.

**Quick start:** [install it](#install), then type `/drs:help` in Claude Code, or `drs-help` in Claude.ai or ChatGPT. See [Commands](#commands) for everything you can type.

## Skills

| Skill | What it does |
|---|---|
| [`find-customers`](skills/find-customers/SKILL.md) | Website + country → ideal customer, active leads with your chosen contact details, outreach, social posts |

Reference guides the skill follows:
- [`activity-check.md`](skills/find-customers/references/activity-check.md): how the skill confirms a business is still trading
- [`contact-finding.md`](skills/find-customers/references/contact-finding.md): where to find published emails, phone and WhatsApp numbers, in order
- [`social-posts.md`](skills/find-customers/references/social-posts.md): platform menu, post format and reach rules for each platform
- [`lead-history.md`](skills/find-customers/references/lead-history.md): how the skill makes sure you never get the same lead twice
- [`similar-companies.md`](skills/find-customers/references/similar-companies.md): how `drs-similar` finds companies like one you name, near it
- [`timing-signals.md`](skills/find-customers/references/timing-signals.md): reasons to buy now, and how to find the decision-maker's published name
- [`social-prospecting.md`](skills/find-customers/references/social-prospecting.md): leads from Instagram, Facebook, X, LinkedIn, Reddit and Quora, within each platform's rules
- [`pipeline-and-replies.md`](skills/find-customers/references/pipeline-and-replies.md): the sales pipeline, the daily follow-up list and answering replies
- [`social-autoreply.md`](skills/find-customers/references/social-autoreply.md): automated replies for Instagram, Facebook and WhatsApp; saved replies for X and LinkedIn
- [`scripts/pipeline.py`](skills/find-customers/scripts/pipeline.py): the pipeline tracker
- [`scripts/lead_history.py`](skills/find-customers/scripts/lead_history.py): the lookup script the history uses

## Install

### Claude Code

```
/plugin marketplace add diptishsahoo/claude-lead-generation-social-media-skill
/plugin install drs@drs
```

The plugin also adds the **Playwright browser tool** ([Playwright MCP](https://github.com/microsoft/playwright-mcp)), so the skill can open contact pages and directory listings that need JavaScript or a click. It needs [Node.js](https://nodejs.org) installed. To let it work in your own Chrome tabs instead of a separate browser, install the "Playwright Extension" for Chrome and add the server with the `--extension` flag:

```
claude mcp add playwright-chrome -- npx @playwright/mcp@latest --extension
```

Then type `/drs:help`.

### Claude.ai (web and desktop)

1. Download the [`skills/find-customers`](skills/find-customers) folder as a ZIP. It holds `SKILL.md` and the `references` folder.
2. In Claude, go to **Settings → Capabilities → Skills**, then upload the ZIP.
3. Turn on web search. To let it open pages in a browser, use [Claude in Chrome](https://claude.com/chrome).

### ChatGPT

**With CloseLark (recommended).** No files to upload: CloseLark hands ChatGPT this skill when you ask for leads, and stores your lead history, pipeline and drafts.

1. In ChatGPT open [chatgpt.com/plugins](https://chatgpt.com/plugins), click **+** and choose **Add custom MCP server**.
2. Name it **CloseLark**, set the server URL to `https://app.closelark.com/mcp` and choose **OAuth**. Leave the client fields empty.
3. Connect it, sign in to CloseLark and click **Allow**.
4. In a chat with CloseLark turned on, type `drs-find yourcompany.com India` or ask in plain words.

**As a ChatGPT plugin (desktop app).** This repo is also a ChatGPT plugin: `plugin.json`, `mcp.json` and `skills/` bundle the skill with the CloseLark connection. Add the marketplace in `.agents/plugins/marketplace.json` (or run `codex plugin marketplace add diptishsahoo/claude-lead-generation-social-media-skill`), restart the ChatGPT desktop app, and install **CloseLark** from the Plugins Directory.

**Without CloseLark.** Create a custom GPT (**Explore GPTs → Create → Configure**), upload `SKILL.md`, the files in `references/` and `scripts/lead_history.py` under **Knowledge**, paste *Follow SKILL.md from your knowledge files exactly, and the reference files it points to. Start by asking for the website and target country.* into **Instructions**, and turn on **Web Search** and **Code Interpreter**. Each run gives you lead history files to attach next time.

### Any other AI assistant

Paste `SKILL.md` and the reference files into the chat or the system prompt. They're plain Markdown and don't depend on any one tool.

## How to use

### Commands

Type a command followed by your website and target country. In **Claude Code** they're slash commands (`/drs:leads`). In **Claude.ai and ChatGPT**, type the same word with a dash (`drs-leads`).

| Claude Code | Claude.ai / ChatGPT | What you get |
|---|---|---|
| `/drs:help` | `drs-help` | The menu of commands and options |
| `/drs:find example.com India` | `drs-find example.com India` | Full run: customer profile, active leads, outreach, social posts |
| `/drs:leads example.com India` | `drs-leads example.com India` | Active leads with the contact details you choose |
| `/drs:icp example.com India` | `drs-icp example.com India` | Ideal customer profile only |
| `/drs:outreach` | `drs-outreach` | Email and LinkedIn drafts for leads you paste or upload |
| `/drs:posts example.com India` | `drs-posts example.com India` | Social posts, reach tips and a 4-week calendar |
| `/drs:platforms example.com India` | `drs-platforms example.com India` | 10 suggested social platforms to choose from |
| `/drs:more 10 Mumbai` | `drs-more 10 Mumbai` | More leads after a run, skipping ones already found |
| `/drs:similar "XYZ Pvt Ltd" Pune` | `drs-similar "XYZ Pvt Ltd" Pune` | Active companies like the one you name, near it, as prospects for your business |
| `/drs:social example.com India` | `drs-social …` | Leads from Instagram and Facebook business profiles, plus people on X, LinkedIn, Facebook groups, Reddit and Quora asking for what you sell |
| `/drs:today` | `drs-today` | Today's follow-ups, replies and meetings, with drafts ready |
| `/drs:reply <paste>` | `drs-reply <paste>` | Sorts a reply, DM or comment, drafts your answer, updates the pipeline |
| `/drs:pipeline` | `drs-pipeline` | Leads by stage; `drs-pipeline acme.com replied` moves one |
| `/drs:autoreply on:ig,fb,wa` | `drs-autoreply …` | Automated replies and setup steps for Instagram, Facebook and WhatsApp; saved replies for X and LinkedIn |
| `/drs:history` | `drs-history` | How many leads you've received, and where your history files are. Add `folder <path>` to change the folder |

Plain words work too: *"Find customers in India for example.com"*. If you leave out the website or country, it asks.

### Options

Add any of these after a command:

| Option | Meaning | Example | Default |
|---|---|---|---|
| `n:` | number of leads | `n:30` | 25 |
| `must:` | contacts every lead must have | `must:email,wa` | `email` |
| `get:` | extra contacts to collect if found | `get:phone,li,form` | `phone,wa,li` |
| `city:` | cities or regions | `city:Pune,Ahmedabad` | whole country |
| `ind:` | industry focus | `ind:manufacturing` | worked out from your website |
| `on:` | social platforms | `on:li,ig,yt` | it suggests 10 and asks you to pick |
| `lang:` | language for outreach and posts | `lang:hi,en` | the country's main business language |
| `near:` | search radius for `drs-similar` | `near:50km`, `near:city` | `25km` |
| `as:` | for `drs-similar`: the company you name is a typical customer, or a competitor (no outreach) | `as:competitors` | `customers` |

**Contact codes:** `email`, `phone`, `wa` (WhatsApp), `li` (LinkedIn or social profile), `form` (contact form).

**Platform codes:** `li` LinkedIn, `x` X, `fb` Facebook, `ig` Instagram, `yt` YouTube, `tt` TikTok, `th` Threads, `pin` Pinterest, `wa` WhatsApp, `rd` Reddit, `qa` Quora, `tg` Telegram.

### Examples

```
/drs:find example.com Germany n:30 must:email get:phone
```
```
/drs:leads example.com India n:30 must:email,wa city:Pune,Ahmedabad ind:manufacturing
```
```
/drs:posts example.com UAE on:li,ig,yt
```
```
drs-icp example.com Brazil lang:pt
```
```
/drs:similar "XYZ Pvt Ltd" Pune near:30km n:20 must:email
```

**`drs-similar` in short:** name a company (with or without Pvt Ltd, Ltd, LLP, Inc and so on). The skill identifies it, shows you a one-line "similar to" profile (products, customers, industry code, size), then searches the same industrial estate, the same city and the surrounding area for active companies like it. Each lead gets `similar_because` and `distance` columns. If several companies share the name, it asks which one. It needs your own website from an earlier run in the chat, or asks for it.

### After a run

Ask for more without starting again:
- `/drs:more` or `/drs:more 10 Mumbai` (skips leads already found)
- `rewrite the emails shorter` or `make the emails more formal`
- `3 more posts for Instagram` or `posts in Hindi`
- `explain the score for <company>`
- `suggest platforms again`

### Your lead history: no repeats, ever

Every lead you receive is saved in two files, so no later run gives you the same company again, whatever website or country you search:

| File | For | What's in it |
|---|---|---|
| `drs-lead-history.csv` | You | Every lead you've received: date, run, company, contacts, score. Opens in Excel. |
| `drs-lead-index.md` | The skill | One short line of match keys per lead (website, email, phone, name and city) |

- **Claude Code:** on your first run the skill asks which folder to keep them in. Pick a OneDrive, Google Drive or Dropbox folder so they're backed up and shared across your computers. After that they update automatically. Type `/drs:history` to see totals, or `/drs:history folder <path>` to move them.
- **Claude.ai and ChatGPT:** these tools can't keep files between chats. After each run, save the two updated files the skill gives you, and attach them at the start of your next run.
- **Back up the folder** (OneDrive, Google Drive). The no-repeat guarantee lasts as long as the files do.

A lead counts as a repeat if its website, email, email domain, phone or WhatsApp number, or company name and city match one you've received. The check runs through a small script and prints only the matches, so it costs very few tokens, even with thousands of leads in your history.

### Files you get

| File | What's in it |
|---|---|
| `business-and-icp.md` | Business summary, proof check, ideal customer profile, partners |
| `leads.csv` | Active leads with every must-have contact, sources, activity evidence and score. Opens in Excel or Google Sheets. |
| `leads-incomplete.csv` | Leads missing a contact detail or with activity unconfirmed, for you to check |
| `outreach.md` | Email sequence and LinkedIn notes per segment, with a personal line for each lead |
| `social-posts.md` | Platform picks, ready-to-post posts, reach checklist, calendar, ad test |

In ChatGPT and Claude.ai these may appear as downloadable files or as sections in the chat.

### From leads to sales

Every active lead goes into `drs-pipeline.csv`, in the same folder as your lead history. Each working day:

1. Type **`drs-today`**. You get the replies to answer, meetings to prepare, follow-ups due (day 3 and day 7 after the first message) and new leads to contact, each with a draft.
2. Send them yourself, then tell the skill what you sent (or `drs-pipeline <company> contacted`). It sets the next follow-up date.
3. When someone answers, by email, WhatsApp or a social DM or comment, paste it after **`drs-reply`**. It sorts the reply (interested, question, objection, not now, unsubscribe), drafts your answer from your own website, and moves the lead on.
4. After 3 messages with no reply, a lead rests for 90 days, then comes back with a new reason to talk. Anyone who asks not to be contacted is never contacted again.

Leads with a **timing signal** (hiring for a related role, expansion, funding, a tender, a leadership change) or people **asking now** for what you sell come first, and their first message mentions it. Where the owner or director's name is published, messages are addressed to them.

**Automated replies** (`drs-autoreply`) run in Meta Business Suite, ManyChat or the WhatsApp Business app, which only answer people who message or comment first. The skill writes the messages and setup steps; it never automates cold DMs, and never automates anything on LinkedIn.

### Claude Code plugin commands

| Command | What it does |
|---|---|
| `/plugin marketplace update drs` | Get the latest version of the skill |
| `/plugin` | See installed plugins, turn this one on or off |
| `/plugin uninstall drs@drs` | Remove it |

## Good to know

- **Active businesses only:** every lead has a live website, your must-have contacts, and at least 1 dated sign of activity from the last 12 months (website updates, registry status, job posts, social posts, news, filings), shown with links. Closed, struck-off or dormant businesses are dropped; anything unclear goes to the incomplete list for you to check.
- **You choose the contact details:** email, phone, WhatsApp, LinkedIn or social profile, contact form, and which ones a lead must have (email by default). The skill keeps searching until it has the number of leads you asked for with every must-have detail, checking up to 3 times as many companies. It tells you if it falls short.
- **Published business contact details only.** It never guesses emails, never assumes a phone number is on WhatsApp, never buys or scrapes bulk lists, never scrapes LinkedIn, and never bypasses logins or CAPTCHAs, even with a browser tool.
- **Works with CloseLark:** if the CloseLark CRM is connected to Claude Code over MCP, the skill keeps your lead history and pipeline there instead of local files, and saves each email draft beside the contact. You review and click Send in CloseLark.
- **Check the law where you send.** GDPR (EU/UK), CAN-SPAM (US), CASL (Canada), DPDP and TRAI rules (India) and others apply to cold outreach.

## Roadmap

- [x] `find-customers` v0.1: ideal customer profile, free lead search, scoring, outreach, social plan
- [x] v0.2: active-business check, choose contact details (email, phone, WhatsApp, social, form), browser support (Playwright), partner leads, 10-platform menu with ready-to-post content and reach tactics
- [x] v0.3: short `drs` commands and options, built-in help
- [x] v0.4: lifetime lead history, so no lead is delivered twice
- [x] v0.5: `drs-similar`, companies like one you name, near it
- [x] v0.6: sales pipeline, `drs-today`, `drs-reply`, timing signals, decision-makers, social prospecting, social auto-replies
- [x] v0.7: CloseLark connection: history, pipeline and email drafts in the CloseLark CRM
- [ ] `drs-offer`, `drs-call`, `drs-proposal`: offer and proof, meeting prep, proposals
- [ ] `drs-site`: website conversion audit
- [ ] `weekly-report`: summarise results and suggest next week's actions
- [ ] Country notes: local platforms, tone and laws per country

## Contributing

This plugin is proprietary and doesn't accept outside contributions or pull requests.

## License

Proprietary, all rights reserved. You may install and use it only with a CloseLark account; copying, changing, sharing or selling it isn't allowed. See [LICENSE](LICENSE). Versions published before 0.7.1 were under the MIT License.
