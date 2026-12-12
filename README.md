# Social Media Management and Marketing Skills

AI skills that help a business find customers and grow on social media. Give the skill your website and a target country, and it returns:

- a business summary and ideal customer profile for that country
- a scored list of real prospects from free public sources (`leads.csv`)
- outreach drafts (emails and LinkedIn notes) in the local language
- a 30-day social media plan

It never sends anything by itself. You review the drafts and send them.

## Skills

| Skill | What it does |
|---|---|
| [`find-customers`](skills/find-customers/SKILL.md) | Website + country → ideal customer, leads, outreach, social plan |

## Install

### Claude Code

```
/plugin marketplace add diptishsahoo/Social-Media-Management-and-Marketing-Skill
/plugin install social-marketing-skills@social-marketing-skills
```

Then ask: *"Find customers in Germany for https://example.com"*.

### Claude.ai (web and desktop)

1. Download [`skills/find-customers`](skills/find-customers) as a ZIP (the folder with `SKILL.md` inside).
2. In Claude, go to **Settings → Capabilities → Skills**, then upload the ZIP.
3. Turn on web search, then ask the same question.

### ChatGPT

1. Create a custom GPT (**Explore GPTs → Create → Configure**).
2. Paste the text of [`SKILL.md`](skills/find-customers/SKILL.md), everything below the `---` header, into **Instructions**.
3. Turn on **Web Search** (and **Code Interpreter** so it can make the CSV file).

### Any other AI assistant

Paste `SKILL.md` into the chat or the system prompt. It's plain Markdown and doesn't depend on any one tool.

## Good to know

- **Free sources first**: web search, company websites, directories, public registries, job posts, forums. Paid lead databases are optional and only used if you agree.
- **Published business contacts only.** The skill never guesses personal emails and never scrapes LinkedIn.
- **Check the law where you send.** GDPR (EU/UK), CAN-SPAM (US), CASL (Canada), DPDP (India) and others apply to cold outreach.

## Roadmap

- [x] `find-customers`: ideal customer profile, free lead search, scoring, outreach, social plan
- [ ] `social-content`: turn the plan into ready-to-post captions, carousels and short video scripts
- [ ] `outreach-followup`: track replies and write the next message
- [ ] `weekly-report`: summarise results and suggest next week's actions
- [ ] Country notes: local platforms, tone and laws per country

## Contributing

Pull requests are welcome. Keep each skill in its own folder under `skills/`, with a `SKILL.md` that has `name` and `description` in its header. Bump `version` in `.claude-plugin/plugin.json` when you change a skill.

## License

[MIT](LICENSE)
