---
title: Last click vs first click: one customer path, two stories
description: Last-click and first-click attribution on one customer path: how each model distorts budget decisions, a table to find each channel's role, and how to track both in a CRM.
date: 2026-11-30
slug: last-click-vs-first-click
type: article
tags: attribution, last click, first click, ad budget
key: oxirgi-va-birinchi-klik
rubric: target
---

**Last-click attribution** is the rule that gives 100% of a sale to the last ad click before the purchase. **First click** gives all the credit to the click through which the customer first found you. Both are simple and easy to explain, yet they draw opposite conclusions from the same sale. Below we take one customer path and show how each model can push your budget the wrong way.

## One customer's path

Illustrative example: a Tashkent workshop making made-to-order kitchens. Average order: 18,000,000 soums. The customer's 16-day path:

| Day | Step | Channel |
|---|---|---|
| 1 | Saw a finished kitchen in a Reels ad, went to the profile | Instagram, new audience |
| 3 | Opened the catalogue from a paid post in a Telegram channel | Telegram post |
| 8 | Clicked an ad shown to site visitors, checked prices | Instagram retargeting |
| 14 | Searched Google for "custom kitchen", clicked an ad | Google generic search |
| 16 | Typed the workshop's name into Google, clicked the brand ad, submitted a request | Google branded search |

After the request a manager called, a measurer visited, and the customer paid.

**Under last click:** all 18,000,000 soums go to Google branded search. Instagram, Telegram and generic search get zero.

**Under first click:** all 18,000,000 soums go to Instagram Reels. The other four steps get zero.

Both reports are technically correct. But the customer did not search for the workshop's name out of nowhere: they learned it from Reels and Telegram. And Reels alone did not close the sale either: the customer needed a price, trust and a reminder.

## At the scale of a month

Now take the whole month. Illustrative example: 40 sales in the CRM, each with its first and last source recorded.

| Channel | Budget, mln soums | Sales: last click | Sales: first click | Cost per sale: last | Cost per sale: first |
|---|---|---|---|---|---|
| Instagram Reels (new audience) | 12 | 6 | 20 | 2.00 mln | 0.60 mln |
| Instagram retargeting | 3 | 9 | 0 | 0.33 mln | — |
| Telegram posts | 4 | 3 | 9 | 1.33 mln | 0.44 mln |
| Google generic search | 6 | 8 | 9 | 0.75 mln | 0.67 mln |
| Google branded search | 2 | 14 | 2 | 0.14 mln | 1.00 mln |
| **Total** | **27** | **40** | **40** | **0.68 mln** | **0.68 mln** |

The total cost per sale is the same under both models: 675,000 soums. Only the split of credit differs. Yet the channel ranking flips: under last click Reels is the most expensive channel, under first click one of the cheapest.

## How last click misleads

Looking at the last-click report, a manager makes a logical call: "We spent 12 million on Reels for 6 sales and 2 million on brand for 14. Cut Reels to 4 million and move the money to brand and retargeting."

Illustrative continuation: for the first 2–3 weeks nothing changes, because people who saw Reels earlier are still searching. Then branded searches fall, the retargeting audience (site visitors) shrinks, and the extra brand money has nowhere to go: the number of people searching for your name does not grow with your brand-ad budget. Total sales drop, and the report does not show why.

Last click systematically overrates:

