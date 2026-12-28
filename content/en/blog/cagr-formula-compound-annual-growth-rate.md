---
title: CAGR formula: compound annual growth rate with example
description: CAGR formula for compound annual growth rate: a worked example in soums, the difference from a simple average, Excel and Sheets functions and limits.
date: 2026-12-27
slug: cagr-formula-compound-annual-growth-rate
type: article
tags: CAGR, growth rate, financial analysis, Excel
key: ortacha-osish-surati-cagr-formulasi
rubric: biznes
cohort: biz3
---

The CAGR formula for compound annual growth rate answers one question: what steady yearly percentage would turn the starting value into the ending value? CAGR = (end value ÷ start value) to the power (1 ÷ number of years) − 1. It smooths yearly swings so that periods can be compared.

## The formula and how to read it

**CAGR = (V_end ÷ V_start)^(1/n) − 1**

Here n is the number of intervals between years. Values for 2022 and 2026 give n = 4, not 5. Multiply the result by 100 for a percentage.

CAGR is a calculated even rate, not what happened each year. The formula ignores the path in between.

## Example: four years of revenue

An illustrative company.

| Year | Revenue, soums | Year-on-year |
|---|---|---|
| 2022 | 800,000,000 | — |
| 2023 | 1,000,000,000 | 25% |
| 2024 | 900,000,000 | −10% |
| 2025 | 1,260,000,000 | 40% |
| 2026 | 1,400,000,000 | 11.1% |

CAGR = (1,400 ÷ 800)^(1/4) − 1 = 1.75^0.25 − 1 ≈ **15.0%**. Check: 800 × 1.150⁴ ≈ 1,399 million soums.

## CAGR versus a simple average

The average of the yearly rates is (25 − 10 + 40 + 11.1) ÷ 4 = 16.5%. It is higher than CAGR because it ignores volatility.

| Measure | Value | Meaning |
|---|---|---|
| Arithmetic mean | 16.5% | average of yearly changes |
| CAGR | 15.0% | even growth from start to end |

A quick test: 100 soums falls 50% and then rises 50%. The average says 0% but you hold 75.

## Excel and Google Sheets

Put years in column A and revenue in B: B2 = 800,000,000 and B6 = 1,400,000,000.

| | A | B |
|---|---|---|
| 2 | 2022 | 800000000 |
| 3 | 2023 | 1000000000 |
| 4 | 2024 | 900000000 |
| 5 | 2025 | 1260000000 |
| 6 | 2026 | 1400000000 |

Three formulas give the same result:

- =(B6/B2)^(1/(A6-A2))-1
- =POWER(B6/B2, 1/4)-1
- =RRI(4, B2, B6)

RRI takes the number of periods, present value and future value ([Microsoft help](https://support.microsoft.com/en-us/excel/functions/rri-function)). Some regional settings use ; instead of , between arguments. Format the cell as a percentage.

## From Level Marketing's experience: reading growth over periods

Level Marketing is a 3-year-old marketing agency in Tashkent trusted by more than 30 brands, with over 200 projects. Judging advertising from one strong month is risky: a holiday season or a promotion can lift numbers for a while.

We present the monthly report in person at the client's office, with plan next to actual. Our advice: follow long-term revenue growth with CAGR and advertising efficiency month by month through lead cost and the share of leads that buy; neither replaces the other. In our accounts the price differs between Tashkent and regional audiences, so record regions separately.

To look at your numbers together, [request a free audit](/en/request/).

One more tip for a small business: next to the yearly series note in one sentence what changed in those years, such as a new branch, a price rise or a new ad channel. Otherwise the number survives and the reason is forgotten.

## Where CAGR helps and where it misleads

It helps with multi-year growth of revenue, customers or assets, comparing branches or products and testing a plan.

It misleads when:

- the first year was unusually weak, inflating the rate;
- the starting value is zero or negative, so the formula fails;
- a sharp fall in the middle is hidden;
- inflation is ignored and growth in soums looks bigger than real growth.

So show the yearly series next to the CAGR.

## Planning a future value

With a known CAGR: V_n = V_start × (1 + CAGR)^n. At 1,400,000,000 soums and 15% growth, after three years that is 1,400 × 1.15³ ≈ 2,129 million. This is a calculation under an assumption, not a forecast.

Work backwards too: reaching 2,800 million in three years needs (2,800 ÷ 1,400)^(1/3) − 1 ≈ 26% a year.

## Comparing two business lines

An illustrative company has two lines. Shop sales grew from 500,000,000 to 700,000,000 soums in three years, online sales from 100,000,000 to 250,000,000.

| Line | Start | After 3 years | Added | CAGR |
|---|---|---|---|---|
| Shop | 500,000,000 | 700,000,000 | 200,000,000 | 11.9% |
| Online | 100,000,000 | 250,000,000 | 150,000,000 | 35.7% |

In money the shop added more, but online grew much faster. A decision needs both: a high rate on a small base is not yet big money.

## Allowing for inflation

Real growth is (1 + nominal CAGR) ÷ (1 + average inflation) − 1. At 15% nominal and an assumed 9% inflation that is 1.15 ÷ 1.09 − 1 ≈ 5.5%. Simple subtraction gives only an approximation. Take actual inflation from official statistics; 9% here is just an example.

## Presenting CAGR in a report

Write not just "15% growth" but "revenue CAGR for 2022–2026 was 15%, nominal, in soums". The reader sees the period, the measure and that inflation is not removed. Put a yearly chart under it to show the 2024 dip that the average hides. When comparing companies, use the same years and the same revenue accounting.

## Questions and answers

### How is CAGR different from a growth rate?

A growth rate compares two periods; CAGR turns several years into one even annual rate.

### Can you use monthly data?

Yes. With n as months you get an average monthly rate. Do not call it annual.

### What is a negative CAGR?

The value ended below where it started.

## Conclusion

CAGR reduces multi-year growth to one number. Read it with the yearly series and inflation. For the marketing side there is a [free audit](/en/request/).

## More on this topic

- [How to calculate growth rate in Excel: formulas](/en/blog/how-to-calculate-growth-rate-in-excel/)
- [Compound interest formula with example and table](/en/blog/compound-interest-formula-with-example/)
- [How to calculate a percentage: formulas and examples](/en/blog/how-to-calculate-a-percentage/)
