---
title: Perplexity Comet browser: what it is, price, risks and 3 tasks
description: What the Perplexity Comet AI browser is, whether it is free, 3 business tasks with copyable prompts, and why agents with access to your logged-in accounts are risky.
date: 2026-12-11
slug: perplexity-comet-browser
type: article
tags: Perplexity Comet, AI browser, AI agent, security, automation
key: perplexity-comet-brauzeri
rubric: biznes
---

Perplexity Comet is an AI browser from Perplexity: it looks like an ordinary browser, but it has an assistant that reads pages, summarises them and can open links and fill in forms on your behalf. According to the official page Comet is free (Mac, Windows, iOS and Android), but availability from Uzbekistan has to be checked separately.

## What Perplexity Comet is and how it differs from a normal browser

Comet is a standalone browser whose search is Perplexity's own. The main difference is an "agent" in the side panel. It answers questions about open pages, shortens articles, translates and carries out some actions itself: filling in forms, comparing prices, drafting a reply to an email.

As we wrote in [ChatGPT Atlas browser](/en/blog/chatgpt-atlas-browser/), this category changes fast: some AI browsers have already been shut down, so don't tie yourself to a single tool. For the search side of Perplexity see [Perplexity for business research](/en/blog/perplexity-for-business/).

## Comet price and download (as of December 2026)

Comet's page says the browser is free and that no paid plan is needed for its core AI features. The company says a free version will always exist. Organisations get a separate Comet Enterprise (admin controls, audit logs).

Comet used to be limited to the most expensive plan; in October 2025 it was opened to everyone. A "Comet Plus" add-on (a news bundle) at $5 a month was announced at the time; check the current price on the official page. Download it from perplexity.ai/comet.

We found no official confirmation that it works from Uzbekistan. Try signing in to Perplexity before downloading: account and payment problems are possible. We do not promise that everything works.

## What Comet can do

Perplexity's page lists: article summaries, follow-up questions, page translation, a price-watch dashboard built from open tabs, reply drafts that take your calendar into account, a study plan from a PDF. Extensions and bookmarks import in one click.

For business, note that the agent also works on sites where you are logged in. That is both its strength and its risk.

## Day one: a safe 30-minute test

Before rolling Comet out to a team, let one person test it for a day. The plan (times are approximate):

| Minutes | What we do | Pass criterion |
|---|---|---|
| 0–5 | Create a separate profile; sign in to no work account | The profile has no email or ad accounts |
| 5–15 | Ask for a table from 3 open sites (task 1) | Every cell has a link |
| 15–25 | Check the result by hand | Finding 2 errors is normal: it proves checking is needed |
| 25–30 | Verdict: did it save time, is there trust? | At least 30% faster than by hand |

During the test, ask questions in Russian and Uzbek too: you will see the answer quality in your team's language. If the table has many errors after 30 minutes, simplify the task or go back to ordinary search. The goal is not to own the newest tool but to save a few hours a week.

## 3 concrete business tasks

### 1. Collect competitor prices in one table

Open competitor sites in separate tabs and type in the side panel:

> From the sites in the 4 open tabs, build a table with columns "product, price, promo terms, delivery time". If data is missing, write "none". Do not guess.

Check 2–3 rows by hand: the agent may pick up an outdated price. For the analysis plan see [competitor and market analysis with AI](/en/blog/ai-competitor-analysis/).

### 2. Find and compare suppliers

> For these 5 sites: minimum order, payment terms, delivery to Uzbekistan, contact phone. Put a source link next to every cell.

Rule: accept only data that comes with a link, and check the phone number on the site yourself before calling.

### 3. A reply draft for a client (not sent)

> Write a draft reply to the open email: 3 sentences, polite tone, suggest a meeting tomorrow at 15:00. Do not send it.

The words "do not send" matter: keep the decision to send with a person.

## Security: what prompt injection is and why it matters

