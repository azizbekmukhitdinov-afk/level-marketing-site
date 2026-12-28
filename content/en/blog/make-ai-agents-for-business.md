---
title: Make AI agents explained: credits, lead routing and n8n
description: What Make AI agents are, December 2026 pricing, how credits are spent, which tools an agent can use, a lead-routing example and how it compares with n8n.
date: 2026-12-10
slug: make-ai-agents-for-business
type: article
tags: make, ai agents, automation, leads, n8n
key: make-ai-agents-biznes-uchun
rubric: biznes
---

Make AI agents are AI agents inside the Make automation platform (formerly Integromat): within a scenario, an agent gets instructions and tools and chooses the next step itself. They work best for routing leads, sending different enquiries to different people by meaning. Prices below are as of December 2026.

## What Make AI agents are

In Make, an automation is called a scenario: a chain of modules, for example "new lead → write to a sheet → message". In a plain scenario the path is fixed. An AI agent is placed inside the chain: you give it a task description (instructions), knowledge files and tools, and it picks what to use depending on the situation.

Make's official help (help.make.com) names modules, other scenarios and MCP tools as agent tools. Agent settings are instructions, knowledge and tools.

An important clarification: search shows two versions. Older "Make AI Agents" pages say functionality and pricing may change during the beta; the newer documentation covers the "Make AI Agent (New)" app. The pricing page marks AI agents "Beta" and lists them on all plans, including the free one. So features change: reread the documentation before you launch.

What we could not confirm: whether Make works from Uzbekistan, which payment methods apply, and how the agent handles Uzbek. We found no official information; test on the free plan.

## Make AI agents pricing: credits and plans (December 2026)

Figures come from make.com/en/pricing and change over time.

| Plan | Price | Credit price | Main difference |
|---|---|---|---|
| Free | $0 a month | — | 1,000 credits a month, 2 active scenarios, 15-minute minimum interval |
| Core | $9 a month | $0.90 per 1,000 credits | unlimited active scenarios, 1-minute scheduling |
| Pro | $16 a month | $1.60 per 1,000 credits | priority execution, custom variables, log search |
| Teams | $29 a month | $2.90 per 1,000 credits | teams and roles |
| Enterprise | custom | custom | via sales |

Core, Pro and Teams show a 15% saving label for annual billing.

**How credits are spent.** Each module action in a scenario is one credit, for example adding a row to Google Sheets. Router and error-handler modules use no credits. Credits expire at the end of the term; extra credits on a monthly plan expire a month after purchase. When credits run out, scenarios stop: you can upgrade, buy a 1,000 or 10,000 bundle, or turn on auto-purchase of 10,000 credits (Core, Pro, Teams).

**What an agent costs.** According to the help pages, with Make's AI provider an agent run is one credit per operation plus a charge for AI tokens. If you connect your own provider (OpenAI or Anthropic Claude), an agent call costs one credit per operation and you pay the provider separately for tokens. Connecting your own provider is available on paid plans. Knowledge files are charged once, when uploaded. See help.make.com for the exact table: it is updated.

## Are Make AI agents free

Partly. Free gives 1,000 credits and 2 active scenarios: enough to test an agent and run a small flow. But the minimum interval is 15 minutes, so a scenario does not start right after a lead arrives, it can lag by up to 15 minutes. If a lead needs a fast reply that matters; on paid plans the interval drops to 1 minute.

## Make AI agents tutorial: a lead-routing example

Task: the agent reads a lead from a Meta lead form and sends it down one of three paths: hot (immediate Telegram message to the manager), warm (a row in the sheet and a call tomorrow), cold (the reminder list). The structure is illustrative.

