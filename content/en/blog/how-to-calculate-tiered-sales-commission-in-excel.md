---
title: How to Calculate Tiered Sales Commission in Excel
description: Calculate a tiered sales bonus in Excel: whole-amount and progressive rules, VLOOKUP and SUMPRODUCT formulas, a worked example and threshold checks.
date: 2026-12-27
slug: how-to-calculate-tiered-sales-commission-in-excel
type: article
tags: commission, Excel, sales, incentives
key: sotuvchi-bonusini-excel-da-hisoblash
rubric: biznes
cohort: biz3
---

To calculate tiered sales commission in Excel, put the scale in its own table and pick the rule: does the reached rate apply to all sales, or only to the slice inside each tier? Use VLOOKUP for the first and SUMPRODUCT for the second. The same scale produces very different amounts.

Agree the rule in writing before the month starts.

## A sample commission scale

The scale is illustrative; enter it in E1:G4.

| Sales threshold, so‘m (E) | Rate (F) | Rate step (G) |
|---|---|---|
| 0 | 2% | 2% |
| 50,000,000 | 3% | 1% |
| 100,000,000 | 5% | 2% |

Thresholds must be in ascending order. Column G is how much the rate rises at each step.

## Method 1: reached rate on the whole amount

With sales in B2: =B2*VLOOKUP(B2,$E$2:$F$4,2,TRUE)

TRUE means approximate match: the largest threshold not above B2 is used. At 130,000,000 the rate is 5% and the bonus 6,500,000.

The weakness is a jump at the threshold: 99,900,000 earns 2,997,000 but 100,000,000 earns 5,000,000, which tempts sellers to shift or discount deals.

## Method 2: progressive scale

=SUMPRODUCT((B2>$E$2:$E$4)*(B2-$E$2:$E$4)*$G$2:$G$4)

For 130,000,000: 50,000,000 × 2% + 50,000,000 × 3% + 30,000,000 × 5% = 4,000,000.

## The two methods compared

| Sales, so‘m | Whole amount | Progressive |
|---|---|---|
| 40,000,000 | 800,000 | 800,000 |
| 75,000,000 | 2,250,000 | 1,750,000 |
| 100,000,000 | 5,000,000 | 2,500,000 |
| 130,000,000 | 6,500,000 | 4,000,000 |

Progressive pay has no jumps and is easier to forecast; the whole-amount rule is simpler and pushes harder. Compare the bonus with gross profit before choosing.

## Bonus for hitting a plan

With the plan in C2: below 80% pays 0, 80–99% pays 2,000,000, 100% or more pays 3,500,000 soums:

=IF(B2/C2>=1,3500000,IF(B2/C2>=0.8,2000000,0))

Subtract returns and write a rule for unpaid sales.

## From Level Marketing's experience: incentives and results

Level Marketing is a three-year-old marketing agency in Tashkent with more than 200 projects. Our own incentive is tied to results: specialists' bonus depends on the client renewing. Our CRM has an AI assistant that checks the quality of sales calls and reminds the team about leads with no call.

Listen to a few calls each month and check the bonus terms do not push sellers to pressure customers, which a revenue-only incentive can do.

When you change the terms, explain why and state the date the new rule applies.

We advise linking a seller's bonus not only to revenue but to a measurable action, such as replying to an enquiry within 30 minutes; otherwise a lead from advertising cools and no scale helps. To check your sales chain, [request a free audit](/en/request/).

## Testing the sheet

1. Try each threshold and one soum below it.
2. Check zero and blank cells.
3. Lock references to the scale with $.
4. Keep rates as numbers, not text.
5. Compare total bonuses with monthly gross profit.

Pay components and deductions must follow labour and tax law; put the terms in the contract or bonus policy.

## A sheet for several sellers

One row per seller: name, month, sales, returns, eligible sales, plan, achievement, bonus. Keep the scale on a separate sheet with absolute references.

| Seller | Sales | Returns | Eligible | Progressive bonus |
|---|---|---|---|---|
| A | 82,000,000 | 2,000,000 | 80,000,000 | 1,900,000 |
| B | 140,000,000 | 10,000,000 | 130,000,000 | 4,000,000 |
| C | 45,000,000 | 0 | 45,000,000 | 900,000 |
| Total | | | 255,000,000 | 6,800,000 |

The figures are illustrative. For A: 50,000,000 × 2% + 30,000,000 × 3% = 1,900,000.

## Before changing the scale

Introduce new terms from the next month and first test them on three past months to see who gains, who loses and what the total becomes. Show sellers two or three examples rather than the formula.

## Which rule to choose

Progressive pay suits steady margins and predictable cost. A rate on the whole amount pushes harder in a short campaign, but watch discounts and postponed deals near thresholds. Paying on gross profit removes the incentive to cut prices: a 10,000,000 sale costing 7,000,000 earns 3,000,000, and a 10% discount cuts that to 2,000,000.

## Explaining it to sellers

Give each person a short note with the eligible amount, the rates by tier, one example and the date for raising objections. When sellers can see their own deals line by line, disputes shrink because a specific deal can be checked instead of arguing about a total. Protect the scale sheet from editing and save changes as a new dated version, so last month's bonus can always be recalculated.

## Returns after payment

Decide in advance what happens when goods come back after the bonus is paid: deduct it from next month's calculation where the law and the contract allow, or calculate bonuses only on sales past the return period. Write the rule down.

Before the scale, choose the type of [bonus system](/en/blog/what-is-a-bonus-system/) and set measures using [KPI calculation](/en/blog/how-to-calculate-kpi/).

## Questions and answers

### Can XLOOKUP replace VLOOKUP?

Yes, where available: =B2*XLOOKUP(B2,E2:E4,F2:F4,,-1).

### Why does the formula fail?

Usually the separator, the decimal sign or an unsorted scale.

### Which method is clearer to sellers?

The whole-amount rule is simpler, but one example explains the progressive one too.

## Conclusion

Keep the scale separate, choose the rule, test the thresholds and compare bonuses with profit. A seller who can calculate their own bonus trusts the system more.

## More on this topic

- [What is a bonus system: types, formula and a template](/en/blog/what-is-a-bonus-system/)
- [How to calculate KPI: formula, pay example and Excel](/en/blog/how-to-calculate-kpi/)
- [Excel prompts: 22 ready-made prompts and a formula check](/en/blog/excel-prompts/)
