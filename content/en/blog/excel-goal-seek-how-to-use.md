---
title: Excel Goal Seek: how to use it with real examples
description: Excel Goal Seek, how to use it: find the input that gives the result you need, with profit target and break-even examples, a loan case and typical errors.
date: 2026-12-27
slug: excel-goal-seek-how-to-use
type: article
tags: Excel, Goal Seek, break-even, calculations
key: excel-goal-seek-maqsadli-qiymat-topish
rubric: biznes
cohort: biz3
---

Excel Goal Seek, how to use it in short: it finds the value of one input cell that makes a formula return the result you want. Open it on the Data tab with What-If Analysis > Goal Seek, enter the formula cell, the target value and the cell to change, and Excel finds the number.

## When to use Goal Seek

Normally you calculate forwards: enter quantity and get profit. Here you go backwards: state the profit and let Excel find the quantity. Typical questions:

- how many units to sell for 10 million soums of profit;
- at what volume or price the business breaks even;
- how large a loan the monthly payment allows;
- how much to sell in the remaining months to hit the plan.

## Step by step: a profit target

An illustrative small producer.

| | A | B |
|---|---|---|
| 1 | Selling price, soums | 50000 |
| 2 | Variable cost per unit | 30000 |
| 3 | Units sold | 500 |
| 4 | Fixed costs per month | 20000000 |
| 5 | Profit | =B3*(B1-B2)-B4 |

B5 is now 500 × 20,000 − 20,000,000 = −10,000,000 soums, a loss.

1. Data > What-If Analysis > Goal Seek.
2. Set cell: B5.
3. To value: 10000000.
4. By changing cell: B3.
5. Click OK. Excel finds B3 = **1500**.

Check: 1500 × 20,000 − 20,000,000 = 10,000,000. The tool is described on [Microsoft's page](https://support.microsoft.com/en-us/excel/use-goal-seek-to-find-the-result-you-want-by-adjusting-an-input-value).

## Break-even volume and price

A target of 0 gives the break-even volume of 1,000 units, which you can check as 20,000,000 ÷ (50,000 − 30,000).

If volume is fixed at, say, 800 units, change B1 instead. The break-even price is 30,000 + 20,000,000 ÷ 800 = 55,000 soums. Whether the market accepts it is a separate question, since the formula knows nothing about demand.

## From Level Marketing's experience: from target to budget

Level Marketing is a 3-year-old marketing agency in Tashkent with more than 200 projects. An ad plan can also be worked from the goal: the sales needed, the share of leads that buy and the lead cost give the budget.

In our accounts the average lead in clinics and medicine costs $0.49, but it ranges from $0.15 to $3 depending on the service. So we advise against plugging an average into Goal Seek: take price and conversion from a small test of your own service and calculate the worst case too. A cheap enquiry does not guarantee a sale.

To check your advertising calculation together, [request a free audit](/en/request/).

One more tip: keep each assumption, such as lead cost, conversion to sale and average bill, in its own cell with its source noted. When real data arrives you only update those cells and recalculate the plan.

## A loan example

B1 is the loan amount, B2 the annual rate, B3 the months and B4 the payment: =PMT(B2/12, B3, -B1). Set cell B4 to 3000000 by changing B1. At an illustrative 24% over 24 months, a 3,000,000 soum payment supports about 56,700,000. Check real terms, fees and insurance with the bank.

## Limits and errors

Goal Seek changes only one cell. With several variables or constraints use [Solver](/en/blog/excel-solver-example-for-business/).

Typical mistakes:

- no formula in the target cell;
- a formula in the cell being changed;
- the changed cell not linked to the formula, so no solution;
- a fractional answer such as 1,333.3 units, which you round up;
- OK in the result window replaces the original value; press Cancel to keep the old one.

If a formula has several solutions, Goal Seek finds the one near the starting value, so enter a sensible number first.

## Compare several targets

| Target profit | Units needed |
|---|---|
| 0 | 1000 |
| 5,000,000 | 1250 |
| 10,000,000 | 1500 |
| 20,000,000 | 2000 |

Each extra 5,000,000 soums needs 250 units because each leaves 20,000. Then ask whether production and sales can handle the volume.

## Hitting a plan: what to sell in the remaining months

Say the yearly target is 600,000,000 soums and 420,000,000 has been sold in nine months. B1 holds the achieved sum, B2 average sales for the remaining months, B3 the number of months (3) and B4 the formula =B1+B2*B3. Set cell B4 to 600000000 by changing B2. The result is 60,000,000 a month.

Compare it with the average so far, 420 ÷ 9 ≈ 46.7 million: the pace must rise by about 29%. Goal Seek gives only the arithmetic, not the way to grow; plan extra leads, bill size or repeat purchases separately.

## Laying out the sheet

Keep inputs, calculations and results in separate blocks and colour the input cells so it is clear which one may be changed. Save a copy first, since OK replaces the original number. If the answer is unrealistic, such as a negative quantity, check the formula. When price is below variable cost no volume gives a profit, so review price and cost first.

## Questions and answers

### Where is Goal Seek?

On the Data tab under What-If Analysis.

### Is it in Google Sheets?

Yes, as Google's Goal Seek add-on: once installed it opens from the Extensions menu and is available only in English ([Google help](https://support.google.com/docs/answer/9506732)).

### Can the answer be approximate?

Yes. It is found by iteration, so tiny fractional differences are possible.

## Conclusion

Build the formula, set the target and one variable and check by hand. For marketing calculations there is a [free audit](/en/request/).

## More on this topic

- [Excel Solver example for business: production plan](/en/blog/excel-solver-example-for-business/)
- [Absolute vs relative references in Excel: $ and F4](/en/blog/absolute-vs-relative-references-in-excel/)
- [Weighted average in Excel: formula and examples](/en/blog/weighted-average-in-excel/)
