---
title: How to calculate growth rate in Excel: formulas
description: How to calculate growth rate in Excel: growth versus growth rate, chain and base comparisons, a ready table, division by zero and common mistakes.
date: 2026-12-27
slug: how-to-calculate-growth-rate-in-excel
type: article
tags: Excel, growth rate, percentages, formulas
key: excel-da-osish-foizini-hisoblash
rubric: biznes
cohort: biz3
---

To calculate growth rate in Excel, divide the new value by the old one and subtract one: =B3/B2-1 or =(B3-B2)/B2, then format the cell as a percentage. A change from 100 to 125 is +25%. Without subtracting, =B3/B2 shows 125%, the new value relative to the old.

## Growth index, growth rate and absolute change

| Measure | Formula | 100 → 125 |
|---|---|---|
| Index (new as % of old) | new ÷ old | 125% |
| Growth rate | (new − old) ÷ old | +25% |
| Absolute change | new − old | +25 units |

Name the column clearly, such as "Growth, %", so readers know which one it is.

## A ready table and formulas

Illustrative monthly revenue, months in column A and revenue in B.

| | A | B | C | D |
|---|---|---|---|---|
| 1 | Month | Revenue | vs previous | vs January |
| 2 | January | 40,000,000 | — | — |
| 3 | February | 46,000,000 | 15.0% | 15.0% |
| 4 | March | 43,700,000 | −5.0% | 9.25% |
| 5 | April | 52,440,000 | 20.0% | 31.1% |

Write the formulas from row 3 and drag them down:

- chain (against the previous month): =B3/B2-1
- base (against the first month): =B3/$B$2-1
- absolute difference: =B3-B2

The dollar signs lock $B$2; without them the starting cell shifts when dragged. See [absolute and relative references](/en/blog/absolute-vs-relative-references-in-excel/).

## Percentage format

The formula returns a fraction such as 0.15. The percent button on the Home tab shows it as 15%; do not multiply by 100 yourself or you will get 1500%. One decimal place keeps a report readable.

The argument separator depends on regional settings: a comma with English settings, often a semicolon elsewhere. If a formula errors, check that first.

## From Level Marketing's experience: growth in ad reports

Level Marketing is a 3-year-old marketing agency in Tashkent trusted by more than 30 brands. We present the monthly report in person at the client's office, with plan next to actual.

In such a table we advise separate columns for leads, calls and sales: if leads grow 20% and sales stay flat, the problem may sit after the advertising. In a lead cost column a fall is good, so read the sign correctly. When we reviewed our own ad videos we also set hook rate and hold rate next to lead cost: one percentage is not enough for a decision.

To go through your report together, [request a free audit](/en/request/).

One useful rule in reports: next to every percentage write which period it is measured against. "+15%" against last month and against the same month last year lead to different conclusions.

## Division by zero and negative bases

If the old value is empty or zero you get #DIV/0!. You can catch it:

=IFERROR(B3/B2-1, "—")

Do not hide every error blindly, because a wrong reference also turns into a dash.

With a negative base, such as moving from loss to profit, the percentage is meaningless. Show the absolute change instead: "from −10m to +5m".

## Average monthly growth

Adding percentages and dividing is wrong. Use the start and end:

=(B5/B2)^(1/3)-1

In the example 52.44 ÷ 40 = 1.311, so over three intervals average growth is about 9.4%. Over several years this is the [CAGR](/en/blog/cagr-formula-compound-annual-growth-rate/) formula.

## Conditional formatting and charts

Select the percentage column and use Conditional Formatting to show values below zero in red and above in green. Reverse the colours for lead cost. In a chart, plot revenue as columns and growth as a line on a secondary axis.

## Common mistakes

- writing =B2/B3-1 the wrong way round;
- multiplying by 100 and also applying percent format;
- not locking the base cell;
- comparing periods of different length (28 and 31 days);
- comparing an unfinished month with a full one.

## Year-on-year comparison

In a seasonal business comparing with the previous month misleads: December naturally beats November. Compare each month with the same month last year. With months in A, 2025 revenue in B and 2026 in C:

| | A | B | C | D |
|---|---|---|---|---|
| 1 | Month | 2025 | 2026 | Change |
| 2 | January | 32,000,000 | 40,000,000 | 25% |
| 3 | February | 40,000,000 | 46,000,000 | 15% |

D2 is =C2/B2-1. For year-to-date growth sum first: =SUM(C2:C3)/SUM(B2:B3)-1, here 86 ÷ 72 − 1 ≈ 19.4%. The average of monthly percentages (20%) is a different number because it ignores the size of each month.

## Plan achievement

Do not mix it with growth: achievement is =actual/plan and variance =actual/plan-1. With 46,000,000 actual and 50,000,000 planned, achievement is 92% and variance −8%.

## Checking the formula

Before trusting a result, work one row by hand, then apply it backwards: old value × (1 + percentage) should give the new value, for example 40,000,000 × 1.15 = 46,000,000.

## Beware of small bases

Growth from 2 to 6 reads as 200% although it is only four extra orders. With small numbers show absolute values next to the percentage. Three columns are enough for a manager: old value, new value and percentage change.

## Questions and answers

### Revenue went from 40 to 52 million. What is the growth?

52 ÷ 40 − 1 = 30%.

### What is a percentage point?

The difference between two percentages: conversion from 4% to 5% is up 1 point, or 25% in relative terms.

### Do the formulas work in Google Sheets?

Yes, division and subtraction work the same and IFERROR exists. The separator depends on the language settings.

## Conclusion

Divide by the previous cell for chain growth and by the locked first cell for base growth, apply percent format and explain negative bases separately. For marketing calculations there is a [free audit](/en/request/).

## More on this topic

- [CAGR formula: compound annual growth rate with example](/en/blog/cagr-formula-compound-annual-growth-rate/)
- [Absolute vs relative references in Excel: $ and F4](/en/blog/absolute-vs-relative-references-in-excel/)
- [How to calculate a percentage: formulas and examples](/en/blog/how-to-calculate-a-percentage/)
