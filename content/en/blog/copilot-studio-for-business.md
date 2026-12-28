---
title: Copilot Studio: what it is, pricing, licence and 3 AI agents
description: Copilot Studio is Microsoft's builder for AI agents: how to log in, pricing in Copilot Credits as of December 2026, how it differs from Copilot, and 3 business agents.
date: 2026-12-11
slug: copilot-studio-for-business
type: article
tags: copilot studio, ai agent, microsoft, chatbot, copilot credits
key: copilot-studio-biznes-uchun
rubric: biznes
---

Copilot Studio is Microsoft's no-code builder for your own AI agents and bots: an agent answers from your company's documents and data. Usage is counted in Copilot Credits: a pack costs $200 a month and holds 25,000 credits, and without a pack each credit costs $0.01 (as of December 2026).

## What Copilot Studio is and how it differs from regular Copilot

Copilot Studio is a platform for building agents. Regular Microsoft Copilot (the assistant in Word, Excel and Teams) arrives ready-made. In Copilot Studio you build your own agent: you give it instructions, knowledge sources (files, SharePoint, a website) and actions (send an email, look up an order status).

| | Microsoft Copilot | Copilot Studio |
|---|---|---|
| Purpose | daily work: emails, tables, summaries | building your own agent or bot |
| Who uses it | the employee themselves | you build it, staff or customers use it |
| Data | your Microsoft 365 data | sources and systems you choose |
| Where it runs | Word, Excel, Teams | Teams, a website and other channels |

On Excel: [Copilot in Excel: which plan, languages and 3 business tasks](/en/blog/copilot-in-excel-for-business/); overview: [Microsoft Copilot for business: Word, Excel, Outlook and Teams](/en/blog/microsoft-copilot-for-business/).

## Copilot Studio login: how to sign in and try it

The sign-in address is copilotstudio.microsoft.com. According to Microsoft's official guide ([Microsoft Learn](https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-licensing-subscriptions)):

- You can sign up for a trial as an individual; when it ends, it can be extended by 30 days.
- A personal email (for example gmail) may be rejected: you need a work or school Microsoft 365 account.
- On the trial licence you can build and test an agent but **cannot publish it**.
- If you get "your sign-up couldn't be completed", an IT administrator has usually disabled self-service sign-up.

Check in advance with a Microsoft partner or official support whether a Microsoft account and payment work from Uzbekistan: we do not promise that they do.

## Copilot Studio pricing and licence: Copilot Credits

