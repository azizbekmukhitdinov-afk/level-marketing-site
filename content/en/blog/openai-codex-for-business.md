---
title: OpenAI Codex for business: what it is, pricing and risks
description: OpenAI Codex as of December 2026: which ChatGPT plans include it, the price, what a business owner without a programmer can realistically build, versus Claude Code and Cursor.
date: 2026-12-11
slug: openai-codex-for-business
type: article
tags: OpenAI Codex, Codex CLI, coding agent, AI for business, automation
key: openai-codex-biznes-uchun
rubric: biznes
---

OpenAI Codex is OpenAI's agent that writes, reviews and prepares code. According to OpenAI's help page it is included across ChatGPT plans, including Free and Go, but the cloud mode (Codex Cloud) is not available on Free and Go. There is no separate "Codex subscription": access comes with your ChatGPT plan.

## OpenAI Codex: what it is and where it runs

Codex is an agent that writes code for you: you state a task in plain language, it reads files, changes them and shows the result. [OpenAI's help page](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan) lists five places where it runs:

| Where | What it is |
|---|---|
| Desktop app | Codex mode in the ChatGPT desktop app |
| Codex CLI | through the terminal ("openai codex cli") |
| IDE extension | inside a code editor |
| Codex web | chatgpt.com/codex |
| Codex Cloud | on OpenAI's computers; keeps working while your computer sleeps |

For an owner with no coding background the easiest start is the desktop app or the web. The terminal (CLI) needs command-line work. Codex CLI is open source under the Apache 2.0 licence, and its code is [on GitHub](https://github.com/openai/codex) (the search "openai codex github" leads to that page).

## OpenAI Codex pricing: which plans include it

Codex has no separate price: it is part of the ChatGPT plan. According to the [Codex pricing page](https://learn.chatgpt.com/docs/pricing) as of December 2026:

| Plan | Price | What Codex offers |
|---|---|---|
| Free | $0 | quick, light coding tasks (in the desktop app, subject to rollout) |
| Go | $8/month | light coding tasks |
| Plus | $20/month | web, CLI, IDE and iOS; cloud integrations; credits can be added |
| Pro | from $100 | tiers of $100, $200 or $500 |
| Business | $20 per user (billed annually, 2+ users) or $25 (monthly) | credits can be added |
| API key | at API rates | no cloud features such as GitHub review or Slack |

For anyone searching for a way to buy an OpenAI Codex subscription: no separate Codex subscription is sold; you need Plus or higher. On plan structure: [ChatGPT pricing: Free, Go, Plus, Pro and Business plans](/en/blog/chatgpt-plans-pricing/). Paying from Uzbekistan is covered in that article too. Lists and names change within months, so check [chatgpt.com/pricing](https://chatgpt.com/pricing) before paying.

## Codex limits: 5-hour windows and weekly windows

Codex usage is counted in two windows: five hours and a week. The help page gives no exact message counts per plan: Settings > Usage or the `/status` command in the CLI shows what is left. Use depends on the model, task complexity and context; long-running tasks use more.

The pricing page gives Plus and standard Business an approximate range of local messages per five hours (depending on the model: hundreds on a light one, tens on a powerful one). When the limit runs out you can buy credits: Plus and Pro users can buy credits without changing plan, and Business has credit plans. The takeaway for an owner: start with a small task, because big requests like "rewrite the whole site" eat the limit fast.

## What a non-programmer owner can build

A realistic result: small scripts, internal tools and simple site fixes. Do not launch a system that takes customer payments or handles personal data without a programmer. Three concrete tasks:

### 1. A script that cleans an Excel export

> The folder contains sales.csv. Write a Python script: make column names consistent, convert phone numbers to +998XXXXXXXXX, remove duplicate rows and save to clean.csv. Do not change the original file. Print how many rows were removed.

Check the result by comparing 20 rows by hand.

### 2. A small internal calculator

> Write a single HTML page: I enter a product price, a discount percentage and a delivery cost, and it shows the total in soums. No server needed. Add comments to the code.

A page like this works for customer conversations or for staff. Check any formula that handles money with a calculator.

### 3. A simple site fix

> Here is a copy of the site. Replace the phone number on the home page with [new number] and change the "Starter" row in the price table to 500,000 soums. Touch nothing else. List what changed.

Work only on a copy. Do not publish changes to the live server until a developer has looked at them.

## From Level Marketing's experience: what to settle before a coding agent

Level Marketing is a marketing agency in Tashkent: 3 years old, 25+ specialists (targeting, SMM, video, analytics), 30+ brands, more than 200 projects and over $700,000 of ad budgets in Meta accounts. We want automation, but before any tool we settle one question: which process are we speeding up.

In our six-step process (brief and point A, strategy, content, launch, optimisation, report and point B) it is easy to say where a coding agent helps: cleaning reports, preparing tables, simple pages. Strategy and client conversations stay with people.

The AI assistant in our own CRM checks the quality of sales calls and reminds the team about leads with no call: a machine does the work and a person supervises. The same rule applies to a coding agent: you check the result and never trust the word "done".

The numbers say the same. Across our ad accounts the average cost per lead is about $1.59 in education and $2.02 in real estate and construction (averages for lead-form ads, not sales). If leads arrive but tables and reports are a mess, even the best coding agent will not fix that: put the process in order first.

We studied about 3,000 of our own ad videos; a machine did much of the work and people drew the rules. If you are not sure which part of your processes deserves automation, leave a request for a [free audit](/en/request/).

## OpenAI Codex vs Claude Code and Cursor

All three help write code, but they are products of different companies used in different ways. The comparison rests on official descriptions; check exact plans and limits on each official page.

| Criterion | Codex | Claude Code | Cursor |
|---|---|---|---|
| Maker | OpenAI | Anthropic | Cursor (a separate company) |
| How you sign in | through a ChatGPT plan | through its own account | code editor app |
| Terminal | Codex CLI, open source | terminal tool | inside the editor |
| For an owner | convenient if you have ChatGPT | detailed in its own article | you need to be comfortable with an editor |

More: [Claude Code: what it is and what a non-coder can build](/en/blog/claude-code-for-business/) and [Cursor AI for business: what it is, pricing and risks](/en/blog/cursor-ai-for-business/). A general rule for choosing: start with a subscription you already pay for. If you have ChatGPT Plus, try Codex at no extra cost, then compare with another. All AI tools by task: [AI tools comparison for business: which tool for which task](/en/blog/ai-tools-comparison/).

## Risks and safety rules

A coding agent changes files and runs commands, so a mistake can be expensive. Rules:

1. **Work on a copy.** Back up the file and the site.
2. **Do not hand over passwords and keys.** API keys, bank and CRM passwords never go in a prompt.
3. **Read every approval request.** If the agent asks permission to run a command, read what it will do and do not click "yes" blindly.
4. **Review the changes.** Ask for a list of changes and check it before running.
5. **Do not upload customer data.** Use made-up data for tests; rules: [AI and data privacy: what never to paste and which plan to use](/en/blog/ai-data-privacy/).
6. **Do not publish to a live system without a developer's review.**

The help page also mentions settings changes: for example, in newer CLI versions the `untrusted` approval policy is no longer supported. So do not copy old guides; read the current documentation.

## Calculation: when a script pays off

Illustrative example: an accountant cleans 3 Excel exports by hand every week, 40 minutes each. That is 2 hours a week, about 8 hours a month.

| Option | One-off | Per month |
|---|---|---|
| By hand | 0 | 8 hours |
| Codex script | 2 hours (writing and checking) | about 1 hour (eyeballing the result) |
| Saving | | about 7 hours |

The saving is about 7 hours a month, hundreds of hours over 12 months. But if the export format changes, the script breaks and needs fixing. So whoever runs it must understand what it does. The numbers are illustrative.

## Questions and answers

### Is OpenAI Codex free?

The help page says Codex is included across ChatGPT plans, including Free and Go, but Codex Cloud is not on Free and Go. Usage is limited.

### Can I download OpenAI Codex?

You can install the CLI with the commands on its GitHub page (for example `npm install -g @openai/codex`) or use the desktop app; the CLI signs in with a ChatGPT account. Download only from official sources.

### Can I use it without programming knowledge?

For small tasks, yes, but checking the result and keeping backups is on you. A system that handles money and customer data needs a developer.

### Should I choose Codex or Claude Code?

Start with the subscription you already have and compare both on one concrete task. That is the most reliable way.

## Conclusion

Codex is a coding agent that comes with your ChatGPT plan: it helps with scripts, small tools and simple fixes, but checking results and safety stay with you. Start with a small task on a copy and watch the usage counter. If you do not know which process is worth automating, use Level Marketing's free audit.

## More on this topic

- [Claude Code: what it is and what a non-coder can build](/en/blog/claude-code-for-business/)
- [Cursor AI for business: what it is, pricing and risks](/en/blog/cursor-ai-for-business/)
- [ChatGPT pricing: Free, Go, Plus, Pro and Business plans](/en/blog/chatgpt-plans-pricing/)
