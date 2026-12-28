---
title: What is XYZ analysis: formula and Excel calculation
description: What is XYZ analysis, the coefficient of variation formula, groups X, Y and Z, a worked Excel example and a decision table combined with ABC.
date: 2026-12-26
slug: what-is-xyz-analysis
type: article
tags: XYZ analysis, assortment, demand, inventory
key: xyz-tahlil-nima
rubric: biznes
cohort: biz2
---
What is XYZ analysis: it is a way of sorting products into three groups by how stable their demand is. X sells steadily and is easy to forecast, Y swings noticeably and Z is erratic. You take sales of each product by period and calculate the coefficient of variation.

## Why use it

You cannot order everything the same way. A steady item can be bought often with little stock, while a random one bought in bulk freezes money on the shelf. XYZ shows which ordering rule each product needs.

## The formula

Coefficient of variation:

**CV = σ ÷ x̄ × 100%**

Here x̄ is average sales per period and σ the standard deviation. The smaller the CV, the steadier the demand. Common boundaries:

| Group | CV | Meaning |
|---|---|---|
| X | up to 10% | Stable demand |
| Y | 10–25% | Moderate swings, season or promotions |
| Z | above 25% | Irregular, hard to forecast |

These are not laws: adjust them to your field, then keep them fixed.

## Worked example

Illustrative monthly sales in units:

| Product | 1 | 2 | 3 | 4 | 5 | 6 | Mean | CV | Group |
|---|---|---|---|---|---|---|---|---|---|
| Bread | 300 | 310 | 290 | 305 | 295 | 300 | 300 | ≈ 2% | X |
| Juice | 80 | 100 | 120 | 110 | 90 | 100 | 100 | ≈ 13% | Y |
| Cake decorations | 5 | 40 | 0 | 25 | 2 | 30 | 17 | ≈ 90% | Z |

The figures are chosen to explain the method; CV uses the population standard deviation.

## In Excel

1. Put at least 6, ideally 12, periods of sales on each product's row.
2. Mean: `=AVERAGE(B2:G2)`.
3. Deviation: `=STDEV.P(B2:G2)`.
4. CV: `=STDEV.P(B2:G2)/AVERAGE(B2:G2)` in percent format.
5. Group: `=IF(I2<=0.1,"X",IF(I2<=0.25,"Y","Z"))`.

Do not count months when the product was out of stock as zero: that was missing stock, not missing demand.

## ABC and XYZ together

ABC sorts by share of revenue, XYZ by stability. Together they give 9 cells. See [ABC analysis: a 10-product example with Sheets formulas](/en/blog/abc-analysis/) for ABC.

| Cell | Decision |
|---|---|
| AX | Constant stock, automatic reorder |
| AY | More safety stock, watch the season |
| AZ | Order on demand or cautious stock |
| BX, BY | Periodic ordering |
| CX | Simple rule, little attention |
| CZ | Consider dropping it |

For stock levels, see [What is safety stock: formula and worked calculation](/en/blog/what-is-safety-stock/).

## From Level Marketing's experience: ads move demand too

We are a marketing agency in Tashkent with more than 25 specialists and more than 200 projects. XYZ analysis often forgets that ads and promotions push sales up, so a product that is really X can look like Y or Z.

So mark promotion months and calculate both with and without them. Across our Meta ad accounts the average cost per lead is $4.39 in furniture and interiors and $0.39 in electronics stores; this is the cost of an enquiry, not a sale, and budget planning should allow for natural swings in demand. We can discuss how ads and assortment connect in a [free audit](/en/request/).

A shared promotion calendar for marketing and warehouse staff makes the calculation far cleaner.

## Checklist before decisions

- [ ] At least 6 periods of data.
- [ ] Out-of-stock periods marked.
- [ ] New products kept separate.
- [ ] Promotions and holidays noted.
- [ ] An ordering rule written for each group.
- [ ] A recalculation date set.

## Limits

XYZ says nothing about profit, so read it with ABC or margin. A strongly seasonal product may land in Z although its demand is predictable; comparing with the same period last year helps more. A new product has no history, so give it no group.

## Preparing the data

Merge items recorded under two names, subtract returns and mark one-off bulk orders. Choose the period by sales speed, a week for daily items and a month for slow ones, and do not compare groups calculated on different periods.

## Acting on the result

Set a reorder threshold for X, find the cause of swings in Y and decide item by item for Z. After a month check whether stockouts and stale stock have fallen.

## A shop example

Illustrative case: a grocery owner reviews 40 items, orders bread and milk daily in small lots, raises seasonal drinks before hot months and takes rare holiday decorations only against advance orders, noting a date and an owner beside each decision.

## Mistakes that distort the groups

Three habits spoil the result. Taking too few periods makes one unusual month look like a pattern. Including a launch or a closing-down sale turns a normal item erratic. Changing the boundaries every time makes quarters impossible to compare. Keep a note beside the table explaining every excluded period, so the next person calculates the same way and the decisions stay comparable.

## Explaining it to the team

Tell sellers and warehouse staff in plain words: X should always be in stock, Y needs watching by season, Z is ordered on request. Put the letter on the shelf label or product card. Each quarter show which items changed group and why, so people start noticing shifts in demand before the report does.

## The next round

Put the date in the calendar and keep the old table. Comparing two periods side by side shows which products are becoming less stable, which deserve a closer look and where an ordering rule should be changed.

## Questions and answers

### How often should XYZ analysis be run?
Quarterly or before a season works well.

### How many periods are needed?
At least 6, better 12.

### Can the boundaries differ?
Yes, by industry, but keep them constant afterwards.

### Is it useful for a small shop?
Yes, especially with little money and many products.

## Conclusion

XYZ turns the reliability of demand into a number. Gather sales, calculate the CV and write an ordering rule for each group.

## More on this topic
- [ABC analysis: a 10-product example with Sheets formulas](/en/blog/abc-analysis/)
- [What is safety stock: formula and worked calculation](/en/blog/what-is-safety-stock/)
- [SKU and assortment management: ABC/XYZ analysis and dead stock](/en/blog/sku-assortment-management/)
