---
title: Keitaro tracker explained: price, who needs it, alternatives
description: What a Keitaro tracker is, its December 2026 plans, server needs, 3 legitimate uses and a cost-per-lead table for 3 landing pages. Do UTM + GA4 + CRM do the job?
date: 2026-12-12
slug: keitaro-for-business
type: article
tags: Keitaro, ad tracker, UTM, split test, ad analytics
key: keitaro-biznes-uchun
rubric: target
---

Keitaro is an ad tracker you install on your own server: it records every click on your ad, sends the visitor to the right page and ties a later lead or sale back to that click. The result is a cost per lead for each source, ad and landing page. An ordinary local business running Meta lead forms usually does not need it.

## What a Keitaro tracker is and who makes it

Keitaro is software from keitaro.io. Its official page describes it as a tool for ad performance and attribution: clicks, conversions and costs from Meta, Google, email and your website in one place. The defining trait is self-hosting: your data sits on your own VPS, not in someone else's cloud.

That is both its strength and its pain. The strength: the data and the domain are yours, and reports are fast. The pain: you buy, configure, update and back up the server yourself. The official install guide asks for a clean server with no control panel, CentOS 9 Stream (or 10 Stream), at least 4 GB RAM and 20 GB of SSD.

Keitaro was built for affiliate marketers and media buyers who push hundreds of thousands of clicks a day and count every one. If you search "keitaro tracker review" or "keitaro tracker reddit", nearly all the discussion comes from that crowd. A shop, learning centre or clinic owner asks a different question: do I need it at all?

## How a tracker works: click → redirect → postback

The idea is simple, in three steps:

1. **Click.** A person taps your ad. The link points not to your site but to the tracker's domain, and the click is logged at once (source, campaign, device, city).
2. **Redirect.** The tracker instantly sends the person to a chosen landing page. With several pages it splits the traffic between them.
3. **Postback.** When the person leaves a request or pays, your system (CRM, site, payment) sends the tracker a signal: "this click produced a result." That signal is called an S2S postback.

Now every click is tied to an outcome. Compare it with the ad account:

| Question | Ad account (Meta) | Tracker |
|---|---|---|
| How many clicks | Yes | Yes |
| Which landing page produced more leads | Partly (via pixel) | Yes, directly |
| Which ad a CRM sale came from | No | Yes, via postback |
| Meta, Google and Telegram in one report | No | Yes |
| Do you run the server yourself | No | Yes |

Note: with Meta lead forms (instant forms) the person never visits your site, so there is no click path and a tracker adds almost nothing. The lead goes from the ad account to your CRM; see [how to connect a Meta lead form to your CRM](/en/blog/connect-meta-lead-form-to-crm/).

## Keitaro pricing (as of December 2026)

