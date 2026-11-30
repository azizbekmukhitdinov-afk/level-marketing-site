---
title: Micro-conversions: how to judge ads when sales are few
description: What micro-conversions are: add to cart, form open, call click, bot start. Which ones to track, how to choose the right one and how to use it to optimise campaigns.
date: 2026-11-30
slug: micro-conversions
type: article
tags: micro-conversions, conversion rate, analytics, paid social, Meta Pixel
key: mikrokonversiyalar
rubric: target
---

**A micro-conversion** is a small but measurable action a person takes on the way to your main goal (a purchase or a lead): adding to cart, opening a form, clicking a phone number, starting a Telegram bot, viewing the pricing page. When sales are few, micro-conversions show which way your ads are heading and give ad algorithms enough signals to learn from. But not every action is a useful signal, and the event you choose changes the outcome of the whole campaign.

## Macro vs micro: what's the difference

**A macro-conversion** is the main action that brings the business money: a payment, an order, a qualified lead. **A micro-conversion** is a step that leads towards it. How conversion itself is calculated: [What is conversion rate? How to calculate and improve it](/en/blog/what-is-conversion-rate/).

Micro-conversions do two jobs:

- **Diagnosis.** They show where people get stuck: they view the product card but don't add to cart; they open the form but don't submit it.
- **A signal for optimisation.** Ad systems learn from large numbers of events. If you make 5 sales a week, the algorithm doesn't have enough material, while micro-conversions may number in the hundreds.

## Why signal volume matters

A Meta ad set needs enough optimisation events to exit the learning phase. Meta's Business Help Centre covers this on its [learning phase page](https://www.facebook.com/business/help/112167992830700); in practice, a guide of roughly 50 events per week has been cited for years — check the current requirement on that page. If you have 6 sales a week, an ad set optimised for "Purchase" may stay in "Learning limited" for a long time.

