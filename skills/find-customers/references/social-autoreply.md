# Automated replies on social media (`drs-autoreply`)

The skill writes the replies and the setup steps. The automation itself runs in each platform's own tools, because a skill only runs when the user starts it. The skill never connects to accounts or sends anything.

## What each platform allows

| Platform | Automated replies | Use |
|---|---|---|
| Instagram (business or creator account) | Yes, to people who message or comment first | **Meta Business Suite** (free): instant reply, FAQ buttons, away message, keyword replies. For **comment-to-DM** ("comment PRICE and we'll DM you the price list"), a Meta-approved tool such as ManyChat |
| Facebook Page | Yes, the same way | Meta Business Suite for Messenger; ManyChat or similar for comment-to-DM |
| X | Only to people who asked (they DM you or ask for a reply) | X's own DM welcome message where available, or an API-based tool. Automated replies or mentions to people who didn't ask break X's automation rules |
| LinkedIn | No | Saved replies the user pastes by hand. Tools that automate LinkedIn messages break its terms |
| WhatsApp Business app | Yes, to people who message first | Greeting message, away message, quick replies, catalogue |

Never set up automated messages to people who haven't contacted the business: no cold DMs, no auto-follow, no auto-comment on others' posts. Point to each tool's own help pages for current plans and limits rather than quoting prices.

## What to write

Base everything on the business summary and the website. Never invent prices, features, offers or delivery times; ask the user for anything the site doesn't say.

1. **Welcome or instant reply** (under 300 characters): thanks, what the business does in one line, and 3 to 4 buttons or numbered options, such as Prices, Book a demo, Talk to a person, Support.
2. **FAQ answers** (5 to 8): the questions buyers ask most, each under 400 characters, each ending with a next step.
3. **Keyword replies**: keyword, reply, and the link or file to send. For example `PRICE` → price list link; `DEMO` → booking link; `HELP` → hand over to a person.
4. **Qualifying questions** (2 or 3, one at a time): what they need, business size or quantity, timeline. Save the answers so a person can follow up.
5. **Comment-to-DM flow** (Instagram and Facebook): the post call to action ("Comment GUIDE and I'll send it to you"), the public reply to the comment ("Sent! Check your DMs"), the DM with the link, and one follow-up question.
6. **Away message**: business hours, when a person will reply, and a self-serve link.
7. **Handover to a person**: when someone types "person", asks about a custom quote, complains, or answers the qualifying questions as a good fit. Say a person will reply by a stated time.
8. **Saved replies** for X and LinkedIn DMs and for comments, for the user to paste by hand.

Write in the languages the audience uses (for India, often English plus Hindi or the regional language).

## Setup steps to give the user

For each platform the user chose, give numbered steps for the tool named above, where to paste each message, and how to test it from a second account. Add:
- Reply to every lead within the same working day, because interest fades fast. On Instagram and Messenger, businesses generally have a 24-hour window after the person's last message to reply freely.
- Every person who shows interest goes into the pipeline: `python scripts/pipeline.py add --company "<name or @handle>" --channel <platform> --social <profile url> --note "<what they asked>"`.
- Check the automation weekly: which keywords people use, and which questions the FAQ misses.
