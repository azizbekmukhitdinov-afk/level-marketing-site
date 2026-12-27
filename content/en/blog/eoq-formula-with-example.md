---
title: EOQ formula with a worked example in soums
description: EOQ formula with example: calculate the optimal order quantity in soums, reorder point, volume discount check and common mistakes.
date: 2026-12-27
slug: eoq-formula-with-example
type: article
tags: EOQ, order quantity, inventory, logistics formula
key: buyurtma-partiyasi-optimal-hajmi-eoq-formulasi
rubric: sotuv
cohort: biz3
---

The economic order quantity (EOQ) is the batch size at which the combined cost of placing orders and holding stock is lowest. The formula is EOQ = √(2 × D × S / H), where D is annual demand, S the cost per order and H the cost of holding one unit for a year.

## Symbols in the EOQ formula

| Symbol | Meaning | Unit |
|---|---|---|
| D | Annual demand | units |
| S | Cost of placing and receiving one order, independent of size | soums |
| H | Cost of holding one unit for a year | soums |

H is often taken as a percentage of unit price: rent, insurance, damage and the cost of money tied up. All values must share one period and unit.

## EOQ formula with example

Illustrative example: annual demand 2,400 units, order cost 150,000 soums, unit price 40,000 soums and holding cost 20% of price, so H = 8,000 soums.

1. 2 × 2,400 × 150,000 = 720,000,000.
2. 720,000,000 / 8,000 = 90,000.
3. √90,000 = 300 units.

So order 300 units each time, or 2,400 / 300 = 8 orders a year.

## Why 300

Order cost = D / Q × S and holding cost = Q / 2 × H.

| Batch Q | Ordering, soums | Holding, soums | Total, soums |
|---|---|---|---|
| 100 | 3,600,000 | 400,000 | 4,000,000 |
| 200 | 1,800,000 | 800,000 | 2,600,000 |
| 300 | 1,200,000 | 1,200,000 | 2,400,000 |
| 400 | 900,000 | 1,600,000 | 2,500,000 |
| 600 | 600,000 | 2,400,000 | 3,000,000 |

The minimum is at 300, where the two costs are equal. The curve is flat nearby, so you may round to carton or truck size.

## Reorder point

EOQ answers how much; the reorder point answers when: daily demand × lead time + safety stock. With 300 working days that is 8 a day; with a 20-day lead time and 50 units of safety stock, 8 × 20 + 50 = 210. Order 300 when stock falls to 210. See [What is safety stock: formula and worked calculation](/en/blog/what-is-safety-stock/).

## Volume discount check

Suppose the supplier gives 3% off from 600 units. Annual purchases are 2,400 × 40,000 = 96,000,000 soums, so the discount saves 2,880,000. At 38,800 H = 7,760; holding for 600 is 2,328,000 and ordering 600,000, total 2,928,000. That is 528,000 more than EOQ, but the net gain is 2,880,000 − 528,000 = 2,352,000 soums. Take it if cash and space allow.

## From Level Marketing's experience: where the demand figure comes from

Level Marketing is a three-year-old marketing agency in Tashkent with over 600,000 dollars of ad budgets managed. Across our ad accounts the average lead for electronics and tool shops costs 0.39 dollars, ranging from 0.16 to 0.47 with instalments. That is the price of an enquiry, not of a sale.

D usually comes from last year's sales, but advertising changes demand. Before a promotion or new campaign, recalculate with planned sales and keep the first batch modest. Our six-step process compares plan with actual results, a habit that helps stock too. See the [iComfort case](/en/blog/case-icomfort/). To review ad and stock plans together, [request a free audit](/en/request/).

## Assumptions and mistakes

EOQ assumes steady demand, stable lead time and a fixed price. For seasonal goods, calculate by season. Typical mistakes are mixing monthly demand with annual holding cost, putting product price into S, leaving money tied up out of H, ignoring shelf life and ignoring the supplier's minimum order. If the result would sit longer than shelf life, cut it.

In Google Sheets, with D in A2, S in B2 and H in C2: `=SQRT(2*A2*B2/C2)`. Track turnover with [How to calculate inventory turnover: formulas and example](/en/blog/how-to-calculate-inventory-turnover/).

## Finding S and H in your own business

To estimate S, take a few recent orders and add the fixed cost of each: manager hours, paperwork and payment fees, the part of transport that does not grow with size and receiving time. Product price stays out.

For H, add a year of holding costs, including your share of rent, insurance, damage and the cost of tied-up money, and divide by average stock value. EOQ sits under a square root, so small errors matter little: doubling S to 300,000 raises EOQ from 300 to about 424, and doubling H to 16,000 lowers it to about 212.

With several products, calculate the fastest 10 to 20 first and record D, S, H, EOQ, reorder point and calculation date in one table.

## Questions and answers

### Does a small shop need EOQ?
Yes if it reorders the same goods regularly.

### What if the supplier's minimum exceeds EOQ?
Take the minimum and work out the extra holding cost, or find another supplier.

### What goes into S?
Ordering time, the fixed part of delivery and receiving costs.

### How often to recalculate?
When demand, price or delivery cost changes noticeably.

## Conclusion

EOQ balances ordering against holding. Use it with a reorder point and safety stock, and compare results with real balances.

## More on this topic

- [What is safety stock: formula and worked calculation](/en/blog/what-is-safety-stock/)
- [Inventory planning: reorder point, safety stock and lead time](/en/blog/inventory-planning/)
- [How to calculate inventory turnover: formulas and example](/en/blog/how-to-calculate-inventory-turnover/)
