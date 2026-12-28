---
title: Chatwoot: one shared inbox, pricing and the cost of self-hosting
description: What Chatwoot is, Cloud vs self-hosted, pricing as of December 2026, Captain AI and channels. A 12-month cost comparison of Cloud and your own server.
date: 2026-12-12
slug: chatwoot-for-business
type: article
tags: chatwoot, shared inbox, open source, customer messaging, self-hosted
key: chatwoot-biznes-uchun
rubric: sotuv
---

Chatwoot is an open-source platform that gathers customer conversations in one window: website chat, Facebook, Instagram, WhatsApp, Telegram, email, SMS and other channels land in a shared inbox and are split between your team. You can install it on your own server or use the hosted Cloud. Pricing below is as of December 2026.

## What Chatwoot is, and what it is not

Chatwoot is an inbox for support and sales conversations. Each customer thread becomes a "conversation" that you can assign to a manager, tag with a label and answer with a canned response. It is not a CRM: deals, funnels and payments are not tracked here. But collecting messages in one place fixes exactly the pain of leads scattering across three messengers while nobody can see who answered.

The project is public on GitHub: [github.com/chatwoot/chatwoot](https://github.com/chatwoot/chatwoot). The licence text begins "portions of this software are licensed as follows", meaning part of the code is under separate terms; read the LICENSE file before commercial use.

## Which channels Chatwoot supports

According to the official docs: a website live-chat widget, email, Facebook Messenger, Instagram Direct, WhatsApp, Telegram, LINE and SMS, each with its own setup guide ([developers.chatwoot.com](https://developers.chatwoot.com/self-hosted/supported-features)).

A note for Uzbekistan: Instagram and WhatsApp connect through Meta's official interfaces, so Meta sets the rules and limits. The official pages do not explicitly confirm an Uzbek or Russian interface; test it in a trial account.

## Chatwoot pricing as of December 2026

Cloud prices come from [chatwoot.com/pricing](https://www.chatwoot.com/pricing) and are per agent per month. The page shows no annual discount.

| Plan | Price | Conversations | Captain AI credits / month | History kept |
|---|---|---|---|---|
| Hacker | $0 (up to 2 agents) | 500 / month | none | 30 days, live chat only |
| Startups | $19 | unlimited* | 300 | 1 year, all channels |
| Business | $39 | unlimited* | 500 | 2 years, automation rules, teams |
| Enterprise | $99 | unlimited* | 800 | 3 years, SSO, audit logs |

*subject to a fair-use policy. Self-hosted plans have a separate page; check prices there.

## What Captain AI is

Captain is Chatwoot's AI layer. The page lists an assistant, an agent Copilot, memories, reply suggestions, summaries, content-gap detection, monitors and triage. Paid plans include monthly credits; extra credits cost $20 per 1,000. Credits are usage-based and non-refundable.

Rule: do not switch AI on in month one. Work 2–3 weeks with a plain inbox and canned replies, collect the list of the most repeated questions and connect AI only to those. General logic: [AI chatbot for a website: when it pays off and how to set it up](/en/blog/ai-chatbot-for-website/).

## What your own server costs (self-hosted)

The official docs give minimum requirements of 2 CPU cores, 4 GB RAM, 20 GB SSD and Ubuntu 20.04+; for production they recommend 4+ cores, 8+ GB RAM, 50+ GB SSD, PostgreSQL 12+, Redis 6+ and a reverse proxy such as Nginx ([docs](https://developers.chatwoot.com/self-hosted)). Install options: a script for a Linux server, Docker, Kubernetes, one-click options at cloud providers.

You may pay nothing for the software itself, but the real cost sits elsewhere. Illustrative example (rough prices, use your own):

| Item | Cloud (Startups, 3 agents) | Own server |
|---|---|---|
| Software | $19 × 3 × 12 = $684 | $0 |
| Server | included | $24 / month × 12 = $288 (illustrative) |
| Administrator | included | 4 h / month × $15 × 12 = $720 (illustrative) |
| Updates, backups, outages | included | extra hours at the first incident |
| 12-month total | $684 | $1 008 and more |

Takeaway: for a small team of 3–5 agents Cloud is often cheaper and safer; your own server makes sense when data must stay with you or you already have an administrator. This is an illustrative calculation.

## From Level Marketing's experience: three managers must not write to the same customer

When three managers answer the same customer twice, or nobody does, ad money burns. Level Marketing is a three-year-old Tashkent agency; we have worked with 30+ brands on 200+ projects and managed more than $700 000 of ad budgets. A few practical rules came out of it.

Average cost per lead-form lead across our ad accounts (ad numbers, not sales): electronics and tools stores $0.39, education $1.59, B2B $1.89, furniture and interior $4.39. A message into Direct in furniture costs about $1.2. Two conclusions follow:

- The cheaper the lead, the bigger the stream. When instalments push lead cost in electronics and tools to the $0.16–0.47 range, the stream grows further and the inbox queue gets longer. One WhatsApp on one phone cannot hold that: you need a shared inbox, assignment and canned replies.
- The more expensive the lead (furniture, interior), the more a lost conversation hurts. Here the key metric is first-reply time. In B2B a call button often beats a form, so you must control calls as well as messages.

We keep a 30-minute reply rule for leads, and an inbox report lets you check it: such tools show first-reply time. An example for electronics stores: [iComfort case: Instagram and paid ads for an electronics store](/en/blog/case-icomfort/). We will review your message flow and reply speed in a free audit: [request it here](/en/request/).

## How to launch Chatwoot in the first week

Switching a tool on is half the job; the other half is the team using it. A plan for week one:

1. **Day 1.** Open a Cloud account (the Hacker plan is enough for a trial) and connect one channel only: the website chat. Do not connect everything at once; mistakes get harder to find.
2. **Day 2.** Add agents, each with their own name. The customer should see a person, not "Agent 3".
3. **Day 3.** Create 15 canned replies and 5 labels. Keep labels few, or nobody uses them.
4. **Days 4–5.** Connect Instagram or Telegram and run one test conversation: receive, assign, close.
5. **Day 7.** Open the report: first-reply time, most frequent label. Review the numbers with the team and write down a standard: "5 minutes in working hours".

The most common mistake: agents keep answering the old way from personal phones and the inbox stays empty. If the owner does not insist from day one, the tool will not work.

## 3 business uses

**1. One inbox for three managers.** Connect every channel and assign each conversation to a manager. Rule: a conversation without a reply for over 30 minutes should stand out. More: [Lead response time: how it affects sales](/en/blog/lead-response-time/).

**2. Canned replies and labels.** Write answers for 15 frequent questions: price, address, hours, payment, deadlines. Labels: "new", "asked price", "needs a call", "declined". Once a month read the label report to see what people ask most.

**3. Response-time reports.** First-reply time and conversation count per agent is the simplest way to supervise a manager. Aim for under 5 minutes in working hours. On KPIs: [What is a KPI? Key metrics for marketing and sales](/en/blog/what-is-kpi/).

### Illustrative example

40 messages a day, 3 managers. Before the inbox the average first reply was 50 minutes, after it 8 minutes. If the speed-up lets 10% more conversations reach a deal, that is 4 more warm conversations a day. The numbers are illustrative; start from your own baseline.

## Neutral comparison with other inbox tools

I do not quote competitors' prices here; see our reviews: [Umnico](/en/blog/umnico-for-business/), [Wazzup](/en/blog/wazzup-for-business/), [respond.io](/en/blog/respond-io-for-business/). Comparison criteria:

| Criterion | Chatwoot | Services like Umnico, Wazzup, respond.io |
|---|---|---|
| Open source | Yes | Check each service's terms |
| Install on your own server | Possible | Check the official page |
| Price per agent | Cloud from $19, free tier up to 2 agents | Check each official page |
| WhatsApp connection | Official page lists it as a channel; Meta sets the terms | Ask which connection type (official API or ordinary) |
| Setup difficulty | Cloud low, own server high | Judge during a trial |

Rule of thumb: without an administrator and with a team up to 5, take Cloud or a ready local service; if data must stay on your server, self-host.

## Privacy

With self-hosting, conversations stay on your server, but backups, updates and access rights are your responsibility. On Cloud the data sits on the service's servers and retention is limited by plan (Hacker 30 days, Startups 1 year). State in your privacy policy that conversations are stored, and forbid managers from replying from personal phones.

## Questions and answers

### Is Chatwoot free?

On Cloud the Hacker plan is free (up to 2 agents, 500 conversations a month, 30 days of history, live chat only). You can also install the software on your own server, but the server and the administrator cost extra.

### Does Chatwoot work with Telegram and WhatsApp?

The official docs list Telegram and WhatsApp as channels. WhatsApp depends on Meta's terms; test with an Uzbek number.

### Does Chatwoot have AI?

Yes, Captain AI: 300–800 credits a month on paid plans, extra 1,000 credits cost $20.

### Does Chatwoot have an API?

The project docs have an API section; see developers.chatwoot.com. I did not test it here.

## Conclusion

Chatwoot is a strong way for a small team to build a shared inbox, especially on Cloud. Self-hosting looks cheap, but once you count the administrator's time it often is not. Define the process first: who answers, in which channel and within how many minutes, then pick the tool. Level Marketing's free audit can help answer that for your company.

## More on this topic

- [What is Umnico: one inbox for messengers, pricing and risks](/en/blog/umnico-for-business/)
- [What is Wazzup: WhatsApp and Telegram in a CRM, price, risks](/en/blog/wazzup-for-business/)
- [respond.io: pricing, WhatsApp and AI agents for business (2026)](/en/blog/respond-io-for-business/)
