---
title: Apify explained: pricing, Actors and is web scraping legal
description: What Apify is and does for a business: December 2026 pricing, Apify Store, MCP, a step-by-step competitor price monitor and the legal limits of scraping.
date: 2026-12-12
slug: apify-for-business
type: article
tags: Apify, web scraping, automation, competitor analysis, data collection
key: apify-biznes-uchun
rubric: biznes
---

Apify is a platform for automatically collecting data from public websites (web scraping) and automating routine work. It offers ready-made programs called Actors: you give a list of links and get a table back. The free plan includes $5 of usage a month. The main risk is not technical but about rules: platform terms and personal data.

## What Apify is, and scraping in plain words

Scraping means a program does what a person does in a browser (open a page, copy a price), but across hundreds of pages in an hour. The result is usually a table: product name, price, date.

Three things are enough to understand in Apify:

- **Actor** — a ready program for one task (for example, collecting prices from a site).
- **Apify Store** — a catalogue of Actors: you pick a ready one and write no code.
- **Console** — the panel where you run an Actor, set a schedule and download the result.

You can download the result as CSV or Excel, or pass it through the API to Google Sheets, n8n or Make.

## Apify pricing (as of December 2026)

From the official [pricing page](https://apify.com/pricing):

| Plan | Per month | Usage included | Price of 1 CU |
|---|---|---|---|
| Free | $0 | $5 | $0.20 |
| Starter | $19 ($17 billed yearly) | $19 | $0.20 |
| Scale | $199 ($179 billed yearly) | $199 | $0.16 |
| Business | $999 ($899 billed yearly) | $999 | $0.13 |

A CU (compute unit) is allocated memory multiplied by run time: 1 GB for one hour is 1 CU. On Free, once the limit runs out access is blocked until the next month; on paid plans the overage goes onto the next invoice. Some Store Actors charge differently, per result or per event, so read the price on each Actor's own page.

## Apify MCP and AI agents

According to the pricing page the MCP server is available on every plan, including Free. That means an AI assistant (for example Claude or ChatGPT connected through MCP) can run a Store Actor itself and read the result. It is convenient, but keep control: cap the spend per run and never give the AI confidential client data. Rules: [AI and data privacy: what never to paste and which plan to use](/en/blog/ai-data-privacy/).

## Is web scraping legal: 3 limits

Short answer: collecting public data is not banned in itself, but it is easy to go wrong in three places. This is not legal advice; ask a lawyer about your own project.

1. **Platform terms.** Instagram's and Facebook's terms restrict automated data collection without permission — read the current text on the [Instagram Terms of Use](https://help.instagram.com/581066165581870) page. So scraping other people's accounts with an "Instagram scraper" Actor is a risky route, up to blocking your own account. Every site has its own terms — read them before running anything.
2. **Personal data.** A name, a phone number, an address are personal data. In Uzbekistan collecting and processing them is regulated by law: [the law "On Personal Data" on lex.uz](https://lex.uz/docs/4396419) (as of December 2026). That data is publicly visible does not mean the person agreed to its collection. More: [Customer database and personal data in Uzbekistan: a guide](/en/blog/customer-database-personal-data-uzbekistan/).
3. **Copyright.** A price or a fact is one thing; republishing someone's texts, photos and reviews on your own site is another.

Practical rule: collect less, never take personal data, and do not overload the site (few requests, off-peak hours).

## Three legitimate, useful uses

### 1. A weekly monitor of competitors' public prices

Steps: (1) put 10–30 links to competitor product pages in a sheet; (2) choose a general web scraper Actor in the Store; (3) mark the fields you need (name, price); (4) run it once a week from the sheet; (5) export to Google Sheets and compare with last week. How to read the result: [Competitor analysis: what you can learn in one day](/en/blog/competitor-analysis/).

### 2. Collecting reviews of your own business from maps

Download the reviews of your own branch and give them to an AI. A prompt example: "Here are 120 reviews. List the 5 most repeated complaints and give one concrete fix for each. Leave personal names out of the report." The result is a list of problems you can solve yourself.

### 3. Checking your own site for SEO

An Actor that crawls your site's pages will put titles, status codes and broken links in a table. The checklist: [SEO audit checklist: a step-by-step guide for small business](/en/blog/seo-audit-checklist/).

## From Level Marketing's experience: define the metric, then collect

We transcribed about 3,000 of our own ad videos and compared hook rate, hold rate and lead cost — our rules on video length and first phrases grew out of that. The main lesson about collecting data: a lot of data alone gives nothing; comparable metrics do.

So before scraping, answer one question: which decision will this table change? If you collect competitor prices, the decision is a price, a promotion or an offer.

We have worked for 3 years; 25+ specialists, more than 200 projects and over $700,000 of ad budgets in Meta ad accounts. Average lead cost across our ad accounts (lead-form ads, to November 2026) differs strongly by niche:

| Niche | Average lead cost |
|---|---|
| Electronics and tools stores | $0.39 |
| Education | $1.59 |
| B2B and production | $1.89 |
| Furniture and interior | $4.39 |

Practical conclusions:

- In niches with an expensive lead (furniture, interior), knowing competitors' prices and promotions helps you set the ad budget more precisely: every $4 lead spent on a weak offer is too expensive.
- For a shop or a wholesaler, run the monitor weekly, not daily: pricing decisions are made once a week.
- A wholesale B2B example: [TEH case: a power tools wholesaler goes online — 18,661 enquiries at $0.51 each](/en/blog/case-teh-power-tools/).

To tie ads and data into one decision, [request a free audit](/en/request/).

## Cost calculation: an illustrative example

An illustrative example (the real price is on the Actor's page): 300 competitor product pages, once a week. That is about 1,200 results a month. If the Actor charges $2 per 1,000 results, the monthly cost is about $2.40, inside the $5 of the Free plan. Doing the same by hand takes, in this illustration, 3 hours a week, or 12 hours a month. The conclusion: for a small volume the fee is almost zero; the real cost is the time to read the result and decide.

## How to choose an Actor, and a ready prompt

The Store has dozens of Actors per task. Before choosing, check five things:

| Question | What to check |
|---|---|
| Price model | what the Actor charges per 1,000 results or per run time |
| Updates | date of the last update: if the site changes, an old Actor breaks |
| Reviews | what other users write |
| Fields | whether it returns the columns you need (price, name, availability) |
| Data type | whether it collects personal data — if so, skip it |

Once the result is in a sheet, give an AI this prompt: "Here is a two-week price table (A — product, B — last week, C — this week). List products whose price changed by more than 5% and write one recommendation for each: change our price, run a promotion or do nothing." The table should hold only product and price, no personal data.

## What not to do

- Collect phone numbers and names to send SMS or call without consent — that is spam and breaks both the law and platform rules.
- Mass-collect other people's accounts (lists of Instagram followers and the like).
- Copy competitors' texts and photos onto your site.
- Get at data closed behind a login.

## Who it is for

- **A fit:** an online shop and a wholesale company (price monitoring), a business with several branches (reviews), a company with a large site.
- **Not necessary:** a small service with one Instagram page — manual watching is enough.
- If you want to start automation with other tools: [n8n explained: business automation, pricing and lead → CRM flow](/en/blog/n8n-for-business/), [Make AI agents explained: credits, lead routing and n8n](/en/blog/make-ai-agents-for-business/).

## Questions and answers

### Is Apify free?

There is a Free plan: $5 of usage a month. When the limit is used up, access is blocked until next month.

### Can I use an Instagram scraper on Apify?

Technically such Actors exist in the Store, but Instagram's terms restrict automated collection without permission. For the safety of your own account, avoid it.

### What is an Apify API token?

A secret key that lets your program control Apify. Never share it and never paste it into a chat.

### Can I pay for Apify from Uzbekistan?

The pricing page has no separate information about Uzbekistan. Try Free first and check the payment method.

## Conclusion

Apify automates simple tasks cheaply — prices, reviews, a site check — but only for public, non-personal data. Define the decision and the metric first, then test one Actor on the free plan. If you want ads and competitors reviewed together, ask Level Marketing for the free audit.

## More on this topic

- [n8n explained: business automation, pricing and lead → CRM flow](/en/blog/n8n-for-business/)
- [Make AI agents explained: credits, lead routing and n8n](/en/blog/make-ai-agents-for-business/)
- [Zapier AI explained: pricing, agents and lead automation](/en/blog/zapier-ai-for-business/)
