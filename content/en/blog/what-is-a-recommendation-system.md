---
title: What is a recommendation system: types and example
description: What a recommendation system is, collaborative and content-based approaches, a ready “bought together” table for a small shop, metrics and common mistakes.
date: 2026-12-25
slug: what-is-a-recommendation-system
type: article
tags: recommendation system, upselling, retail, AI
key: tavsiya-tizimi-nima
rubric: biznes
cohort: biz
---

A recommendation system is software that suggests a suitable product, video or service based on a user’s behaviour and item features. Examples are the “customers also buy” block in an online shop, the next videos on a video platform and music playlists.

## Types of recommendation systems

There are three main approaches, often combined.

| Type | Based on | Strength | Weakness |
|---|---|---|---|
| Content-based | Item features | Works for new customers | Repeats similar things |
| Collaborative | Purchases of similar people | Finds unexpected links | Weak with little data |
| Rule-based | Rules a manager writes | Clear and cheap | Updated by hand |

## The cold start problem

A new customer or product has no history, which is called the cold start. The remedy: show popular items, ask two or three questions (“who is it for?”) and suggest by category.

## A ready table for a small shop

You do not need a large system. Count pairs in three months of receipts (illustrative).

| Main product | Suggest with it | Receipts with the pair out of 100 |
|---|---|---|
| Phone | Case and screen protector | 45 |
| Mattress | Pillow | 20 |
| Blender | Lidded container | 12 |

The cashier or website offers items from this table. Track the result with [units per transaction](/en/blog/units-per-transaction-upt/): if it rises, the offer works.

## Which metrics to use

Clicks on suggestions are not enough; revenue matters.

1. Average receipt value.
2. Items per receipt.
3. Share of sales from recommendations.
4. Returns, which poor advice increases.
5. Repeat purchases, shown by [cohort analysis](/en/blog/cohort-analysis/).

Test with two groups, one seeing recommendations and one not, and compare over several weeks.

## Building the table

Move receipt data into a sheet: date, receipt number, item. Then count the receipts in which each pair appears. Ignore pairs seen only once or twice, which may be chance. Take the ten most frequent pairs and write them briefly for sales staff. Refresh the table each quarter for seasonal goods, since what is bought together differs in summer and winter.

## From Level Marketing's experience: ads recommend too

We are a marketing agency in Tashkent, and more than 600 000 dollars of budget has gone through our Meta ad accounts. Social networks are recommendation systems themselves: the algorithm picks who sees an ad, while the business supplies clear signals and good material.

In our accounts, electronics and tool stores average 0.39 dollars per lead, and with instalments it drops to 0.16–0.47. A matching offer matters: product, price and payment terms together help the algorithm find the right people. Our advice: test two or three offers in ads first. [Request a free audit](/en/request/).

Do not stop at the offer itself: how a cashier or bot words it also affects results.

It works in a small shop too, because it needs careful observation rather than big technology.

## Data and privacy

Collect only what you need; purchase history is often enough. Tell customers why they see a suggestion and let them switch it off, which builds trust. Be careful with sensitive topics such as health or money.

## Common mistakes

Recommending what was just bought, showing out-of-stock goods, pushing only expensive items. Block these with rules: stock check, exclude the last purchase, set a price range. A [CRM](/en/blog/crm-for-small-business/) helps keep sales and customer history in order.

## How to offer at the point of sale

It must not feel pushy. A cashier says “There is a matching case for this phone, shall I show it?” and does not repeat after a no. In an online shop the block sits on the basket page without blocking the main purchase. Offer two or three items at most, and replace those nobody takes each month.

Illustrative: with an average receipt of 200 000 soum, if every tenth customer adds 30 000, a thousand receipts add 3 000 000 soum of revenue.

## Recommendations in content and messages

Suggestions need not live only in the basket. A Telegram post saying “people who buy this also choose that” or a message after purchase is a recommendation too. Timing matters: the day after someone buys a mattress, offer a pillow or bedding, not another mattress. Several messages a day make people unsubscribe, so set a limit.

## A one-month test plan

Week one, pick three pairs; week two, watch how staff offer them; week three, compare average receipt and item count; week four, replace what did not work. The cycle is cheap and needs no developer.

## What to ask sales staff

Check recommendation quality with staff too, since they hear first what customers refuse and why. Ask weekly which offer is accepted easily and which annoys.

## Questions and answers

### Do I need AI?

No. For a small catalogue a rule table is often enough.

### How much data is required?

There is no hard threshold; more history gives better results.

### What about marketplaces?

The platform controls recommendations; you improve your listing and reviews.

### Can recommendations hurt?

Yes, pushy or irrelevant suggestions annoy customers.

## Conclusion

A recommendation system helps people find what they need faster. Start with a receipt table and measure the average receipt.

## More on this topic

- [Units per transaction (UPT): how to calculate it from the till](/en/blog/units-per-transaction-upt/)
- [Cohort analysis: a customer retention table in Google Sheets](/en/blog/cohort-analysis/)
- [What a CRM is and which one suits a small business](/en/blog/crm-for-small-business/)
