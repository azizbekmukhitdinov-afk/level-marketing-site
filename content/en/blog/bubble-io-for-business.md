---
title: Bubble io: pricing, free plan and building an app without code
description: What Bubble.io is, plans and workload units as of December 2026, AI Agent and mobile apps. A 12-month cost example and a table: Bubble, AI builder, Tilda or developer.
date: 2026-12-12
slug: bubble-io-for-business
type: article
tags: bubble io, no-code, app builder, client portal, mvp
key: bubble-io-biznes-uchun
rubric: biznes
---

Bubble.io is a no-code platform for web and mobile apps without programming: pages, a database and logic are assembled in a visual editor. As of December 2026 the Free plan costs $0 and paid plans start at $32 a month on annual billing. You cannot export the code: the app stays on Bubble's servers.

## What Bubble io is and what no-code gives you

In Bubble you do not build a template website but a working app: a user registers, enters data, places an order and you get a notification. The database, the logic (workflows) and the design are in one place.

What no-code gives you is speed: an MVP (first working version) without a developer takes weeks. What you pay for is platform dependence, a monthly plan and a charge for server resources (workload).

According to the official manual, Bubble "generates" code, but you cannot export it and run it elsewhere ([manual.bubble.io](https://manual.bubble.io/help-guides/getting-started/transitioning-to-bubble-from)). Data can be exported table by table as CSV. This is the key decision point: if you later want to move to another technology, you rewrite the app.

Search suggestions also show "bubble io game": that is a query about a game, while this article is about the no-code platform.

## Bubble io pricing and the free plan (December 2026)

On the official page ([bubble.io/pricing](https://bubble.io/pricing)) paid plans are shown only at the annual-billing price. The monthly-billing price is not listed, and annual billing is presented as saving "up to 20%".

| Plan | Price (per month, billed annually) | AI credits / month | Workload units / month | What it gives |
|---|---|---|---|---|
| Free | $0 | 500 | 50,000 | development only, no live version |
| Starter | $32 | 1,000 | 175,000 | live site, custom domain, mobile app versions |
| Growth | $119 | 2,000 | 250,000 | 2 editors, 14 days of server logs, 2FA |
| Team | $349 | 4,000 | 500,000 | 5 editors, 25 branches, scheduled deployments |
| Enterprise | on request | unlimited | custom | choice of hosting location, SOC2, SSO |

On Free you cannot make the app live: a live version, TestFlight and Google Play testing and store publishing need a paid plan. A plan is bought per project: web and mobile apps share one project.

A workload unit (WU) measures server resources: the more work the app does, the more it uses. If you exceed the limit there are two paths: move to a higher plan or enable pay-as-you-go overages. Overages can be switched off; an email arrives at 75% and at 100% of usage.

Payment and sign-up from Uzbekistan: on the official page I found neither card types nor country restrictions. Register on the free plan and test payment with a small amount.

## AI in Bubble io: what the AI Agent does

Bubble has an AI Agent: you describe your idea, it builds the app structure, you confirm and add features, then the app is generated. The result is a working base with a database and workflows. The agent also helps edit the app inside the editor.

Per the official FAQ, app generation currently does not use AI credits; credits go to the AI Agent, page generation and image generation. Unused credits do not roll over.

A practical tip: a precise description speeds up the first version, but you design the data structure. An example description (illustrative):

> A trial-lesson booking portal for a learning centre. The user enters a name and phone, picks a course and a convenient time. The admin sees all bookings and changes their status. A new booking sends a notification to the manager.

## Does Bubble have a mobile app builder

Yes: per the official manual, mobile apps run on React Native and can be published to the App Store and Google Play; the web and mobile apps share one database and logic. You need a paid plan and must follow store rules (Apple and Google payment rules vary by region, so read the official documentation).

Many small businesses do not need a mobile app at all: a Telegram bot or a web page is enough. See: [What is FlutterFlow: app cost, AI and when Telegram is enough](/en/blog/flutterflow-for-business/).

## From Level Marketing's experience: point A first, the app second

Level Marketing is a marketing agency in Tashkent, 3 years old: 25+ specialists, 30+ brands and more than 200 projects. Below are three marketing rules worth applying before you build the app.

Rule one: our work starts with a brief and point A and ends at point B. Do the same for an app: do not write "booking portal", write "trial-lesson sign-ups should grow from 20 to 60". That figure decides which pages and fields you need in Bubble.

Rule two: a portal does not bring leads, advertising does. In education, across our ad accounts the average lead cost is $1.59 (Tashkent $1.27, regions $2.13), and language schools usually pay $2–4. A free first step (a trial lesson, a master class) makes leads several times cheaper. So the portal MVP should be exactly a booking for that free step, not a complex account area.

| Decision | Rule |
|---|---|
| First screen of the app | one action: "Book a trial lesson" |
| Form | name, phone, course: 3 fields |
| After a request | notify the manager, reply within 30 minutes |

Third: we reply to a lead within 30 minutes, so set up an instant notification to the manager in the portal: the reply speed, not the app, decides the sale. Compare results with the plan at month end: our monthly report is presented in person at the client's office. Ads for a learning centre: [Facebook ads for learning centres: setup by course in Uzbekistan](/en/blog/facebook-ads-for-learning-centres/). An online course example: [Online course cases: 35,000 and 25,000 Telegram subscribers from zero](/en/blog/case-online-courses-telegram-audience/). [Request a free audit](/en/request/).

## 3 practical uses for Bubble io

**1. A client portal or booking portal (MVP).** A client logs in and sees their own order or booking. To start, 3 pages: a list, a booking form and an admin table.

**2. An internal order tracker.** In a shop or workshop, order status (received, in progress, delivered) lives in the app instead of a spreadsheet. If your team already works in Google Sheets, compare with [What is AppSheet: an app from Google Sheets, price and steps](/en/blog/appsheet-for-business/) first: it may be cheaper.

**3. A marketplace prototype.** Test the idea of a platform where two sides (seller and buyer) register in 4–6 weeks. If the prototype proves itself, you decide whether to rebuild it with a developer at scale.

## Decision table: Bubble, AI builder, developer or Tilda

By criteria only, no prices. For AI builders see our own articles.

| Criterion | Bubble | AI builder (Bolt, Base44) | Custom development | Tilda |
|---|---|---|---|---|
| Start speed | fast (weeks) | fastest (days) | slow (months) | fast |
| Database, users | yes | yes, depends on platform | full | limited |
| Code ownership | no, code cannot be exported | check per platform | yours | no, site on the platform |
| Mobile app | yes (React Native) | depends on platform | full | no |
| Cost predictability | depends on WU | credits/tokens | developer hours | simple plan |

Rule: for a simple site or landing page see [Tilda AI explained: limits and price](/en/blog/tilda-ai-for-business/). For a fast prototype see [Bolt.new for business: prototypes, tokens and limits](/en/blog/bolt-new-for-business/) or [Base44 explained: no-code apps, pricing, credits and limits](/en/blog/base44-for-business/). If you need data, users and logic and do not need to own the code: Bubble. If the code must be yours, work with a developer from the start.

## 12-month cost (illustrative example)

Official prices are for annual billing ($32 and $119 a month); the rest is illustrative. Goal: a booking portal MVP.

| Item | Starter option | Growth option |
|---|---|---|
| Plan, 12 months | $32 × 12 = $384 | $119 × 12 = $1,428 |
| Domain (illustrative) | $15 | $15 |
| Freelance builder, 40 hours × $15 (illustrative) | $600 | $600 |
| Total, year 1 | ≈ $999 | ≈ $2,043 |

For comparison, illustratively: custom development 200 hours × $20 = $4,000 plus hosting. A Bubble MVP is faster and cheaper, but from year two the plan is paid every year and the app is tied to the platform. Whether Starter ($384) is enough for a small portal will be shown by WU usage: watch the usage chart for the first 2 months.

If the data is personal (name, phone), check the requirements of the personal data law on [lex.uz](https://lex.uz) and where the data is stored: per the official manual Bubble runs on AWS, and the pricing page lists a choice of hosting location only for Enterprise.

## Limits and security

- The code cannot be exported (official manual); only data goes out as CSV.
- In complex, very busy systems WU usage grows and the price is harder to predict.
- The documentation is in English, and I found no Russian or Uzbek editor interface. To make the app Russian or Uzbek you translate the texts (translations in Bubble are exported and imported via CSV).
- Do not store client passwords yourself: use Bubble's login system and give admin rights to as few people as possible.
- Editor access: remove a departing freelancer immediately.

## Questions and answers

### Is Bubble io free?

The Free plan costs nothing but is for development only: a live version, store publishing and a custom domain need a paid plan.

### Do I need a developer for Bubble io?

Not for a simple portal, but you need to understand data structure and security. On a complex project it is cheaper to hire a freelancer who works with Bubble.

### Does Bubble io have AI?

Yes, the AI Agent creates an app from a description and helps in the editor; credits are included in the plan.

### Can I move from Bubble to another platform?

Only with the data: the code cannot be exported, so you rewrite the app.

## Conclusion

Bubble is good for testing an idea quickly if you accept platform lock-in. Before building, write down points A and B and keep the first step simple. To review your marketing and lead flow together, book Level Marketing's [free audit](/en/request/).

## More on this topic

- [Bolt.new for business: prototypes, tokens and limits](/en/blog/bolt-new-for-business/)
- [What is FlutterFlow: app cost, AI and when Telegram is enough](/en/blog/flutterflow-for-business/)
- [What is AppSheet: an app from Google Sheets, price and steps](/en/blog/appsheet-for-business/)
