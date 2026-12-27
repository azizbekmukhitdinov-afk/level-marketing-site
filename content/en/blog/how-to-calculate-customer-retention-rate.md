---
title: How to calculate customer retention rate: formula
description: How to calculate customer retention rate: the formula, a worked example in soums, choosing a period, the link with churn, a sheet template and common errors.
date: 2026-12-27
slug: how-to-calculate-customer-retention-rate
type: article
tags: customer retention, retention rate, business maths, metrics
key: mijozni-ushlab-qolish-darajasini-hisoblash
rubric: sotuv
cohort: biz3
---

Customer retention rate is the share of customers you had at the start of a period who are still with you at its end. The formula is (customers at the end − new customers in the period) ÷ customers at the start × 100. If 340 of 400 remain, retention is 85%.

## The formula and why new customers are removed

If you do not subtract new customers, the inflow from advertising hides those who left, and the figure looks better than reality.

**Retention rate = (E − N) ÷ S × 100**

S is customers at the start, E at the end, N those acquired during the period.

## Worked example: a fitness club in Tashkent

The figures are an illustrative example.

| Measure | Symbol | Value |
|---|---|---|
| Active members on 1 September | S | 400 |
| Active members on 30 September | E | 430 |
| New members in September | N | 90 |
| Old members remaining | E − N | 340 |
| Retention rate | (E − N) ÷ S | 85% |

The total grew from 400 to 430, yet 60 existing members left. Growth in the headline number conceals the problem and the formula reveals it.

In money: with a 300,000 soum monthly pass, losing 60 people means 18,000,000 soums a month. Raising retention from 85% to 90% keeps 20 more members, or 6,000,000 soums monthly.

## Choosing the period and defining an active customer

The meaning of the number depends on the period and on who counts as current. With a subscription it is whoever paid. A shop has no subscription, so you set the boundary.

| Business | Active customer (sample) | Period |
|---|---|---|
| Fitness club, learning centre | paid this month | month |
| Beauty salon | visited in the last 90 days | quarter |
| Clothing shop | bought in the last 180 days | half-year |
| B2B supplier | ordered in the last 60 days | quarter |

These windows are suggestions, not standards: set them by how soon your customers normally return. Choose one definition and keep it, or months cannot be compared.

## Retention versus churn

Churn is the share who left, the mirror image of retention. In the example churn is 60 ÷ 400 = 15% and retention 85%, totalling 100%. Reasons for leaving and early warnings are covered in [customer churn rate](/en/blog/customer-churn-rate/).

## From Level Marketing's experience: renewal is our own metric too

Level Marketing is a Tashkent marketing agency that has worked for 3 years with more than 25 specialists. Our specialists' bonus depends on the client renewing, and we present the monthly report in person at the client's office. Retention is therefore an everyday topic for us, not an annual summary.

Our advice from that: review it monthly in one standing meeting. Next to the percentage, always write the reason: how many customers left, how many of them you spoke to and what changes next month. A percentage without a reason changes nothing. It is easier still when sales and marketing look at the same numbers. We can go through yours in a [free audit](/en/request/).

A small business can do this without complex software: add "last payment date" and "reason for leaving" columns to the customer sheet. At month end, turn the most frequent reason into one concrete task with a named owner.

## A sheet template to copy

Set up these columns in Google Sheets or Excel.

| Month | Start (S) | End (E) | New (N) | Retention |
|---|---|---|---|---|
| September (example) | 400 | 430 | 90 | 85% |
| October (example) | 430 | 450 | 75 | 87% |
| November (example) | 450 | 440 | 50 | 87% |

Formula in E2: =(C2-D2)/B2, formatted as a percentage. In November the total fell while retention stayed near 87%: the weak point is the inflow of new customers. To follow groups by the month of first purchase, use [cohort analysis](/en/blog/cohort-analysis/).

## How to raise the figure

First find when people leave: in month one or month three. Early exits usually point to a gap between expectation and reality, later ones to fading interest. Pick one action for each case and give it a month. See [how to retain customers](/en/blog/how-to-retain-customers/) for methods.

## Common mistakes

- Not subtracting new customers.
- Changing the definition of active from month to month.
- Trusting a percentage on a tiny base: losing 2 customers of 20 looks like a big 10%.
- Ignoring seasons: a learning centre may lose more students in summer, so compare with the same month last year.

## Revenue retention: a second calculation

A head count treats every customer as equal, yet one large buyer can pay more than ten small ones. In B2B and services also calculate in money: revenue at period end from starting customers divided by their revenue at the start.

| Client (illustrative) | September | October |
|---|---|---|
| Firm A | 6,000,000 soums | 6,000,000 soums |
| Firm B | 2,000,000 soums | 1,500,000 soums |
| Firm C | 2,000,000 soums | 0 |
| Total | 10,000,000 soums | 7,500,000 soums |

By count two of three stayed, about 67%; by money 75%. Had Firm A left instead of Firm C, with C still paying 2,000,000 soums, the count would still be 67% while revenue retention would fall to 35%. New clients are excluded from this calculation.

## Questions and answers

### What is a good rate?

There is no single benchmark; it depends on sector, price and period. Compare with your own past periods.

### Can it exceed 100%?

Not when counting customers. If it does, new ones were subtracted wrongly.

### Is a returning customer new?

Set the rule in advance and apply it consistently. A separate column for them is handy.

### Can I calculate it in money?

Yes: measure what share of revenue from starting customers was kept. Losing one large client will not show in a head count.

## Conclusion

Set the formula up once, write down the definition and calculate on the same day each month. Keep a reason and a next step beside the number.

## More on this topic

- [Customer churn rate: formula, early warning signs and win-back](/en/blog/customer-churn-rate/)
- [Customer retention strategy: a 90-day plan](/en/blog/customer-retention-strategy/)
- [Repeat sales and LTV: more revenue from existing customers](/en/blog/repeat-sales-and-ltv/)
