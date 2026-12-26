---
title: Weighted average in Excel: formula and examples
description: Weighted average in Excel with SUMPRODUCT: unit cost and scoring examples, the Google Sheets function, differences from a simple average and typical errors.
date: 2026-12-27
slug: weighted-average-in-excel
type: article
tags: weighted average, SUMPRODUCT, Excel, calculations
key: ortacha-tortilgan-qiymat-hisoblash
rubric: biznes
cohort: biz3
---

To calculate a weighted average in Excel, multiply each value by its weight (quantity, share or importance), add the products and divide by the sum of weights: =SUMPRODUCT(B2:B4,C2:C4)/SUM(C2:C4). Unlike a simple average, larger volumes pull the result towards themselves.

## The weighted average formula

**X = (x₁ × w₁ + x₂ × w₂ + … + xₙ × wₙ) ÷ (w₁ + w₂ + … + wₙ)**

x is the value (price, score, percentage) and w the weight (units, soums, hours, importance). If weights are percentages adding to 100%, the denominator is one and you just add the products.

## Example: average unit cost

A shop bought one product in three batches at different prices. Figures are illustrative.

| | A | B | C |
|---|---|---|---|
| 1 | Batch | Price, soums | Units |
| 2 | 1 | 20,000 | 100 |
| 3 | 2 | 23,000 | 300 |
| 4 | 3 | 26,000 | 50 |

Products: 2,000,000 + 6,900,000 + 1,300,000 = 10,200,000. Units: 450. Weighted average price: 10,200,000 ÷ 450 ≈ **22,667 soums**.

The simple average is 23,000 soums. The gap looks small, but over 450 units it is a 150,000 soum error.

## Excel and Google Sheets formulas

In Excel (see [Microsoft's SUMPRODUCT help](https://support.microsoft.com/en-us/excel/functions/sumproduct-function)):

=SUMPRODUCT(B2:B4,C2:C4)/SUM(C2:C4)

Google Sheets also has a dedicated function:

=AVERAGE.WEIGHTED(B2:B4, C2:C4)

Values come first and weights second ([Google help](https://support.google.com/docs/answer/9084098)). Some regional settings use ; instead of the comma. Ranges must be the same size, otherwise SUMPRODUCT returns #VALUE!.

## From Level Marketing's experience: average lead cost

Level Marketing is a 3-year-old marketing agency in Tashkent trusted by more than 30 brands. Weighted averages appear daily in ad reports: the overall lead cost is not the simple average of campaigns but total spend divided by total leads.

In our accounts the average lead cost in education is $1.59 overall, $1.27 in Tashkent and $2.13 in the regions. A simple average of the two would give $1.70 because it ignores volume. These are costs per enquiry, not per sale. We advise listing spend and lead count for each campaign and deriving the total from the sums of those columns.

To check your report together, [request a free audit](/en/request/).

## Scoring with weights

With percentage weights no division is needed. An illustrative supplier choice:

| Criterion | Weight | Supplier A | Supplier B |
|---|---|---|---|
| Price | 40% | 9 | 7 |
| Quality | 35% | 6 | 9 |
| Delivery | 25% | 7 | 8 |

A: 0.4×9 + 0.35×6 + 0.25×7 = 7.45. B: 0.4×7 + 0.35×9 + 0.25×8 = 7.95. B wins although A is cheaper. Set the weights before scoring and do not adjust them to the outcome.

## Where it is used

- average stock cost (and how it differs from [FIFO](/en/blog/what-is-fifo/));
- average bill across branches;
- blended interest rate on loans;
- scoring staff or students;
- portfolio return.

Loan example: 100,000,000 soums at 24% and 300,000,000 at 20% give (100×24 + 300×20) ÷ 400 = 21%.

## Common mistakes

- forgetting weights and using AVERAGE;
- averaging percentages (margin, conversion) without volume;
- ranges of different lengths;
- blank cells in the weight column;
- percentage weights that do not total 100%.

Conversion example: one campaign got 50 leads from 1,000 visitors, another 20 from 100. The rates are 5% and 20% and their simple average 12.5%, but the true combined rate is 70 ÷ 1,100 ≈ 6.4%.

## A weighted average with a condition

To average only one category, put the condition inside SUMPRODUCT. With category in A, price in B and units in C:

| | A | B | C |
|---|---|---|---|
| 1 | Category | Price | Units |
| 2 | Tea | 30,000 | 40 |
| 3 | Coffee | 90,000 | 10 |
| 4 | Tea | 40,000 | 10 |

For tea: =SUMPRODUCT((A2:A4="Tea")*B2:B4*C2:C4)/SUMIF(A2:A4,"Tea",C2:C4). That is (30,000×40 + 40,000×10) ÷ 50 = 32,000 soums. Matching rows become 1 and others 0, so coffee is left out.

## Weighted margin

Percentages are where mistakes are most common. An illustrative shop has three products: 60,000,000 soums of revenue at 15% margin, 30,000,000 at 30% and 10,000,000 at 50%.

Overall margin is (60×15 + 30×30 + 10×50) ÷ 100 = 23%. The simple average, about 31.7%, makes the business look far more profitable. Decide on 23%.

## Checking the answer

A weighted average always lies between the smallest and largest value. If prices run from 20,000 to 26,000 and you get 30,000, a range or the denominator is wrong. Multiply the result by the total weight: you should get the total.

## Choosing the weight

The weight follows from the question. For an average price it is the quantity bought, for an average margin the revenue and for a scorecard the importance agreed in advance. A wrong weight gives a wrong answer even with the right formula.

## Questions and answers

### Must the weights add up to 1?

No. The formula divides by their sum, so any positive numbers work.

### How do you get a weighted average in a pivot table?

Add a product column (price × units), sum product and units in the pivot and divide.

### Why does it differ from the ordinary average?

The value with the larger weight pulls the result towards itself.

## Conclusion

Make value and weight columns, divide SUMPRODUCT by the sum of weights and check range sizes. For advertising calculations there is a [free audit](/en/request/).

## More on this topic

- [Absolute vs relative references in Excel: $ and F4](/en/blog/absolute-vs-relative-references-in-excel/)
- [How to calculate cost price: formula and 3 examples](/en/blog/how-to-calculate-cost-price/)
- [What is FIFO: the method, a worked example and LIFO](/en/blog/what-is-fifo/)
