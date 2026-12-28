---
title: How to calculate repeat purchase rate: formula
description: How to calculate repeat purchase rate: the formula, working from an order list, Google Sheets formulas, an example in soums, picking a period and growing it.
date: 2026-12-27
slug: how-to-calculate-repeat-purchase-rate
type: article
tags: repeat purchase rate, sales metrics, Google Sheets, customers
key: takroriy-xaridlar-ulushini-hisoblash
rubric: sotuv
cohort: biz3
---

Repeat purchase rate is the share of buyers who purchased two or more times within a chosen period. The formula is customers with two or more purchases ÷ all customers × 100. If 150 of 600 buyers came back, the rate is 25%.

## The formula and three similar measures

This metric counts people, not orders. Do not confuse it with its neighbours.

| Measure | Formula | Example (600 buyers, 840 orders, 150 returned) |
|---|---|---|
| Repeat purchase rate | returning ÷ all buyers | 150 ÷ 600 = 25% |
| Repeat order share | (orders − buyers) ÷ orders | 240 ÷ 840 ≈ 28.6% |
| Purchase frequency | orders ÷ buyers | 840 ÷ 600 = 1.4 |

In the second row only each customer's first order counts as first and all others as repeats. State in the report which measure you use.

## Calculating from an order list

You need a field that identifies the customer (phone) and the order date. With date in column A, phone in B and amount in C in Google Sheets:

1. Unify phone numbers, all with +998 and no spaces, or one person becomes two.
2. In E2 enter =UNIQUE(B2:B) to list unique numbers.
3. In F2 enter =IF(E2="","",COUNTIF(B:B,E2)) and drag down for purchases per person.
4. Rate: =COUNTIF(F2:F,">1")/COUNT(F2:F).

If your sheet's locale separates arguments with a semicolon, use it instead of commas. For one month only, move that month's rows to a separate tab first.

## Choosing the period

The period should be longer than the usual gap between purchases, or the rate looks too low.

| Niche (sample) | Usual gap (check your own data) | Suggested period |
|---|---|---|
| Water delivery | a few weeks | 3 months |
| Pharmacy, cosmetics | 1–3 months | 6 months |
| Clothing | seasonal | 12 months |
| Furniture | several years | over 12 months, accessories separately |

The gaps are assumptions: count the days between first and second purchase in your own orders.

## What it means in money: an illustrative example

Say the average receipt is 200,000 soums and there are 600 buyers a month. If the rate rises from 25% to 30%, 30 more people buy again: 30 × 200,000 = 6,000,000 soums of extra revenue, before discounts and messaging costs. For long-term customer value see [repeat sales and LTV](/en/blog/repeat-sales-and-ltv/).

## From Level Marketing's experience: a new enquiry has a price

Level Marketing is a marketing agency in Tashkent; more than $700,000 of advertising budget has gone through our Meta ad accounts. In that lead-form advertising the average lead cost is $1.59 in education, $0.49 in clinics and medicine and $4.39 in furniture and interiors. These are lead costs, not sales: an actual buyer costs more.

So before raising the ad budget, find out how many of your buyers come back. Our CRM has an AI assistant that checks the quality of sales calls and reminds the team about leads with no call; to begin with, a "last contact date" column in an ordinary sheet will do. We can go through your figures in a [free audit](/en/request/).

Three steps are enough to start: tidy up how phone numbers are recorded at the till, calculate the rate at month end and ask a few buyers who did not return why. Their answers also help with ad copy and product choice.

## How to get more repeat purchases

Test one action at a time and measure it with the same formula.

- A helpful message after the sale about using the product.
- A reminder near the end of supply for water, medicine or cosmetics.
- A specific offer for the next purchase, such as a complementary item.
- Fast problem solving: an unanswered complaint lowers the chance of return.

If you send promotional SMS, note the [new rules](/en/blog/sms-advertising-rules-uzbekistan/): consent is required and sending hours are limited.

## The gap between first and second purchase

The rate tells you how many came back but not when, and timing decides when to send a reminder. For each returning customer subtract the first date from the second and take the median: one very long break distorts an average but barely moves the median.

| Customer (illustrative) | First | Second | Gap |
|---|---|---|---|
| 1 | 3 September | 24 September | 21 days |
| 2 | 5 September | 3 October | 28 days |
| 3 | 8 September | 7 December | 90 days |

The average is over 46 days while the median is 28. Try reminding a few days before the median, around day 24 or 25, and compare a reminded group with one left alone.

## Splitting into groups

A single percentage mixes new and old customers. Group buyers by the month of first purchase and see what share of each group returned within three months. If newer groups do worse, look at that month's offer, discount or service.

## Questions and answers

### Is a second purchase on the same day a return?

Set a rule. Same-day orders are often merged into one visit.

### Is this the same as retention rate?

No. Retention measures how much of the starting base you kept; this measures how many of the period's buyers bought again.

### How do I identify cash customers?

Ask for a phone number at the till and say honestly why. Those who decline are not counted.

### What if the rate is low?

First check the period is long enough, then look at the gap between first and second purchase.

## Who looks at the result

Do not let the figure sit in one person's sheet. Once a month the seller, the administrator and the owner should look at it together, pick one action and write it next to the number.

## Conclusion

A clean phone list and order dates are enough. Match the period to the product cycle, calculate monthly with the same rule and judge every action by this number.

## More on this topic

- [Repeat sales and LTV: more revenue from existing customers](/en/blog/repeat-sales-and-ltv/)
- [Cohort analysis: a customer retention table in Google Sheets](/en/blog/cohort-analysis/)
- [Customer database sheet template: columns and status](/en/blog/customer-database-sheet-template/)