[The official pricing page](https://keitaro.io/en/pricing), Individual tab, yearly billing, price per month:

| Plan | Per month (yearly billing) | Users | Domains + SSL |
|---|---|---|---|
| Starter | €40 | 1 | 1 |
| Advanced | €72 | 1 | 100 |
| Expert | €104 | 5 | 500 |

There is also a Business tab, and monthly billing costs more than yearly, so open the page before you buy. Third-party directories show other figures (€49, €89, €129 or $49) that may be out of date; trust the official site.

The licence comes on top of a server. According to the docs, under 100 000 clicks a day a VPS with 4 GB RAM and 2 CPUs is recommended. Hosting providers (DigitalOcean, Hetzner and others) are listed in the guide; check their own prices. Whether a card issued in Uzbekistan works for foreign services we cannot promise, so ask your bank. There is no free plan on the page: for "keitaro tracker free" we found no official answer, only a live demo and sign-up.

### Does Keitaro have AI?

The docs menu contains an "MCP" section, but we did not verify what it does, so we do not list it as an AI feature. In practice a general assistant such as ChatGPT, Claude or Gemini helps next to the tracker: consistent UTM names, explaining a CSV report, checking a postback URL. Never paste customer data (phone, name) into an AI tool; give it only the numbers.

## Who needs Keitaro and who does not

One decision rule: **"Does my ad send people to a website, and do I need to compare several versions?"**

| Situation | Need a tracker? |
|---|---|
| Meta lead forms, leads go to the CRM | No. The ad account and CRM are enough |
| People message in Instagram Direct | No |
| One landing page, 20–30 clicks a day | No. UTM and GA4 are enough |
| 3–5 landing pages, separate ads for each, 3 000+ clicks a month | Maybe |
| Meta + Google + Telegram in one report, postback from CRM | Yes, or a Google Sheets table |
| No technical person to run a server | No |

Bottom line: if someone can run the server, you have several sources and enough traffic, Keitaro makes sense. Otherwise it eats weeks and gives you what a spreadsheet would.

## From Level Marketing's experience: where cost per lead comes from before any tracker

We are a marketing agency in Tashkent: 3 years in business, more than 200 projects and over $700 000 of ad budgets managed in Meta ad accounts. In practice the question that comes before any tracker is different: what does a lead cost, and did it reach a sale?

Across our ad accounts the average cost per lead (lead-form ads, all periods up to November 2026) varies sharply by niche. These are ad numbers, not sales:

| Niche | Average cost per lead |
|---|---|
| Electronics and tool stores | $0.39 |
| Clinics and medicine | $0.49 |
| Education | $1.59 |
| B2B and production | $1.89 |
| Real estate and construction | $2.02 |
| Furniture and interior | $4.39 |

The practical rule that follows: when a furniture lead costs $4 and a course lead $1.6, the cheapest enquiry is not the point; the cost of a lead that reached a call in the CRM is. So for a lead-form business the core of tracking is the ad account plus the CRM, not a tracker. If you want to test landing pages, start with a plain A/B test: [A/B vs multivariate testing: which to use and when](/en/blog/ab-vs-multivariate-testing/).

Replying to an enquiry within 30 minutes is our own standard, because a slow reply makes even a cheap lead expensive. For how ads, content and sales work together in an electronics store, read [iComfort case: Instagram and paid ads for an electronics store](/en/blog/case-icomfort/).

We can work out which tracking you actually need in a free audit: [leave a request](/en/request/).

## 3 legitimate uses of Keitaro

These three do not break ad platform rules.

### 1. Split test of landing pages

One campaign, two or three pages. The tracker splits traffic evenly (say 33/33/33) and records how many leads each page produced. The docs have a section called "Split Testing of Landing Pages and Offers" for this. Rule: change one thing at a time (headline or form, not both) and draw no conclusion until each page has at least 100 clicks.

### 2. Cost per lead by UTM and sub-id

Add your own tag to every ad link (for example `sub_id=reels_01`). The report then shows spend and leads per creative. Keep names consistent with the [UTM naming convention](/en/blog/utm-naming-convention/); the basics are in [UTM tags](/en/blog/utm-tags/).

### 3. Postback from the CRM

When a lead reaches the "sale" stage the CRM sends the tracker a signal. The report then shows cost per sale instead of cost per lead. This is the most useful and hardest part: your CRM must be able to call a webhook or URL.

## Worked example: 3 landing pages, one campaign

Illustrative example (numbers are made up, not real results). A learning centre tests 3 pages and spends 1 000 000 soums on each:

| Landing page | Clicks | Leads | Conversion | Cost per lead |
|---|---|---|---|---|
| A: long page | 520 | 26 | 5.0 % | 38 462 soums |
| B: short page + form | 610 | 42 | 6.9 % | 23 810 soums |
| C: free trial lesson offer | 480 | 48 | 10.0 % | 20 833 soums |

Calculation: conversion = leads ÷ clicks (26 ÷ 520 = 5 %), cost per lead = 1 000 000 ÷ leads. At first glance C wins. But once CRM postbacks arrive, the picture can change: of C's 48 leads 5 enrol, which is 200 000 soums per enrolment; of B's 42 leads 6 enrol, 166 667 soums. Do not pick a "winner" by lead count alone; follow [conversion rate](/en/blog/what-is-conversion-rate/) and the [lead](/en/blog/what-is-a-lead/) to the end of the path.

## The alternative: UTM + GA4 + CRM

For most businesses three links in a chain replace a tracker:

- **UTM links** — tags on every ad.
- **Google Analytics 4** — website traffic and the lead event. Setup: [Google Analytics 4 basics: setup for a small business website](/en/blog/google-analytics-4-basics/).
- **Google Tag Manager** — events without code: [Google Tag Manager basics: tags, triggers and clean setup](/en/blog/google-tag-manager-basics/).
- **CRM** — a "source" field and a sale stage.

If sales involve many phone calls, tie calls to the source too: see [Calltouch explained](/en/blog/calltouch-for-business/) and [Roistat explained](/en/blog/roistat-for-business/) (cloud services, no server). A simple sheet with the columns "source, spend, leads, sales, revenue", filled in weekly, solves roughly 80 % of the task.

## Cloaking and rule-breaking: why we do not teach it

The Keitaro docs include sections such as "Black and White lists" and bot lists. Elsewhere on the internet such trackers are often mentioned for cloaking: showing the ad reviewer one page and the real visitor another. That breaks Meta and Google rules and gets accounts banned. We do not recommend or explain it. Stick to the three legitimate uses above and check [Meta's advertising standards](https://transparency.meta.com/policies/ad-standards/).

A word on data: a tracker's click log holds IP, device and city. Never put personal data such as a phone number into a postback URL; pass only an anonymous click ID.

## Questions and answers

### What is a Keitaro tracker used for?

To connect an ad click with on-site behaviour and a lead, so you can see which source and landing page produced it. A business running Meta lead forms most often does not need it.

### Is Keitaro tracker free?

No free plan is visible on the official pricing page: Starter on yearly billing is €40 a month. The server is paid separately. Check current terms on keitaro.io.

### Does Keitaro tracker integrate with a CRM?

Yes, through an S2S postback: the CRM or site sends a request to the tracker's postback address. Facebook, Google Ads and TikTok integrations are described in the docs. Your CRM must support webhooks.

### What can I use instead of Keitaro?

UTM + Google Analytics 4 + a "source" field in the CRM, and Calltouch or Roistat for calls. They need less technical skill.

## Conclusion

Keitaro is strong at a narrow job: several sources, many landing pages and enough traffic. A local business running Meta lead forms cares more about lead quality, CRM and reply speed. Which tracking your ads really need we can work out in Level Marketing's free audit.

## More on this topic

- [Google Analytics 4 basics: setup for a small business website](/en/blog/google-analytics-4-basics/)
- [Google Tag Manager basics: tags, triggers and clean setup](/en/blog/google-tag-manager-basics/)
- [Roistat explained: pricing, end-to-end analytics, alternatives](/en/blog/roistat-for-business/)
