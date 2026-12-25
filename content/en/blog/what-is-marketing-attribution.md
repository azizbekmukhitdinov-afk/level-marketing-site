---
title: What is marketing attribution? Types and a worked example
description: What is marketing attribution: the rule for crediting a sale or lead to ad channels. Main types, a worked example in so‘m, tracking methods and a setup list.
date: 2026-12-25
slug: what-is-marketing-attribution
type: article
tags: attribution, analytics, advertising, marketing, conversions
key: atributsiya-nima
rubric: biznes
cohort: biz
---

Marketing attribution is the process of assigning credit for a sale, lead or other important action to the ads and channels a customer met along the way. It answers which ad, channel or post produced the result, so the next budget goes to what works instead of to whichever platform reports the biggest number.

## Why attribution matters

Attribution turns budget decisions from guesswork into bookkeeping. A customer seldom buys after one touch: they watch an Instagram video, read a Telegram post, later search your name on Google and call. If you record only the last step, the video that introduced you looks useless and gets switched off.

The second problem is that every platform tries to claim the sale. Differences between Meta, Google and your CRM are normal because their rules and time windows differ.

## Types of attribution

The main types differ in which step of the journey receives the credit.

| Type | Who gets the credit | When it fits |
|---|---|---|
| Last click | The source just before purchase | Short, simple purchases |
| First click | The source that introduced you | Judging how new people find you |
| Linear | Every step equally | Seeing a long journey |
| Data-driven | Whatever the algorithm estimates | When there are many conversions |

Not every option exists on every platform: as of December 2026, [GA4 help](https://support.google.com/analytics/answer/10596866) lists three models, namely data-driven, paid and organic last click, and Google paid channels last click. The full comparison is in our article on [attribution models](/en/blog/attribution-models/).

## Worked example in so‘m

The same sale produces different figures under different rules. In this illustrative example a customer saw an Instagram ad, read a Telegram post, then arrived from Google and spent 900,000 so‘m.

| Rule | Instagram | Telegram | Google |
|---|---|---|---|
| Last click | 0 | 0 | 900,000 |
| First click | 900,000 | 0 | 0 |
| Linear | 300,000 | 300,000 | 300,000 |

Revenue stays the same, yet the budget decision changes. Always state on the report which rule you used.

## From Level Marketing's experience: platform figures and real customers

We are a Tashkent marketing agency, three years old, trusted by more than 30 brands, and we work in six steps from point A to a report on point B. Our strategies keep plan next to actual, and we present the monthly report in person at the client's office.

The most useful attribution habit is not to confuse a lead in the ad account with a customer in the CRM. Across our ad accounts, a lead-form lead in furniture and interior costs $4.39 on average, while a direct message costs about $1.2. These are different formats with different quality, so we do not blend them into one "cost per lead", and we suggest you do not either. Record the source of every request on the day it arrives, because nobody remembers it later. To see where your tracking breaks, [request a free audit](/en/request/).

## How to set up attribution

Start with one consistent way of recording, not with a complex tool.

1. Put [UTM tags](/en/blog/utm-tags/) on every link.
2. Give channels separate promo codes or phone numbers.
3. Have the sales rep pick the answer to "how did you hear about us?" from a fixed list in the CRM.
4. Keep the same attribution window in your Meta and Google reports.
5. Once a month, compare platform figures with CRM sales.

In Uzbekistan, Telegram, phone calls and cash make tracking harder; practical fixes are in [attribution in Uzbekistan](/en/blog/attribution-in-uzbekistan/).

## Attribution vs incrementality

Attribution divides credit, while incrementality asks whether the sale would have happened without the ad. Someone searching your brand name may have come anyway. You test it by pausing ads for part of a region or audience and comparing sales. For a small business the result is often unclear because the numbers are small.

## Cost per sale by channel

The practical output of attribution is what one customer costs in each channel: channel spend divided by the sales credited to it. Illustrative example:

| Channel | Spend, so‘m | Leads | Sales | Cost per sale |
|---|---|---|---|---|
| Instagram | 6,000,000 | 150 | 20 | 300,000 |
| Google | 3,000,000 | 40 | 12 | 250,000 |
| Telegram channel | 2,000,000 | 60 | 4 | 500,000 |

The Instagram lead is cheap at 40,000 so‘m and the Google lead dearer at 75,000, yet Google wins on cost per sale. Moving budget by lead price alone would be a mistake.

## CRM fields to record

Keep six fields: first source, last source, campaign from the UTM tag, request date, sale date and amount, and status. Anything not recorded on the day cannot be rebuilt later by any tool.

## Common mistakes

Adding up sales from every ad account counts one purchase several times. Changing the rule mid-month makes periods impossible to compare. Judging a channel on four sales is premature. And customers who walk into the shop and pay in cash often never get recorded at all.

## A 15-minute weekly check

Attribution is not something to set once and forget. Each week look at how many requests have no source, whether any links are untagged or broken, and how far ad account leads differ from CRM records. If the gap jumps, look for a technical cause first: the form, the integration or a rep who stopped filling in the field.

## Questions and answers

### How is attribution different from conversion?
A conversion is the action a customer takes; attribution is the decision about which source gets credit for it.

### What is an attribution window?
The period after an ad interaction during which a result is credited to the ad. Meta's rules are covered in [the attribution window guide](/en/blog/meta-attribution-window/).

### What is enough for a small business?
Start with the last source plus the sales rep's question, and keep both figures side by side.

## Conclusion

Attribution will not give you the whole truth, but it stops you splitting the budget blind. Choose one rule, write it down and keep checking it against the CRM.

## More on this topic
- [Attribution models: from last click to data-driven](/en/blog/attribution-models/)
- [UTM tags: how to know where every customer came from](/en/blog/utm-tags/)
- [Attribution in Uzbekistan: Telegram, phone calls and cash](/en/blog/attribution-in-uzbekistan/)