In Google Ads, conversion actions are either **primary** or **secondary**: primary actions are used for bidding, while secondary ones only appear in reporting, in the "All conversions" column ([Google Ads Help](https://support.google.com/google-ads/answer/11461796)). So before adding a micro-conversion, decide whether it should influence bids.

## A table of micro-conversions: how valuable each one is

| Micro-conversion | What it signals | Where to track it | Signal strength |
|---|---|---|---|
| Checkout started | Very close to purchase | Pixel/CAPI, site analytics | Strong |
| Add to cart | Interest in a specific product | Pixel/CAPI, Yandex Metrica | Strong–medium |
| Form submitted (quality not checked) | Left contact details | Pixel, Metrica goal, CRM | Strong–medium |
| Phone number click | Wants to call | Metrica auto-goal, Google Ads | Medium |
| Messenger click (Telegram, WhatsApp) | Wants to write | Metrica auto-goal, link parameter | Medium |
| Telegram bot started | Started a conversation | The bot, start parameter | Medium |
| Form opened | Interested but undecided | Button click event | Medium–weak |
| Pricing or contact page viewed | Comparing options | Page goal | Medium–weak |
| 50% of video watched | Paying attention | Ads account | Weak |
| 75% page scroll, 2 minutes on site | Reading | Analytics | Weak |

The rule: pick the event that is **closest to a sale while still having enough weekly volume**. Weak micro-conversions are good for diagnosis, but optimising for them often brings people who like to click and never buy.

## Illustrative example: an online course

The numbers below are an illustrative example, not real client data.

An online design course costs 2,400,000 soums, and the margin per sale is 1,200,000 soums. The business spends 6 million soums a week on ads and makes 6 sales. Weekly events:

| Event | Per week | Conversion to sale | "Value" of one event (margin × conversion) |
|---|---|---|---|
| Course page view | 1,800 | 0.33% | 4,000 soums |
| Telegram bot start | 180 | 3.3% | 40,000 soums |
| Lead form submitted | 60 | 10% | 120,000 soums |
| Payment | 6 | 100% | 1,200,000 soums |

Conclusion: 6 "Payment" events are too few for the algorithm. There are plenty of "page views", but their link to sales is very weak. **The lead form** is closest to a sale and gives 60 events a week, so it makes sense to optimise for it.

The last column gives one more important thing: **a maximum price**. One form brings, on average, 120,000 soums of margin. So if a lead costs more than 120,000 soums, the ads lose money; a target for profit might be 60,000–80,000 soums. Right now it is 6M ÷ 60 = 100,000 soums, close to break-even, which tells you exactly where to work.

## How to set it up in practice

- **Website and Meta.** Send standard events through Meta Pixel and the Conversions API: AddToCart, InitiateCheckout, Lead, Contact. Setup guide: [Meta Pixel and Conversions API: 2026 setup guide and changes](/en/blog/meta-pixel-and-conversions-api/).
- **Yandex Metrica.** Automatic goals can track phone number clicks, messenger clicks and form submissions on their own. Note that on desktop, hovering over the number also counts as reaching the goal ([Yandex Metrica Help](https://yandex.ru/support/metrica/general/auto-goals.html)), so it is not a "call". Setup guide: [How to set up Yandex Metrica: counter, goals and Webvisor](/en/blog/how-to-set-up-yandex-metrica/).
- **Telegram bot.** Add a start parameter to the bot link, for example `t.me/your_bot?start=ads_course`. The bot receives `/start ads_course`, and you know which ad the person came from. The parameter can be up to 64 characters, using only Latin letters, digits, "_" and "-" ([Telegram documentation](https://core.telegram.org/bots/features#deep-linking)). Collecting leads with a bot: [Collecting leads with a Telegram bot: a guide for business](/en/blog/telegram-bot-for-leads/).
- **CRM.** Recalculate the micro-conversion-to-sale rate every month. The ratio drifts, and deciding on an old number is risky.

## How to name and document events

The more micro-conversions you have, the more confusion: a year later nobody remembers what "Lead_2" means. Keep a small "event register" in Google Sheets:

| Column | Example |
|---|---|
| Event name | click_phone_header |
| What triggers it | Click on the phone number in the site header |
| Where it is sent | Yandex Metrica, Meta Pixel |
| Used for optimisation | No, diagnosis only |
| Conversion to sale (last month) | 2.1% |
| Last check date | 1st of every month |

Make names precise: action plus place. Avoid generic names like "Lead" or "Conversion" — they lead straight to the mistake described below.

## Decision rules

- **You have enough weekly sales** — optimise directly for sales; keep micro-conversions for diagnosis only.
- **Few sales, many leads** — optimise for leads, but watch quality in the CRM.
- **Few leads as well** — go one step down: add to cart, bot start or messenger click.
- **Micro-conversions are growing but sales are not** — the event is "dirty": misconfigured, duplicated or unrelated to sales. Go back one step up.
- **Volume has grown** — move the signal to an event closer to the sale. A micro-conversion is a temporary bridge, not a goal.

Which metric works at which funnel stage: [TOFU, MOFU, BOFU: content and ads for each funnel stage](/en/blog/tofu-mofu-bofu-content/).

## Common mistakes

- **Calling a phone click a "Lead".** The algorithm will bring people who click numbers, not people who call. Name each event for what it really is.
- **Optimising for scroll depth or time on site.** These events are plentiful and cheap, and they barely predict sales.
- **Counting one action twice.** If Pixel and CAPI send an event without deduplication, results look twice as good. Reconcile the ads account with the CRM: [Ads Manager leads don't match your CRM: 7 causes and a check](/en/blog/ad-leads-vs-crm-mismatch/).
- **Making every micro-conversion primary.** In Google Ads, several primary actions confuse bidding: "All conversions" goes up, sales don't.
- **Not linking the cost of a micro-conversion to the cost of a sale.** "Bot starts at 5,000 soums — cheap!" means nothing if 300 starts produce one sale.

## Questions and answers

### How many micro-conversions should I track?

For diagnosis, 4–6 are enough: one per funnel step. For optimisation, choose one event per campaign.

### Does optimising for a micro-conversion lower lead quality?

It can, especially with weak events. So check the micro-conversion-to-sale rate in your CRM every month and, if quality drops, go back to an event closer to the sale.

### How can I measure messages to Telegram or Instagram Direct?

A click on the messenger button on your site can be a Metrica goal or a Pixel event. In messaging campaigns, conversations started are shown in the ads account, but you must reconcile them with sales in the CRM.

### Do offline businesses have micro-conversions?

Yes: building a route on a map, tapping the call button, viewing a branch address. They don't fully measure store visits, but they show which ads spark interest.

## Conclusion

When sales are few, micro-conversions give your ads their eyesight back: they show where you lose people and give the algorithm a signal to learn from. Choose the event closest to the sale with enough volume, check its conversion to sales every month, and move the signal up as volume grows. If you want to know which of your events really predict sales, book a free audit with Level Marketing and we will check your analytics and campaigns together.

## More on this topic

- [Retargeting: how to bring back people who didn't buy](/en/blog/how-retargeting-works/)
- [A landing page that converts: the structure, block by block](/en/blog/landing-page-that-converts/)
- [Connect a Meta lead form to your CRM: 4 ways and a checklist](/en/blog/connect-meta-lead-form-to-crm/)
