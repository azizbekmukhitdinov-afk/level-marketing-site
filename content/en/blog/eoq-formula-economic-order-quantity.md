---
title: EOQ formula: economic order quantity with an example
description: The EOQ formula finds the order size that minimises ordering and holding costs. Variables, a worked example in soums, spreadsheet steps and limitations.
date: 2026-12-27
slug: eoq-formula-economic-order-quantity
type: article
tags: EOQ, order quantity, inventory, purchasing
key: eoq-formulasi-optimal-buyurtma-miqdori
rubric: biznes
cohort: biz3
---

The EOQ formula (economic order quantity) finds the order size at which the sum of ordering and holding costs is lowest: EOQ = √(2 × D × S ÷ H). D is annual demand, S is the fixed cost of one order and H is the cost of holding one unit for a year. The approach goes back to Ford W. Harris in 1913 and is also called the Wilson formula.

## What the variables mean

All values must refer to the same period, or the result will be distorted.

| Symbol | Meaning | Where to get it |
|---|---|---|
| D | annual demand in units | 12 months of issues from your sales log |
| S | cost of one order | delivery, paperwork, receiving work |
| H | holding cost per unit per year | share of rent, damage, insurance, cost of tied-up money |

The price of the goods is not part of S. H is often estimated as a percentage of the purchase price; derive that percentage from your own costs rather than copying someone else's.

## Worked example in soums

Illustrative example. A shop sells 3,600 lamps a year. Each order, with delivery and receiving, costs 200,000 soums, and holding one lamp for a year costs 4,000 soums.

1. 2 × 3,600 × 200,000 = 1,440,000,000.
2. 1,440,000,000 ÷ 4,000 = 360,000.
3. √360,000 = 600 units.

That means 3,600 ÷ 600 = 6 orders a year, about one every two months. Ordering costs are 6 × 200,000 = 1,200,000 soums. Average stock is 600 ÷ 2 = 300 units and holding costs are 300 × 4,000 = 1,200,000 soums. The two totals matching shows the calculation is right.

## Comparing other order sizes

The table shows why 600 is the best.

| Order size | Orders a year | Ordering cost | Holding cost | Total |
|---|---|---|---|---|
| 300 | 12 | 2,400,000 | 600,000 | 3,000,000 |
| 600 | 6 | 1,200,000 | 1,200,000 | 2,400,000 |
| 900 | 4 | 800,000 | 1,800,000 | 2,600,000 |
| 1,200 | 3 | 600,000 | 2,400,000 | 3,000,000 |

The curve is flat near the minimum. Ordering 900 costs only 200,000 soums more, so you can round to pack or truck capacity.

## In Excel or Google Sheets

Enter D in B1, S in B2, H in B3 and in B4 type `=SQRT(2*B1*B2/B3)`. Orders per year: `=B1/B4`. Total cost: `=B1/B4*B2+B4/2*B3`.

## From Level Marketing's experience: advertising shifts demand

Level Marketing has worked in Tashkent for 3 years, with more than 25 specialists, over 200 projects and more than $700,000 of ad budgets managed. EOQ assumes steady demand, while an ad campaign can change it within weeks. We advise sharing the promotion plan with your buyer early and calculating D separately for campaign months.

In electronics and tool stores, the average lead-form lead in our ad accounts costs $0.39, and with instalment offers it ranges from $0.16 to $0.47. When cheap leads flow in, raise the reorder point for a while. A lead is not a sale, so take the conversion share from your own records.

A public example from electronics is the [iComfort case](/en/blog/case-icomfort/). To align ads with stock, [request a free audit](/en/request/).

## Reorder point: when to order

EOQ answers how much; the reorder point answers when: daily demand × delivery time in days plus safety stock. If demand in our example is about 10 units a day, delivery takes 12 days and safety stock is 50 units, you order 600 when stock drops to 170. Types of stock are explained in our article on [inventory planning](/en/blog/inventory-planning/).

## When the formula does not work

- With strong seasonality, an annual average misleads.
- If the supplier gives volume discounts, compare the full cost at each price break separately.
- For perishable goods, shelf life caps the batch.
- If cash or space is short, the calculated number may not fit.
- For imports, account for minimum order quantities and customs costs.

The most common mistake is mixing annual demand with monthly holding cost. The second is adding the price of goods to S, which inflates the batch without reason.

## Preparing the data first

The formula is only as good as its inputs. For D, take 12 months of issues and mark days when the item was out of stock: zero sales then do not mean zero demand. To find S, list all the work behind one order: asking for a price, paying, delivery, unloading and counting. Staff time costs money too. In H, include the share of rent the item occupies, insurance, expected spoilage and the cost of money tied up in stock.

## Choosing when there is a volume discount

Suppose a lamp costs 30,000 soums and the supplier gives 2% off from 900 units (illustrative example).

| Option | Annual purchases | Ordering and holding | Total |
|---|---|---|---|
| 600 units, no discount | 108,000,000 | 2,400,000 | 110,400,000 |
| 900 units, 2% discount | 105,840,000 | 2,600,000 | 108,440,000 |

Here the larger batch saves 1,960,000 soums a year, so 900 units wins. It needs extra cash and space, so check those separately. You can monitor how fast the batch moves with [inventory turnover](/en/blog/how-to-calculate-inventory-turnover/).

## Questions and answers

### Is EOQ the same as the Wilson formula?

Yes, in practice both names refer to this square root formula.

### What if there are volume discounts?

For each option add the annual purchase amount, ordering cost and holding cost, then pick the lowest total.

### Is it useful for a small shop?

It helps with your few fastest-moving items. A simple minimum stock rule is enough for the rest.

## Conclusion

EOQ lets you plan purchases by calculation instead of guesswork. Take D, S and H from your own records, round the result to pack size and recalculate at least once a year.

## More on this topic

- [Inventory planning: reorder point, safety stock and lead time](/en/blog/inventory-planning/)
- [How to calculate inventory turnover: formulas and example](/en/blog/how-to-calculate-inventory-turnover/)
- [What is inventory accounting? Methods, formula, template](/en/blog/what-is-inventory-accounting/)
