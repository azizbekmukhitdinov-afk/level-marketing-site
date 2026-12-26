---
title: What is safety stock: formula and worked calculation
description: What is safety stock, the formulas using demand and delivery swings, an example in soums, the reorder point and the mistakes to avoid.
date: 2026-12-26
slug: what-is-safety-stock
type: article
tags: safety stock, warehouse, reorder point, demand
key: xavfsizlik-zaxirasi-nima
rubric: biznes
cohort: biz2
---
What is safety stock: it is extra inventory held so you do not run out if demand is higher than expected or a delivery is late. In simple form: (maximum daily sales × longest delivery time) − (average daily sales × average delivery time). It is part of the reorder point.

## Why you need it

Without it a popular item runs out and the customer goes elsewhere. With too much, money sits on the shelf and some goods age. The aim is a sensible line between the two.

## Simple formula and example

Illustrative example, packaged tea:

| Measure | Value |
|---|---|
| Average daily sales | 20 units |
| Maximum daily sales | 30 units |
| Average delivery time | 7 days |
| Longest delivery time | 10 days |
| Cost per unit | 25,000 soums |

Safety stock = 30 × 10 − 20 × 7 = 300 − 140 = **160 units**, or 4,000,000 soums.

Reorder point = average demand × lead time + safety stock = 20 × 7 + 160 = **300 units**. Reorder when stock falls to 300.

## The statistical formula

With enough data, a more precise version is:

**SS = z × σ_demand × √L**

z is the service level factor, σ the standard deviation of daily demand and L the lead time in days. It suits a stable lead time and roughly normal demand.

| Service level | z |
|---|---|
| 90% | 1.28 |
| 95% | 1.65 |
| 98% | 2.05 |
| 99% | 2.33 |

With σ = 5 and L = 7 days at 95%, SS = 1.65 × 5 × 2.65 ≈ 22 units. The gap with the simple method is large: that one assumes the worst cases coincide, while this one uses probability. If lead time also varies, this formula is not enough.

## Which method to choose

| Situation | Method |
|---|---|
| Little data, important item | Simple formula |
| 3–6 months of daily sales | Statistical formula |
| Unstable lead time, imports | Include both swings or raise stock by hand |
| Cheap item that can be overstocked | A rule of a few days' sales |

Check demand stability with [What is XYZ analysis: formula and Excel calculation](/en/blog/what-is-xyz-analysis/).

## Service level and money

Moving from 95% to 99% raises stock noticeably: z goes from 1.65 to 2.33, roughly 40% more. Reserve high levels for the most important and profitable items.

## From Level Marketing's experience: check stock before advertising

We are a marketing agency in Tashkent, 3 years old, and have managed more than $600,000 of Meta ad budgets. When ads work, demand can jump beyond its normal swings, so usual safety stock is not enough during a promotion.

In electronics and tools stores our accounts show an average cost per lead of $0.39, so enquiries are cheap and quick. That is the cost of an enquiry, not a sale. Before launching, calculate how many days of sales your stock covers, get the delivery time from the supplier in writing and name someone who pauses ads when stock runs out. We can review your ad plan in a [free audit](/en/request/).

The check takes half an hour and saves wasted budget.

## Putting it to work

1. List important products.
2. Record daily sales and delivery times for at least three months.
3. Choose a formula and set a stock threshold.
4. Add a spreadsheet condition that flags the threshold.
5. Recalculate quarterly, and at once when the supplier changes.

In Excel: `=1.65*STDEV.S(B2:B91)*SQRT(7)` for the statistical method and `=AVERAGE(B2:B91)*7+H2` for the reorder point.

## Common mistakes

Counting out-of-stock days as zero sales; recording the promised rather than the actual delivery time; ignoring holidays and promotions; giving every item the same buffer. Log the real days for each delivery and a true figure will emerge within months.

## Imported goods

Lead time has several stages: production, shipping, border and customs, warehouse receipt, and each can stretch. Record actual days for recent orders. Illustrative example: average 30 days, longest 45, daily sales 10, maximum 14, so 14 × 45 − 10 × 30 = 330 units. That is real money, so apply it only to key items or find a backup supplier.

## Reducing the buffer

Agree delivery times in writing, order more often in smaller lots, add a second supplier, tell the warehouse about promotions early and update stock daily. Name one person who checks items below the threshold each week.

## Is the buffer enough?

Watch two figures monthly: days out of stock, which rise when the threshold is too low, and months in which the buffer was never touched, which suggest too much. Reduce gradually, by ten to twenty percent, and check after the next delivery.

## Where to start recording

With no data yet, open a simple sheet: date, product, units sold, stock left, order date and arrival date. A month gives a first estimate and three months a far more reliable one. Fill it in at the end of each shift and begin with your five most important items.

## Start small

Try the calculation on your single most important item first. Once the threshold works and orders arrive in time, extend it to the rest, so data mistakes stay cheap.

## Review note

Record the chosen level, the reason for it and the next review date beside the figure.

## Questions and answers

### How is safety stock different from the reorder point?
Safety stock is the buffer; the reorder point is demand during lead time plus that buffer.

### What if I dip into it often?
The threshold is too low or lead time has grown, so recalculate.

### Does a small shop need a formula?
The simple one is a good start.

### What about seasonal goods?
Calculate separately before the season and reduce afterwards.

## Conclusion

Safety stock is the price of peace of mind. Record demand and lead times, pick a formula and judge the result in money.

## More on this topic
- [Inventory planning: reorder point, safety stock and lead time](/en/blog/inventory-planning/)
- [What is XYZ analysis: formula and Excel calculation](/en/blog/what-is-xyz-analysis/)
- [What is stock balance: formula and stock count](/en/blog/what-is-stock-balance/)
