---
title: Compound interest formula with example and table
description: Compound interest formula with example in soums: yearly and monthly compounding, how it differs from simple interest, the rule of 72, Excel formulas, errors.
date: 2026-12-27
slug: compound-interest-formula-with-example
type: article
tags: compound interest, capitalisation, finance maths, Excel
key: murakkab-foiz-formulasi
rubric: biznes
cohort: biz3
---

The compound interest formula with example is easy to remember: S = P × (1 + r ÷ n) to the power (n × t), where P is the starting sum, r the annual rate, n the number of compounding periods a year and t the years. Each period's interest is calculated on the previous balance including earlier interest, so money grows faster over time.

## The formula and its symbols

**S = P × (1 + r / n)^(n × t)**

| Symbol | Meaning | In the example |
|---|---|---|
| S | amount at the end | to find |
| P | starting sum | 10,000,000 soums |
| r | annual rate as a decimal | 0.20 |
| n | compounding periods a year | 1 or 12 |
| t | years | 3 |

Subtract P from S to get the interest alone. The rates and sums below are illustrative, not a bank offer.

## Example: 10 million soums at 20% for 3 years

With yearly compounding, interest joins the balance at the end of each year.

| Year | Start | Interest (20%) | End |
|---|---|---|---|
| 1 | 10,000,000 | 2,000,000 | 12,000,000 |
| 2 | 12,000,000 | 2,400,000 | 14,400,000 |
| 3 | 14,400,000 | 2,880,000 | 17,280,000 |

By formula: 10,000,000 × 1.2³ = 17,280,000 soums.

## Simple and compound interest

With simple interest the base is always the original sum: S = P × (1 + r × t).

| Term | Simple | Compound (yearly) | Difference |
|---|---|---|---|
| 1 year | 12,000,000 | 12,000,000 | 0 |
| 3 years | 16,000,000 | 17,280,000 | 1,280,000 |
| 5 years | 20,000,000 | 24,883,200 | 4,883,200 |

There is no difference in the first year; it widens with time.

## Compounding frequency: yearly or monthly

A larger n gives a higher result, but only up to a limit.

| Compounding | n | 10,000,000 soums after one year |
|---|---|---|
| Yearly | 1 | 12,000,000 |
| Quarterly | 4 | 12,155,063 |
| Monthly | 12 | 12,193,911 |

The effective annual rate with monthly compounding is (1 + 0.20 ÷ 12)^12 − 1 ≈ 21.94%. Compare bank offers by the effective rate.

## From Level Marketing's experience: looking across periods

Level Marketing is a 3-year-old marketing agency in Tashkent trusted by more than 30 brands. Deposits and loans are not our field, but we advise owners to read advertising results side by side over periods, not from a single month.

We present the monthly report in person at the client's office and compare point B with point A. The same idea of accumulation helps here: a small gain each month, such as faster calls or a clearer offer, becomes the base for the next. It is not a guarantee, so check each change with a number and do not confuse ad spend with revenue.

To go through your advertising numbers together, [request a free audit](/en/request/).

A simple routine is enough: on the same day each month record spend, leads, sales and revenue. After three or four months you can see without guessing whether growth is speeding up or standing still. One good month is not a trend, so watch at least one more period before raising the budget sharply.

## Excel and Google Sheets

Put the sum in B1, rate in B2, periods per year in B3 and years in B4.

| | A | B |
|---|---|---|
| 1 | Sum | 10000000 |
| 2 | Annual rate | 20% |
| 3 | Periods per year | 12 |
| 4 | Years | 3 |

Formula: =B1*(1+B2/B3)^(B3*B4), which gives about 18,131,000 soums. The FV function gives the same: =FV(B2/B3, B3*B4, 0, -B1). Some regional settings use ; instead of , between arguments. The minus sign means the money leaves you.

## The rule of 72

For a quick estimate of doubling time, divide 72 by the rate in percent: at 20% that is 3.6 years. The exact figure is ln 2 ÷ ln 1.2 ≈ 3.8 years. It is an approximation, so use the full formula for decisions.

## The borrower's side

Compounding helps savers and hurts borrowers. If unpaid interest is added to the debt, it grows quickly. Read how the loan agreement charges interest, penalties and insurance. Annuity and differentiated payments are covered in [how to calculate loan interest](/en/blog/how-to-calculate-loan-interest/).

Inflation matters too: a nominal 20% does not raise your purchasing power by 20% if prices rise. Take inflation from an official source and allow for it.

## Common mistakes

- typing the rate as 20 instead of 0.20 or 20%;
- forgetting n with monthly compounding;
- ignoring tax and fees;
- mixing annual and monthly rates.

## Adding money every month

Illustrative plan: 1,000,000 soums added at the end of each month, 18% a year compounded monthly, for two years. The monthly rate is 0.18 ÷ 12 = 1.5%.

Formula: S = A × ((1 + i)^m − 1) ÷ i, where A is the monthly payment, i the monthly rate and m the number of months. That is 1,000,000 × (1.015²⁴ − 1) ÷ 0.015 ≈ 28,634,000 soums, of which 24,000,000 is your own money and about 4,634,000 is interest. In a sheet: =FV(1.5%, 24, -1000000).

## Working backwards from a goal

To reach a sum in three years, rearrange to P = S ÷ (1 + r)^t. For 50,000,000 soums at 20% you need 50,000,000 ÷ 1.728 ≈ 28,935,000 now; at 15% it is 50,000,000 ÷ 1.520875 ≈ 32,876,000.

## Questions and answers

### Where is compound interest used?

In deposits with capitalisation, investments, debt and revenue growth calculations.

### What if I add money every month?

Enter the monthly contribution as a negative third argument of FV and count periods in months.

### Is there compounding without reinvestment?

No. If interest is paid out and not put back, the result equals simple interest.

## Conclusion

The formula links four quantities: sum, rate, frequency and term, and the term is the strongest. Work your case in a sheet and check the conditions in the bank's documents. For ad spend calculations there is a [free audit](/en/request/).

## More on this topic

- [How to calculate a percentage: formulas and examples](/en/blog/how-to-calculate-a-percentage/)
- [What is a bank deposit? Types, guarantee and interest](/en/blog/what-is-bank-deposit/)
- [CAGR formula: compound annual growth rate with example](/en/blog/cagr-formula-compound-annual-growth-rate/)
