---
title: Google Antigravity: what it is, pricing, free tier and uses
description: What Google Antigravity is, free and Pro plans as of December 2026, availability in Uzbekistan, how it differs from Gemini CLI and Jules, with prompts and risks.
date: 2026-12-11
slug: google-antigravity-for-business
type: article
tags: Google Antigravity, AI agent, Gemini, AI code editor, software development
key: google-antigravity-biznes-uchun
rubric: biznes
---

Google Antigravity is Google's agent-first development platform: you give a task, several AI agents work in parallel, write code, check it in a browser and hand back the result as a report. As of December 2026 there is a free tier, and Uzbekistan appears on the official list of available countries. For a business owner it is a tool for a prototype, a landing page or a data script, but the agent runs commands, so supervision is a must.

## What Google Antigravity is and what it includes

The official [antigravity.google](https://antigravity.google/) calls it an "agentic development platform". It is not one program but five surfaces: the Antigravity App (a control centre for several agents), the CLI (terminal), the IDE (a full code editor), editor extensions and a Python SDK. Apps are offered for macOS, Windows, Linux and Googlebook. We found no Android download on the official site: a search for "antigravity google android" can lead to third-party sites, so be careful.

The idea: the agent does not just complete a line, it splits the task, writes an implementation plan, executes, and leaves "artifacts": the plan, a walkthrough of what was done, and screenshots. You review those artifacts rather than the code.

## What it is for, and how it differs from Gemini CLI and Jules

Google had three similar products, and the picture has changed.

| Product | What it was | Status in December 2026 |
|---|---|---|
| Antigravity | agent platform: app, IDE, CLI, SDK | main direction, free tier available |
| Gemini CLI | terminal agent | free users and Google AI Pro/Ultra subscribers moved to Antigravity CLI, details: [Gemini CLI](/en/blog/gemini-cli-for-business/) |
| Jules | asynchronous agent for GitHub | shuts down on 31 December 2026: [Google Jules](/en/blog/google-jules-for-business/) |

In its official Jules shutdown notice Google says the lessons feed products such as Antigravity. So if you read about Jules or Gemini CLI, today all roads lead to Antigravity.

## Google Antigravity pricing and free tier

The [antigravity.google/pricing](https://antigravity.google/pricing) page shows, as of December 2026:

| Plan | For whom | What it gives |
|---|---|---|
| Individual, $0 | personal account | app, CLI, IDE extensions, SDK; a baseline quota refreshed weekly; model Gemini 4 Hydrogen |
| Google AI Pro | daily users | quota refreshed every 5 hours, higher weekly limit, Gemini 4 Neon, Carbon, Hydrogen, Orchestrator, Claude Sonnet 5.5 and Opus 5.5 (thinking) |
| Google AI Ultra | heaviest agent use | highest quota, full access to partner models |
| Gemini Enterprise | organisations | Standard/Plus plans from $30 per seat, or pay as you go |

The monthly price of Pro and Ultra is not shown on the Antigravity page; it sits on Google's AI plans page, so we quote no figure: check before paying. Quotas depend on task complexity, and trial users may get lower limits.

One important detail: Pro and Ultra do not apply to Google Workspace accounts (on a company domain such as you@company.uz). They get a limited starter quota; for more you choose a personal account, pay as you go through Google Cloud, or Gemini Enterprise ([FAQ](https://antigravity.google/docs/faq)).

## Does Antigravity work in Uzbekistan, and how to download it

The official FAQ lists the countries where Antigravity is available, and Uzbekistan is on it. Uzbekistan is not on the list of regions that cannot buy a Google One AI plan. Two caveats: the user must be 18 or older, and the account's country (per Google's terms) must be on the list. Check that your card is accepted before subscribing; we cannot confirm it.

Download from the Download section of the site, only from the official domain. There is no official statement on Uzbek language quality: English or Russian is safer for simple tasks, and Uzbek site copy should always be checked by a person.

## How to use Antigravity: 3 concrete jobs

**1. A landing page prototype.** Prompt: "Build a one-page site for a dental clinic: headline, 3 services, a price table, a lead form (name, phone +998). After submit show a Thank you page. Show me the plan first and write code only after I approve." You receive a plan and a screenshot as artifacts. It is a prototype: before launch a developer or you verify the text, prices and phone number.

**2. A data script.** Prompt: "The folder has 3 files: meta_mar.csv, meta_apr.csv, meta_may.csv. Columns: campaign, spend, leads. For each campaign compute cost per lead (spend ÷ leads) and put the 5 most expensive into a table. Do not touch the original files; write the result to a new file."

**Calculation (illustrative example).** Campaign A: spend $1,200, leads 600, cost per lead $2.00. Campaign B: spend $900, leads 180, cost per lead $5.00. The script flags B as expensive. But cost per lead is not a sale: B may bring good-quality leads. So compare the output with deal stages in your CRM.

**3. Testing a form in the browser.** The agent can drive a browser (browser use). Prompt: "Fill in the lead form on our site with test data and confirm that the Thank you page opens. Do not enter real phone numbers. Do not visit other sites." The browser has allowlist and denylist settings: turn them on.

## From Level Marketing's experience: before you trust an agent with a pile of data

We are a marketing agency in Tashkent: 3 years in business, more than 25 specialists, more than 30 brands and over 200 projects, with more than $700,000 of ad budgets run in Meta accounts.

The data-script job is familiar to us: we transcribed about 3,000 of our own ad videos and compared hook rate, hold rate and cost per lead. That volume cannot be watched by hand. The lesson for you: write down which metric you will decide on first, and only then ask the agent to calculate. Without a precise question a good-looking table turns out meaningless.

Average cost per lead across our ad accounts (Meta lead-form ads, all periods to November 2026) varies sharply by niche:

| Niche | Average cost per lead |
|---|---|
| Education | $1.59 |
| Clinics and medicine | $0.49 |
| B2B and production | $1.89 |
| Furniture and interior | $4.39 |

Rule: if your script computes cost per lead, compare it with your own niche, not with a "universal norm". And do not decide on cost per lead alone: check whether the lead was called. Our CRM has an AI assistant that checks the quality of sales calls and reminds the team about leads with no call. We follow a rule of replying to a lead within 30 minutes, so next to cost per lead your report should show response speed.

Take this as practitioner advice on reading ad numbers, not as a tool review. Whoever analyses your ad report, [leave a request for a free audit](/en/request/).

## Risks: the agent runs commands

An agent does not only write text: it executes terminal commands, changes files and controls a browser. So the rules are:

- Turn on Permissions and the terminal sandbox; use automatic mode only in a test folder. The docs group these under "Security and settings".
- Do not give the agent real passwords, API keys or a customer base. More: [AI and data privacy](/en/blog/ai-data-privacy/).
- Data collection can be switched off in settings, and the terms are in Google's Terms of Service. Read what is stored on your plan.
- Run results on a test copy first, and keep changes in git so they can be rolled back.
- The quota can run out quickly: the free tier will not carry a big project.

Claude models are also available inside Antigravity, but only on paid plans. For comparison: [Cursor AI](/en/blog/cursor-ai-for-business/) is a separate editor, while Antigravity is a control centre for agents; we covered general concepts in [AI agents for business](/en/blog/ai-agent-for-business/).

## Who it is for, and who it is not for

| Situation | Verdict |
|---|---|
| You need a prototype or internal script and check it with a developer | Try the free tier |
| You want a landing idea from a design | [Google Stitch](/en/blog/google-stitch-for-business/) is simpler |
| A system with a customer base and payments | Only under a developer's control |
| You expect a "finished site" without checking | No: agents make mistakes |

## Questions and answers

### Is Google Antigravity free?

Yes, a personal account gets a $0 plan: a baseline quota refreshed weekly and the Gemini 4 Hydrogen model. More quota and stronger models come with Google AI Pro/Ultra.

### Is there an Antigravity app for Android?

The official site lists downloads for macOS, Windows, Linux and Googlebook, not Android. Work on a computer.

### Did Antigravity replace Gemini CLI?

According to Google, free users and Google AI Pro/Ultra subscribers were moved from Gemini CLI to Antigravity CLI. Gemini CLI remains mainly for enterprise customers.

### Can I use it without coding skills?

For a prototype yes, but to verify the result and judge security you will need a developer. Even if the agent says "done", test the form yourself.

## Conclusion

Antigravity is powerful but needs care: on the free tier you can try a prototype and a small script, while serious work should be done under a developer's supervision. The best start is one clear task, a test folder and a written result. To check that leads from your ads and site are counted correctly, ask Level Marketing for a free audit.

## More on this topic

- [Gemini CLI: what it is, install steps and the Antigravity switch](/en/blog/gemini-cli-for-business/)
- [Google Stitch: AI design tool, Figma export and 3 business uses](/en/blog/google-stitch-for-business/)
- [AI agents for business: what they are and how they work](/en/blog/ai-agent-for-business/)
