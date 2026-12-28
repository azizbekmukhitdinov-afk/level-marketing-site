---
title: n8n explained: business automation, pricing and lead → CRM flow
description: What n8n is, what it costs as of December 2026, how to run it free on your own server, and a ready lead → CRM → Telegram workflow with an execution count.
date: 2026-12-10
slug: n8n-for-business
type: article
tags: n8n, automation, leads, CRM, AI agent
key: n8n-biznes-uchun
rubric: biznes
---

n8n is a no-code automation platform: you draw blocks and build a "workflow", a chain that passes data from one app to another. For example, a lead from an ad lands in your CRM by itself and the manager gets a Telegram message. You can install n8n free on your own server; the cloud version is paid.

## What n8n is and what it automates

Every workflow starts with a trigger (an event): a form was filled in, a message arrived, it is 9:00. Then a chain of nodes runs: fetch data, check a condition, write to another app. Typical business examples:

- ad lead form → CRM → Telegram message to the manager;
- new client → Google Sheets row → task in a work list;
- daily report: ad spend and lead count sent to a Telegram group;
- a reminder message 3 days after a sale.

n8n also offers AI blocks: agents, MCP and AI nodes. So you can add a step such as "classify this lead" or "draft a reply" inside a workflow. Steps are in [how to build an AI agent](/en/blog/build-an-ai-agent/).

## n8n pricing as of December 2026