- **Branded search**, which does not create demand but harvests demand other channels created. How well known your brand is: [Brand awareness: how to measure it and how to grow it](/en/blog/brand-awareness/).
- **Retargeting**, which is shown only to people already interested, so it sits close to conversion. More in [Retargeting: how to bring back people who didn't buy](/en/blog/how-retargeting-works/).
- **Direct visits and bookmarks**, which is why the last-click model in GA4 ignores direct traffic ([GA4 Help](https://support.google.com/analytics/answer/10596866)).

## How first click misleads

The opposite mistake exists too. From the first-click report: "Retargeting brought zero new customers and brand is expensive, so switch both off and put everything into Reels."

Illustrative continuation: Reels reaches more people and profile visits grow, but some interested people never get the reminder they need. In long-decision categories (furniture, renovation, education) people think for 2–3 weeks; if price, work samples and a warranty do not reach them in that time, they buy elsewhere. And if you switch off brand ads, someone else's ad may appear first when people search for your name.

First click overrates:

- **Reach and prospecting campaigns**, which tend to sit at the start of the path.
- **Cheap traffic sources**, which bring many first-time visitors who may be low quality.

And it does not see the closing work at all: the manager's call, retargeting, search. All the stages of the path are covered in [Customer journey map: what people go through before they buy from you](/en/blog/customer-journey-map/).

## Find each channel's role: read both reports together

Do not set the two models against each other; read them as a ratio. For each channel calculate **first-click sales ÷ last-click sales**.

| Ratio | Channel role | How to judge it | Channels in the example |
|---|---|---|---|
| Above 1.5 | Opener: creates new demand | By first click and total sales trend | Reels (3.3), Telegram (3.0) |
| 0.67–1.5 | Both roles | By the average of both models | Google generic search (1.1) |
| Below 0.67 | Closer: harvests existing demand | By last click, but test with a pause before scaling | Retargeting (0), brand (0.14) |

The rule is simple: do not judge an opener by last click or a closer by first click. Raising a closer's budget only makes sense if the openers create enough demand.

The most honest way to check whether a channel adds sales is an experiment: pause it for 2–4 weeks (or switch it off in one region) and compare total sales with the previous period. No reporting model can show this.

## Tracking both sources in practice

Platforms will not give you this table. Google Ads now offers only last click and data-driven ([Google Ads Help](https://support.google.com/google-ads/answer/6259715)), and Meta only sees its own ads. So the data has to be collected in the CRM:

- **Website form.** Store the first visit's UTM tags in the browser and pass them into the request as a hidden field; the last UTM is the tags of the page the request was sent from. Tagging rules: [UTM tags: how to know where every customer came from](/en/blog/utm-tags/).
- **Meta lead forms.** The last source is the ad with the form; it should reach the CRM automatically: [Connect a Meta lead form to your CRM: 4 ways and a checklist](/en/blog/connect-meta-lead-form-to-crm/).
- **The salesperson's question.** "Where did you first see us?" with a fixed list of answers (Instagram, Telegram, Google, a friend's referral, outdoor ads). Not free text, or you cannot analyse it.

Yandex Metrica has a first-click model ([Metrica Help](https://yandex.ru/support/metrica/reports/attribution-model.html)), and GA4 shows a user's first source as a separate dimension. But for sales closed by phone or in Telegram, the CRM remains the main source.

An overview of all models: [Attribution models: from last click to data-driven](/en/blog/attribution-models/).

## Mistakes when comparing the two models

- **Comparing different periods.** In long-decision businesses, someone who arrived by first click this month buys next month. Look at at least 2–3 months of data together.
- **Mixing leads and sales.** The ratio can look one way for leads and another for sales. For budget decisions, use paid sales.
- **An empty "first source".** If more than a third of sales have no first source recorded, the table is unreliable. Fix the habit of filling it in first.
- **Sharp decisions from one month.** Do not triple or cut a channel's budget at once; move in 20–30% steps and watch total sales.

## Questions and answers

### Which report should I show the owner?

Both, plus the total. One table: channel, budget, first-click sales, last-click sales, ratio. Total sales and total cost per sale are the most important row.

### What if the customer path has only one step?

Then both models give the same result. In fast-decision businesses (food delivery, urgent services) the gap is small; in long-decision ones it is large.

### Can I trust what customers say about their first source?

Not fully: people name what was most vivid or most recent. Combined with UTM data, though, it is a good cross-check, especially for offline and referral channels.

### Should I drop last click entirely?

No. It is handy for managing closing channels and comparing keywords and ads. The problem is only making it the single source for splitting budget between channels.

## Conclusion

Last click praises closers, first click praises openers, and each on its own pushes the budget the wrong way. Record both sources for every sale in your CRM, find each channel's role from their ratio and check decisions against total sales. Level Marketing's reports put plan and actual side by side; in our free audit we can look together at how your channels are being judged.

## More on this topic

- [Attribution models: from last click to data-driven](/en/blog/attribution-models/)
- [Customer journey map: what people go through before they buy from you](/en/blog/customer-journey-map/)
- [Retargeting: how to bring back people who didn't buy](/en/blog/how-retargeting-works/)