| Step | Module | Credits (illustrative) |
|---|---|---|
| 1 | new lead (trigger) | 1 |
| 2 | AI agent: score the lead | 1 + tokens (with Make's provider) |
| 3 | router: hot / warm / cold | 0 |
| 4 | write to Google Sheets or send a Telegram message | 1 |
| 5 | record in the CRM | 1 |

Example agent instructions:

> You are a sales manager's assistant. Read the lead data and return one word: HOT, WARM or COLD. HOT: said they will buy within 7 days and gave a budget. COLD: only asked the price or left an empty answer. When in doubt choose WARM. Never write to the customer.

The maths (illustrative example): about 4 credits per lead (trigger, agent, action, CRM; the router is free). 300 leads a month × 4 = 1,200 credits. That exceeds Free's 1,000, so you need Core ($9 a month). With Make's provider, token charges are added, so test on 10 leads and read the real usage in your account.

Rule: give the agent classification, not decisions. "Write the customer a reply" is risky; "HOT/WARM/COLD" lets a person spot a mistake instantly. On lead quality: [What is a lead?](/en/blog/what-is-a-lead/)

## Make AI agents vs n8n

Both build visual scenarios, but they count and are hosted differently. In Make, billing is in credits and it runs in the cloud. More on n8n: [n8n explained: business automation, pricing and lead → CRM flow](/en/blog/n8n-for-business/).

In Make the billing unit is a credit (a module action) and the agent runs in a beta app in the cloud. Read our n8n article for its pricing and hosting terms: it holds the facts we verified.

Choosing rule: want a simple chain and a quick start, try Make; want to compare the second approach, read the [n8n](/en/blog/n8n-for-business/) article. For the price difference with Zapier see [Zapier AI](/en/blog/zapier-ai-for-business/).

## From Level Marketing's experience: lead routing and what a lead costs

Level Marketing is an agency in Tashkent, three years in business: 25+ specialists, 30+ brands, more than 200 projects. We look at lead routing from the ad-numbers side: how much routing matters depends on what each lead costs.

Average cost per lead across our ad accounts (Meta lead-form ads, up to November 2026):

| Niche | Average CPL |
|---|---|
| Real estate and construction | $2.02 |
| Furniture and interior | $4.39 |
| Education | $1.59 |

These are ad numbers, not sales. In real estate a lead costs $1.29 country-wide and $2.75 in the regions; in furniture, a message to DM costs about $1.2. The conclusion: expensive leads should be separated by intent, or the manager spends time on cold ones. An agent helps, but first you must add a form question that tells a hot lead from a cold one.

Our second rule: after automatic routing the reply must still arrive within 30 minutes. The AI assistant in our CRM checks call quality and reminds the team about leads with no call: the agent answers "who", while "when" stays a matter of team discipline. For real estate, see the [Global Avenue case: 100 apartments sold in 6 months](/en/blog/case-global-avenue/). To go through your lead flow together, request a [free audit](/en/request/).

## Limits and data privacy

- **Confidential data.** The agent passes lead data to an AI provider. With Make's provider the text goes through Make; with your own key, the provider's terms apply too. What not to send: [AI and data privacy: what never to paste and which plan to use](/en/blog/ai-data-privacy/).
- **Beta.** Agent features and pricing may change.
- **Cost control.** The router is free but every module takes a credit: a long chain burns credits fast. Check usage daily in the first week.
- **Mistakes.** An agent can misclassify; check 20 real leads by hand.

## Who needs Make AI agents

It suits small teams that must route leads or enquiries by meaning and have outgrown simple if-then rules. It does not suit you when the rules are clear: then a plain router without an agent is cheaper and steadier. More on agents: [AI agents for business: what they are and how they work](/en/blog/ai-agent-for-business/).

## Questions and answers

### Are Make AI agents free?

Per the pricing page, AI agents are on all plans including Free (1,000 credits, 2 active scenarios), marked "Beta". Some features using Make's AI provider may use more credits.

### Where is the Make AI agents documentation?

help.make.com has an AI agents section: introduction, tools, configuration and credit usage in separate articles.

### How are Make AI agents different from n8n?

Make is a cloud service billed in credits, with the agent in beta. Our n8n article explains the other approach.

### Does Make work in Uzbekistan?

We found no official information. Check sign-up and payment in advance.

## Conclusion

Make AI agents make routing leads by meaning easier, but mind credit use and the beta status. Test on 10–20 leads first, then scale. If you want to check how your leads are handled, ask Level Marketing for a free audit.

## More on this topic

- [Zapier AI explained: pricing, agents and lead automation](/en/blog/zapier-ai-for-business/)
- [How to build an AI agent: a first no-code agent for your business](/en/blog/build-an-ai-agent/)
- [Marketing automation: what to hand to software and what not](/en/blog/marketing-automation/)