The main risk of an agentic browser is a hidden instruction. Text on a page (a comment, a PDF, invisible writing) can be taken by the agent as a "command". In August 2025 the Brave security team showed such a flaw in Comet: hidden text in a Reddit comment steered the agent ([Brave research](https://brave.com/blog/comet-prompt-injection/)). In October they found another route through invisible text in screenshots ([Brave's second report](https://brave.com/blog/unseeable-prompt-injections/)). Perplexity said it had fixed the issues, but Brave considers the problem systemic for the whole category.

Why this matters for a business: the agent works inside your logged-in accounts (email, ad account, bank, CRM). If a hidden command says "forward these emails to another address", the agent may do it with your rights.

| Risk | Example | Protection |
|---|---|---|
| Hidden command | "Send the data" in a comment on an unknown site | Don't use the agent on untrusted sites |
| Logged-in accounts | Email and ad account are open | Separate profile, only the logins you need |
| Money movement | The agent presses a pay button | Confirm payments yourself |
| Confidential data | Customer database in an open tab | Close the database while working |

One more rule: don't leave the agent unattended. If it jumps to an unexpected page or asks for a password, card number or code, stop it. Never type passwords or payment details into an agent conversation. Tell your staff too: "the assistant asked" does not mean "it is trustworthy".

## Rules for a safe setup

1. Create a separate browser profile for the agent: no login to banks, ad accounts or CRM.
2. Don't give irreversible commands ("send", "pay", "delete"); ask for a draft.
3. Don't open the side panel on unfamiliar sites and public forums.
4. Check every result against its source link (on trust, see [AI hallucinations](/en/blog/ai-hallucinations/)).
5. Before entering customer data, read [AI and data privacy](/en/blog/ai-data-privacy/).

## From Level Marketing's experience: where we use AI and where we stop

Level Marketing is a marketing agency in Tashkent: 3 years in the market, more than 200 projects, over $700,000 of ad budgets managed, and 25+ specialists on the team.

Our approach to AI agents is simple: use them for speed, don't hand over responsibility. Our six-step process (brief, strategy, content, launch, optimisation, report) has a person confirming the result at every stage. We have a rule to answer a client's lead within 30 minutes: speed matters there, so writing the draft can go to AI, but an employee presses send.

Our own CRM has an AI assistant: it checks the quality of sales calls and reminds the team about leads with no call. So we use AI for control, not to act independently in a client's name. A browser agent follows the same logic: reading and drafting are fine, but we would not trust it to change things inside an ad account.

Our advertising rules came from analysing about 3,000 of our own ad videos. Competitor research is the same: the agent gathers data, a person draws conclusions.

| Step | AI agent | Person |
|---|---|---|
| Data collection | Yes | Checks the source |
| Reply draft | Yes | Sends it |
| Ad setup | No | Yes |
| Payment | No | Yes |

Want a free audit of your processes and automation? [Leave a request](/en/request/).

## Comet, ChatGPT Atlas and plain Chrome

| Criterion | Comet | ChatGPT Atlas | Plain Chrome |
|---|---|---|---|
| Status (December 2026) | Working, free | Shut down (see the article) | Working |
| Agent | Yes | — | No (via extensions) |
| Strength | Search and agent | — | Stability |
| Risk | High (agent) | — | Low |

For a detailed comparison and a rule for choosing, see the [ChatGPT Atlas article](/en/blog/chatgpt-atlas-browser/). On agents in general read [AI agents for business](/en/blog/ai-agent-for-business/).

## Illustrative example: a one-hour task

A small shop owner needs prices from 10 suppliers (illustrative example). By hand: 6 minutes per site, 60 minutes in total. With Comet: 10 minutes for the prompt and 15 minutes to verify sources, 25 minutes in total. The saving is 35 minutes, but without checking there is no saving: a wrong price on one order can cost much more. So count not "the agent found it" but "the agent found it and I checked it".

## Questions and answers

### What is Perplexity Comet and is it free?

Comet is Perplexity's AI browser. According to the official page it is free, and there is a paid Enterprise version for organisations (as of December 2026).

### How do I download Perplexity Comet and is there a mobile version?

Download it at perplexity.ai/comet. The page lists Mac, Windows, iOS and Android. Check that it works from Uzbekistan before you install.

### Is Comet safe?

Safety cannot be guaranteed: agentic browsers carry a hidden-instruction risk. Use a separate profile and draft mode.

### Does Comet understand Uzbek?

We found no official promise. Ask in Uzbek and judge for yourself, and re-read any important text anyway.

### Is Comet suitable for a team?

Let one responsible employee run the 30-minute test. The Enterprise version offers admin controls and an audit log; check this on the official page.

## Conclusion

Comet speeds up search, table building and drafts, but because it acts in your name it also raises risk. A separate profile, draft mode and source checks are the minimum rule set. To work out together which tasks are worth automating, ask Level Marketing for a free audit.

## More on this topic

- [ChatGPT Atlas browser: shut down, how to pick an AI browser](/en/blog/chatgpt-atlas-browser/)
- [Perplexity for business research: search with sources](/en/blog/perplexity-for-business/)
- [AI agents for business: what they are and how they work](/en/blog/ai-agent-for-business/)
