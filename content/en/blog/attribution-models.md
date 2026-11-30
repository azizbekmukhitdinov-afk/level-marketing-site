---
title: Attribution models: from last click to data-driven
description: What attribution models are: last click, first click, linear, time decay, position-based and data-driven compared on one example, plus which one suits a small business.
date: 2026-11-30
slug: attribution-models
type: article
tags: attribution, analytics, Google Ads, GA4, ad performance
key: atributsiya-modellari
rubric: target
---

**An attribution model** is the rule that splits the credit for a sale or a lead between the ad channels and clicks on a customer's path. People rarely buy right after one ad: they see you on Instagram, read about you in Telegram, then search on Google. How much each channel gets depends on the model you pick, and the budget is then split by that credit.

## Why it is a budget question

Every ad platform tries to claim the sale for itself. Meta Ads Manager, Google Ads and Yandex Metrica can each show the same sale. If you decide "which channel works" from those numbers, the attribution model is effectively making the decision for you.

So the model is not a technical setting. It directly changes the answer to "which channel do we scale and which do we switch off". Why platforms and your CRM disagree: [Ads Manager leads don't match your CRM: 7 causes and a check](/en/blog/ad-leads-vs-crm-mismatch/).

## The main models

| Model | Rule | Who looks good in the report |
|---|---|---|
| Last click | 100% to the last click before the sale | Branded search, retargeting |
| First click | 100% to the first click | Prospecting ads, reach channels |
| Linear | Equal share to every click | Everyone a little |
| Time decay | Clicks closer to the sale get more | Closing channels |
| Position-based | Classic version: 40% first, 40% last, 20% spread across the middle | Openers and closers |
| Data-driven | An algorithm estimates each click's contribution from your data | Accounts with plenty of data |

The first five are rule-based: a person sets the rule in advance. Data-driven compares paths that converted with paths that did not and works out the shares itself.

## One path, six answers

Illustrative example: a kitchen appliance shop, a purchase of 2,000,000 soums. The customer's path:

- **Day 1:** clicked an Instagram Reels ad and browsed the catalogue.
- **Day 5:** clicked a link in a paid post in a Telegram channel.
- **Day 10:** searched Google for "gas stove price Tashkent" and clicked an ad.
- **Day 12:** searched for the shop's name, clicked the brand ad and ordered.

| Model | Instagram | Telegram | Google generic search | Google brand |
|---|---|---|---|---|
| Last click | 0 | 0 | 0 | 2,000,000 |
| First click | 2,000,000 | 0 | 0 | 0 |
| Linear | 500,000 | 500,000 | 500,000 | 500,000 |
| Time decay | 260,000 | 380,000 | 620,000 | 740,000 |
| Position-based 40/20/40 | 800,000 | 200,000 | 200,000 | 800,000 |

For the time decay row we assumed a 7-day half-life: a click 7 days before the sale gets half the credit of a click on the day of the sale. Real systems may use other parameters.

Now imagine 30 such sales a month. In the last-click report Instagram brought zero sales, and you are tempted to switch it off. In the first-click report branded search looks useless. Both are parts of the same truth. We compare these two models in detail on one path in [Last click vs first click: one customer path, two stories](/en/blog/last-click-vs-first-click/).

## What platforms offer today

Model lists change over time, so check the official help centre before you set anything up.

- **Google Ads.** Two models remain: last click and data-driven. First click, linear, time decay and position-based were removed in 2023, and conversion actions using them were moved to data-driven ([Google Ads Help](https://support.google.com/google-ads/answer/6259715), [announcement](https://support.google.com/google-ads/answer/13427716)).
- **GA4.** Data-driven, "Paid and organic last click" (last click ignoring direct visits) and "Google paid channels last click". The rule-based models were removed in November 2023 ([GA4 Help](https://support.google.com/analytics/answer/10596866)).
- **Yandex Metrica.** Last click, first click and last significant click (cross-device versions) plus automatic attribution; the set changed in 2026, so check the current list in [Metrica Help](https://yandex.ru/support/metrica/reports/attribution-model.html). Setup: [How to set up Yandex Metrica: counter, goals and Webvisor](/en/blog/how-to-set-up-yandex-metrica/).
- **Meta.** In Ads Manager you choose an attribution window rather than a model: how many days after a click or a view a conversion is credited to the ad. More in [Meta attribution window: how to read results in your report](/en/blog/meta-attribution-window/).

Key takeaway: each platform only knows the steps it saw. Google Ads does not see the Telegram post, Meta does not see the Google search. Add up the platform reports and you get more sales than really happened.

## Which model suits a small business

Without hundreds of online conversions a month, complex models often give an illusion of precision rather than precision. A practical approach has three layers.

**1. Two fields in the CRM.** For every lead, record the first source and the last source. The first is where the customer heard about you (the salesperson's question or the UTM of the first visit); the last is the link they used to submit the request. Link tagging: [UTM tags: how to know where every customer came from](/en/blog/utm-tags/).

**2. The overall result.** Every month compare total marketing spend with total sales. However credit is split, the total does not lie. If total sales drop after you switch a channel off, it mattered more than the report suggested.

**3. Inside a platform, the default model.** In Google Ads, with enough conversions, data-driven gives automated bidding a better signal; with few, last click is fine. But when you split budget between channels, rely on the CRM, not the platform report.

| Business situation | Recommendation |
|---|---|
| Short path: decision in 1–2 days (delivery, call-out services) | Last click is enough; reconcile with the CRM |
| Long path: weeks (furniture, renovation, education) | Record first and last source in the CRM and read them together |
| Large share of branded search and retargeting | Do not trust last click: these channels harvest demand others created |
| Hundreds of online sales a month, GA4 set up | Try data-driven and compare it with last click |

Why retargeting looks especially good under last click: [Retargeting: how to bring back people who didn't buy](/en/blog/how-retargeting-works/).

## Common mistakes

- **Treating the sum of platforms as truth.** Meta shows 40 sales, Google 35, the CRM 50. Both platforms claimed the same customer.
- **Switching models mid-month.** A model change breaks comparison with the previous period. If you switch, note the date.
- **Forgetting offline steps.** A banner outside the shop, a referral, a phone call: no model sees them. How to measure them: [How to measure offline advertising: QR codes, promo codes, CRM](/en/blog/measure-offline-advertising/).
- **Thinking the model shows cause.** Attribution is a splitting rule, not an experiment. To know whether a channel creates sales, pause it for a while or switch it off in one region and compare the total.
- **Comparing ROAS across models.** If one channel's ROAS uses last click and another's uses data-driven, they are not comparable. On ROAS: [What is ROAS: return on ad spend and how it differs from ROMI](/en/blog/what-is-roas/).

## Questions and answers

### Which model is the most correct?

None is right for everyone. Each model answers its own question: first click asks "who found the new customer", last click asks "who closed". For a small business, seeing both side by side in the CRM is more useful than one "smart" model.

### Does data-driven attribution work on a small account?

Google moved conversions from the old rule-based models to data-driven, but with few conversions the algorithm draws conclusions from little data. Keep comparing its numbers with last click and your CRM.

### Meta and Google show more sales than the CRM. Who is lying?

Nobody. Each platform credits the sale to itself under its own window and model. The real number of sales is in the CRM; channel shares follow whatever rule you choose.

### How do I account for ads in Telegram channels?

Give each post its own UTM-tagged link or promo code and record it in the CRM as the first source. More in [Advertising in Telegram channels: buying posts and measuring](/en/blog/buying-ads-in-telegram-channels/).

## Conclusion

An attribution model splits the same sale between channels in different ways and so changes your budget decisions. Google Ads and GA4 today essentially offer last click and data-driven, while Meta counts by its own window. For a small business the most reliable route is to record first and last source in the CRM and watch the overall result. Level Marketing presents its monthly report in the client's office; in our free audit we can check together how your channels are being counted.

## More on this topic

- [Last click vs first click: one customer path, two stories](/en/blog/last-click-vs-first-click/)
- [Meta attribution window: how to read results in your report](/en/blog/meta-attribution-window/)
- [UTM tags: how to know where every customer came from](/en/blog/utm-tags/)
