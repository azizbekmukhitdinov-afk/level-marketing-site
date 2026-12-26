---
title: Break-Even Point Calculation in Excel: Formula and Table
description: Break-even point calculation in Excel: fixed and variable costs, the formula, a filled UZS example, Goal Seek for price, a sensitivity table and common errors.
date: 2026-12-27
slug: break-even-point-calculation-in-excel
type: article
tags: break-even, Excel, costs, business plan
key: zararsizlik-nuqtasini-excel-da-hisoblash
rubric: biznes
cohort: biz3
---

For a break-even point calculation in Excel, enter the price, the variable cost per unit and the monthly fixed cost in three cells, then use =B3/(B1-B2) to find how many units you must sell to make neither profit nor loss. Multiply that quantity by the price to get break-even revenue.

## The data you need

Three numbers. The price of one unit. The costs that grow with each sale: materials, packaging, delivery, sales commission, payment fees. And fixed costs paid even with no sales: rent, salaries, internet, software, depreciation. See [What are fixed and variable costs: difference and example](/en/blog/what-is-fixed-and-variable-costs/) for the split and [Break-even point: in units and money, plus your ad budget](/en/blog/break-even-point/) for the concept.

## The spreadsheet

An illustrative example: a small coffee point where a cup sells for UZS 20,000.

| Cell | Item | Value | Formula |
|---|---|---|---|
| B1 | Price | 20,000 | typed |
| B2 | Variable cost per cup | 8,000 | typed |
| B3 | Fixed cost per month | 24,000,000 | typed |
| B4 | Unit margin | 12,000 | =B1-B2 |
| B5 | Break-even units | 2,000 | =B3/B4 |
| B6 | Break-even revenue | 40,000,000 | =B5*B1 |
| B7 | Units per day (30 days) | 67 | =ROUNDUP(B5/30,0) |

Fewer than 2,000 cups a month, about 67 a day, means a loss. If the margin is zero or negative the formula is meaningless, so protect it: =IF(B4<=0,"Price too low",B3/B4). Use commas or semicolons according to your locale.

## Units for a target profit

If the owner wants UZS 12,000,000 profit: units = (fixed + target) ÷ margin = (24,000,000 + 12,000,000) ÷ 12,000 = 3,000. Type the target profit in B8 and use =(B3+B8)/B4.

## Working backwards with Goal Seek

What price is needed if you sell 1,500 cups? Put profit in B10 as =(B1-B2)*B9-B3, with B9 the quantity. Open Data → What-If Analysis → Goal Seek, set B10 to 0 by changing B1, and Excel returns 24,000. [Microsoft's Goal Seek page](https://support.microsoft.com/en-us/office/use-goal-seek-to-find-the-result-you-want-by-adjusting-an-input-value-320cb99e-f4a4-417f-b1c3-4f369d6e66c7) notes it changes one variable only.

## From Level Marketing's experience: count advertising as a cost

Level Marketing is a marketing agency in Tashkent with more than 25 specialists that has managed over $600,000 of Meta ad budgets. We advise showing advertising separately: add the fixed part to B3 and the part that grows with sales to B2.

If you know the cost of a lead, estimate ad cost per sale as lead cost divided by the share of leads that buy. Across our accounts the average lead costs $1.59 in education and $0.39 in electronics and tool stores; the conversion share must come from your own records. To review the calculation, request a [free audit](/en/request/).

Also give the minimum monthly ad budget its own line in B3 so you can see how much changing it moves the threshold.

## Sensitivity to price

| Price | Margin | Break-even units |
|---|---|---|
| 18,000 | 10,000 | 2,400 |
| 20,000 | 12,000 | 2,000 |
| 22,000 | 14,000 | 1,715 |

A 10% price cut raises the required volume by 20%. Before discounting, work through [How Discounts Affect Profit: Calculation and Table](/en/blog/how-discounts-affect-profit-calculation/).

## Several products

With different margins use a weighted average: =SUMPRODUCT(margin column, share column), with shares adding to 100%. When the sales mix changes, the break-even point moves, so update monthly.

## Common errors

Leaving out the owner's salary, forgetting taxes and fees, treating unsold stock as a variable cost of the month and charging a one-off equipment purchase to a single month.

## Margin of safety and rent changes

Measure how far above break-even you are: (planned sales − break-even) ÷ planned sales. With a plan of 2,800 cups it is (2,800 − 2,000) ÷ 2,800, about 29%, so sales can fall 29% before a loss. In Excel put the plan in B12 and =(B12-B5)/B12. If fixed costs rise from 24,000,000 to 30,000,000, break-even becomes 2,500 cups, so every 1,200,000 in a rent negotiation equals 100 cups a month. Update the sheet each month with real price and cost, keep old versions and investigate a rising variable cost: supplier price, waste or discounts.

## Making the sheet readable and testing it

Colour input cells, protect formulas, label each row with its unit and record the date and price source. Do not overwrite old calculations; add a sheet. Test the result by substituting it back: revenue 2,000 × 20,000 = 40,000,000, variable cost 16,000,000, less fixed 24,000,000 gives exactly zero. If it does not, a reference is wrong. Compare last month's actual cups with the threshold.

## Questions and answers

### Does a loan payment count as fixed cost?

Interest is a cost; principal belongs in the cash-flow plan, not the profit calculation.

### How often should I recalculate?

Immediately when price, rent or unit cost changes, otherwise monthly.

### What is a unit for a service business?

One order or one working hour, with its price and variable cost.

## Conclusion

Three numbers and one formula give the minimum sales level. Add a target profit and a sensitivity table and the decision rests on arithmetic.

## More on this topic

- [Break-even point: in units and money, plus your ad budget](/en/blog/break-even-point/)
- [What are fixed and variable costs: difference and example](/en/blog/what-is-fixed-and-variable-costs/)
- [How Discounts Affect Profit: Calculation and Table](/en/blog/how-discounts-affect-profit-calculation/)