Price depends on the plan and on the number of executions (one run of a workflow). From the official page ([n8n.io/pricing](https://n8n.io/pricing/)), per month when billed annually:

| Plan | Price | Executions / month | Where it runs |
|---|---|---|---|
| Starter | €20 | 2,500 | n8n Cloud |
| Pro | €50 | 10,000 | n8n Cloud |
| Business | €667 | 40,000 | self-hosted only |
| Enterprise | custom | agreed | cloud or self-hosted |

Every plan has unlimited workflows: you pay for runs, not for the number of workflows. The page shows annual prices only, no monthly ones; companies under 20 employees may get 50% off Business. Starter includes 1,600 AI assistant credits a month and Pro up to 9,600. Terms change, so check the page before paying.

### Is n8n free

Yes, on your own server: the Community edition from GitHub, installed without a licence key, runs as the free edition ([docs.n8n.io/hosting](https://docs.n8n.io/hosting/)). But only the software is free: you are responsible for the server, backups and security. Read the licence terms (commercial use) in the official documentation before installing.

### Cloud or your own server: a decision table

| Question | Cloud | Own server |
|---|---|---|
| Need a technical person | no | yes (Docker) |
| Where data lives | n8n cloud | your server |
| Cost | monthly plan | server + your time |
| Backups and updates | n8n does it | you do it |

For your own server the docs list a one-line install script, Docker Compose, and providers such as AWS, Azure, Google Cloud, DigitalOcean and Hetzner. The npm install is for testing only and marked deprecated from n8n 3.0.

## n8n workflows: lead → CRM → Telegram (ready scheme)

This is the most useful scenario. When a [lead](/en/blog/what-is-a-lead/) arrives from an ad, the manager should know within minutes: a late reply can lose the customer.

The scheme:

1. **Trigger:** a webhook or form — new lead (name, phone, service).
2. **Check:** if the phone is in a valid format, continue; if not, write it to an error list.
3. **Duplicate check:** is this phone already in the CRM? If yes, do not open a new card, add a comment ([duplicate leads in CRM](/en/blog/duplicate-leads-in-crm/)).
4. **Write to CRM:** new deal, source "Meta lead form".
5. **Telegram:** message to the responsible manager: "New lead: Ali, +998…, service: …, call within 5 minutes".
6. **Reminder:** if after 15 minutes the CRM has no "call made" mark, message the head.

Other ways to connect a form and a checklist are in [connect a Meta lead form to your CRM](/en/blog/connect-meta-lead-form-to-crm/); for the Telegram side see [Telegram CRM integration](/en/blog/telegram-crm-integration/).

### Count: will the executions be enough (illustrative example)

600 leads a month, each with 1 main run plus 1 reminder check = 1,200 runs. Starter (2,500) is enough. Add a daily report (30) and 2 checks per lead (1,200), and the total is about 2,430, close to the Starter limit. Rule: count executions as "leads × separate runs in the workflow" and keep a 30% reserve. The numbers are illustrative; count your own flow.

## From Level Marketing's experience: fast lead handling and AI

Level Marketing is a marketing agency in Tashkent: 3 years, 25+ specialists, more than 200 projects, more than $700,000 of ad budgets in Meta accounts. Our practical rules on automation.

First: an ad number is not a sale. Across our ad accounts the average lead cost depends heavily on the niche: about $1.59 in education, about $0.49 in medicine, about $4.39 in furniture and interior (Meta lead-form ads, period to November 2026). The pricier the lead, the pricier each lost one, so a request must never just "fall into a spreadsheet": an automatic message and a reminder exist for exactly that.

Second: our rule is to reply to a lead within 30 minutes, and the AI assistant in our CRM checks the quality of sales calls and reminds the team about leads with no call. Automation does not replace the manager; it shows the delay.

Third: our process has 6 steps (brief, strategy, content, launch, optimisation, report). We put automation on the optimisation and report steps and keep strategy and the client conversation with people.

| Niche | Average lead cost (our accounts) |
|---|---|
| Education | ≈ $1.59 |
| Clinics and medicine | ≈ $0.49 |
| Furniture and interior | ≈ $4.39 |

These are ad numbers, not sales. Want us to check your lead path to the CRM with you? [Leave a request for a free audit](/en/request/).

## Does n8n work from Uzbekistan

We found no official confirmation on payment and access from Uzbekistan. The cloud plan may need an international card. The own-server option does not depend on payment, but you control licence and security yourself. There is no information on an Uzbek interface, so you work in English; the AI assistant may answer Uzbek requests, but test the quality.

## n8n AI agent and data privacy

If you add an AI step, a customer's name and phone go to an external model. Rule: avoid sending personal data to AI where you can, for example classify only the message text. Running your own model on your own server is covered in [local AI models](/en/blog/local-ai-models/). And if no person checks automatic text, an [AI error](/en/blog/ai-hallucinations/) reaches the customer.

Common mistakes: (1) no error handling, so a workflow stops silently; (2) one phone written twice; (3) keys and passwords stored in plain text inside a workflow; (4) no backup.

## What to do in the first week

Day 1: draw the lead path on paper: where it comes from, who looks at it, where it is stored. Day 2: in a cloud trial or on your own server, build one trigger and one Telegram message. Day 3: test with a real lead and check the message reaches the manager. Day 4: add the duplicate check and an error branch. Day 5: count the week's executions, multiply to a month and choose a plan. That way you pay for a number, not a guess.

## Who needs it

Needed: a business with 100+ leads a month that links 3 or more apps (ads, CRM, Telegram) and has a technical person or helper. Not needed: a business with 2–3 requests a day in one app; the CRM's own automatic rules are enough ([marketing automation](/en/blog/marketing-automation/)).

## Conclusion

n8n needs no code, but a poorly thought-out workflow makes mistakes. Draw the lead path on paper first, build one workflow and count executions. If you need your ad and lead path checked, use Level Marketing's free audit.

## Questions and answers

### What is n8n used for?

Connecting apps and automating repeated work: writing leads to a CRM, Telegram messages, reports.

### Is n8n free?

On your own server the Community edition is free; the cloud is paid: Starter €20 a month billed annually, 2,500 executions (as of December 2026).

### What is an n8n AI agent?

Agents and AI nodes inside a workflow: they classify text, draft a reply or call tools. The official pricing page lists them from Starter.

### Is n8n hard to install?

In the cloud, signing up is enough. For your own server you need Docker; the docs offer a one-line script and Docker Compose.

## More on this topic

- [How to build an AI agent: a first no-code agent for your business](/en/blog/build-an-ai-agent/)
- [Connect a Meta lead form to your CRM: 4 ways and a checklist](/en/blog/connect-meta-lead-form-to-crm/)
- [Marketing automation: what to hand to software and what not](/en/blog/marketing-automation/)