Since 1 September 2025 the unit of usage is the **Copilot Credit** instead of "messages" ([Microsoft Learn](https://learn.microsoft.com/en-us/microsoft-copilot-studio/billing-licensing)). Three ways to pay:

| Method | How it works |
|---|---|
| Prepaid pack | $200 a month for 25,000 credits (Microsoft licensing guide, November 2025) |
| Pay-as-you-go | through an Azure subscription, $0.01 per credit billed at month end |
| Microsoft 365 Copilot licence | staff use of agents (classic and generative answers) at no extra charge when the agent runs as the employee |

Check prices against Microsoft's [licensing guide](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/bade/documents/products-and-services/en-us/microsoft-365/Microsoft-Copilot-Studio-Licensing-Guide-November-2025-PUB.pdf) and [pricing page](https://www.microsoft.com/en-us/copilot/pricing/copilot-studio): Microsoft changes terms.

Every agent action consumes credits ([billing rates](https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management)):

| Action | Credits |
|---|---|
| Classic answer (written in advance) | 1 |
| Generative answer (AI writes it) | 2 |
| Agent action (for example a call to a system) | 5 |
| Tenant graph grounding (search across all Microsoft 365 data) | 10 |

The key limit: without a licence the agent cannot run, and if you exceed your pack the agent may stop (at 125% of capacity). With pay-as-you-go linked, the agent does not stop and the overage goes to your Azure bill.

## Illustrative example: what one FAQ agent costs per month

Take a website agent: 100 conversations a day, each with 4 classic and 2 generative answers.

- One conversation: 4 × 1 + 2 × 2 = 8 credits.
- Per day: 100 × 8 = 800 credits.
- Per month (30 days): 24,000 credits.

That fits almost exactly one pack (25,000 credits, $200). On pay-as-you-go the same 24,000 × $0.01 = $240. This is an illustrative calculation: real usage depends on agent settings and conversation length. Microsoft offers an official [usage estimator](https://microsoft.github.io/copilot-studio-estimator/).

Watch out: if the agent runs on a "reasoning" model, 10 credits per 1,000 tokens are added, and a single message can burn hundreds of credits. Do not enable it for a simple FAQ.

## 3 practical agents

### 1. Internal FAQ bot for staff

Task: staff ask "how do I request leave", "how do I process an order". You attach the regulation files as a knowledge source and give this instruction:

> You are an agent helping company employees. Answer only from the attached documents. Say which document the answer comes from. If there is no answer, say "No such information, contact HR". Do not guess about salaries or prices.

If staff have a Microsoft 365 Copilot licence, this kind of internal use is at no extra charge.

### 2. Order status agent

A customer asks "where is my order?". The agent takes the order number, queries a system (CRM, spreadsheet) and reports the status. This is an "agent action" (5 credits), so it costs more than an FAQ. Premium connectors may be needed, which means a standalone subscription. The Copilot Studio for Teams plan included in some Microsoft 365 subscriptions does not have such connectors ([Microsoft Learn](https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-licensing-subscriptions)).

### 3. HR agent

For candidates: working hours, conditions, answers to questions, collecting an application form. Before entering anything confidential (passport, salary) into an agent, find out who will see it. See [AI and confidential data: what not to enter and which plan](/en/blog/ai-data-privacy/).

## From Level Marketing's experience: a bot is good, but speed on a lead matters more

Level Marketing is a marketing agency in Tashkent, 3 years old: 25+ specialists, 30+ brands, 200+ projects and over $700,000 of Meta ad budgets. When we advise clients on an agent or a bot, we ask about the process first and the tool second.

Our practical rules:

- **Reply to a lead within 30 minutes.** Connect the agent as a helper: it gives the first answer, while the sales call is made by a person.
- **Control.** In our own CRM an AI assistant checks the quality of sales calls and reminds the team about leads with no call. An agent needs the same control: read its answers once a week.
- **Channel choice.** In B2B a call button often works better than a form.

Average cost per lead across our ad accounts (lead-form ads):

| Niche | Average cost per lead |
|---|---|
| B2B and production | $1.89 |
| Education | $1.59 |
| Clinics | $0.49 |

These are ad numbers, not sales. Takeaway: a lead costs money, and "hand it to a bot and forget it" is expensive. Our B2B wholesale case: [TEH case: a power tools wholesaler goes online — 18,661 enquiries at $0.51 each](/en/blog/case-teh-power-tools/).

To review together how your customer replies are organised, [leave a request for a free audit](/en/request/).

## Limits

- **A Microsoft environment is required.** A work account, an administrator, most often Microsoft 365 and Azure. For a Telegram shop this is overkill.
- **Cost is hard to predict.** It depends on conversation length; set a limit (the admin centre has a monthly limit per agent).
- **Language.** Test Uzbek quality yourself; we found no official confirmation.
- **Responsibility.** A generative agent can be wrong; do not trust it with prices, contracts or medical questions.
- **Channels.** Telegram or Instagram may need extra tools; check.

## Copilot Studio or a simple bot: decision table

| Situation | Recommendation |
|---|---|
| Company works in Microsoft 365 and Teams, needs an internal FAQ | Copilot Studio |
| Just a Q&A bot in Telegram | a simple Telegram bot or [Botpress for business: pricing, channels and an FAQ bot](/en/blog/botpress-for-business/) |
| First agent without code | [How to build an AI agent: a first no-code agent for your business](/en/blog/build-an-ai-agent/) |
| Understand what an agent is | [AI agents for business: what they are and how they work](/en/blog/ai-agent-for-business/) |

## Questions and answers

### Is Copilot Studio free?

There is a trial: you can build and test an agent, but you cannot publish it. Publishing needs a pack or pay-as-you-go (as of December 2026).

### How much does a Copilot Studio licence cost?

Per the official guide, $200 a month for 25,000 credits, or $0.01 per credit on pay-as-you-go. Check the price on Microsoft's page.

### How do I log in to Copilot Studio?

At copilotstudio.microsoft.com with a work or school account. A personal email may be rejected.

### Are Copilot Studio and Microsoft Copilot the same thing?

No. Copilot is a ready-made assistant; Copilot Studio is a builder where you create your own agent.

## Conclusion

Copilot Studio suits a company that works in the Microsoft environment and has a concrete task: an internal FAQ, order status. Start with one small agent, watch usage for two weeks and only then expand. You can review your customer reply process together with Level Marketing in a free audit.

## More on this topic

- [Copilot in Excel: which plan, languages and 3 business tasks](/en/blog/copilot-in-excel-for-business/)
- [Botpress for business: pricing, channels and an FAQ bot](/en/blog/botpress-for-business/)
- [How to build an AI agent: a first no-code agent for your business](/en/blog/build-an-ai-agent/)
