---
title: How to calculate KPI: formula, pay example and Excel
description: How to calculate KPI: the weighted formula, salary = base + KPI bonus worked out in soums, ready tables for 5 positions and Excel and Google Sheets formulas.
date: 2026-12-06
slug: how-to-calculate-kpi
type: article
tags: KPI, salary, bonus, employees, sales
key: kpi-hisoblash
rubric: sotuv
---

To calculate KPI, find the completion rate of each metric (actual / target × 100), multiply it by the metric's weight and add up the results. The sum is the employee's overall KPI, and the bonus follows it: pay = base salary + target bonus × KPI. Below are a worked example, tables for five positions and Excel formulas.

## The KPI calculation formula

KPI takes three formulas: completion of a metric, its contribution and the overall percentage.

| What you calculate | Formula | Example |
|---|---|---|
| Higher is better (sales, leads) | actual / target | 108 / 120 = 90% |
| Lower is better (response time, cost per lead) | target / actual | 10 / 12 = 83.3% |
| Contribution | completion × weight | 90% × 50% = 45% |
| Overall KPI | sum of contributions | 45 + 27.5 + 12.5 + 10 = 95% |

The second row is where most mistakes happen. If the response time is 12 minutes instead of 10, the ordinary formula gives 120%: the employee was slower and earned more.

For the concept itself and the signs of a good metric, see [what a KPI is](/en/blog/what-is-kpi/).

## How to calculate KPI in 6 steps

1. **Choose 3–4 metrics.** Only those the employee can influence.
2. **Set weights.** They add up to 100%, the main one gets 40–50% and none gets less than 10%: a tiny weight does not change behaviour.
3. **Take targets from history.** The average of three months plus 5–10%. People stop believing invented targets by month two.
4. **Set limits.** In this article completion below 80% counts as 0 and above 120% counts as 120%.
5. **Write down the source.** Where the number comes from and who counts it: CRM, till, telephony.
6. **Do a dry run for a month.** Pay the old way and run the new formula alongside. That is when errors surface.

## Salary with KPI: a salesperson's example

Pay with KPI has two parts: a fixed base and a bonus that depends on the KPI percentage. An illustrative example: a salesperson in Tashkent with a base of 4,000,000 soums and a bonus of 4,000,000 soums at 100% KPI.

| Metric | Weight | Target | Actual | Completion | Contribution |
|---|---|---|---|---|---|
| Sales revenue | 50% | 120m | 108m | 90% | 45% |
| Lead-to-sale [conversion rate](/en/blog/what-is-conversion-rate/) | 25% | 20% | 22% | 110% | 27.5% |
| First response time | 15% | 10 minutes | 12 minutes | 83.3% | 12.5% |
| Complete CRM records | 10% | 95% | 95% | 100% | 10% |
| **Total** | **100%** | | | | **95%** |

- Bonus: 4,000,000 × 95% = **3,800,000 soums**.
- Gross pay: 4,000,000 + 3,800,000 = **7,800,000 soums**.
- Personal income tax at 12%: 936,000 soums. Take-home pay: **6,864,000 soums**.
- The company pays 12% social tax on top: 936,000. The full cost is **8,736,000 soums**.

The rates are in articles 381 and 405 of [Uzbekistan's Tax Code](https://lex.uz/ru/docs/4674893), as of December 2026. Owners often forget the last line: budget that 12% on bonuses too.

### Three ways to calculate the bonus

The same 95% result produces different money:

| Method | Calculation | Bonus | What the employee does |
|---|---|---|---|
| Linear | 4m × 95% | 3,800,000 | Fights for each percent until the month ends |
| Stepped (80–89% → half, 90–99% → 80%, 100% and up → full) | 4m × 80% | 3,200,000 | Cannot reach the step, so moves a deal to next month |
| Percentage of sales | 108m × 3.5% | 3,780,000 | Looks only at revenue and forgets the other three metrics |

The first is best for a small team: it is clear and gives no reason to cheat. For other sales schemes see [sales team motivation](/en/blog/sales-team-motivation/).

### A KPI message to the employee (sample)

If the calculation reaches the employee by the 5th, there are fewer questions:

> November KPI: 95%. Sales 108/120m (45%), conversion 22/20% (27.5%), response time 12/10 minutes (12.5%), CRM (10%). Bonus: 3,800,000 soums. Your reserve for next month: cut the response time to 10 minutes for another 100,000 soums, bring sales to 120m for another 200,000 soums.

The last sentence matters most: the employee sees not percentages but how much money each action brings.

## KPI examples: ready tables for 4 more positions

Copy the table and replace the target column. The numbers are an illustrative example.

| Position and metric | Weight | Target → actual | Completion | Contribution |
|---|---|---|---|---|
| **Social media:** leads from social media | 40% | 60 → 54 | 90% | 36% |
| Content plan (posts and Reels) | 25% | 20 → 20 | 100% | 25% |
| Reply time in Direct, minutes (inverse) | 20% | 30 → 25 | 120% | 24% |
| Reports on time | 15% | 5 → 4 | 80% | 12% |
| **Receptionist:** bookings that showed up | 35% | 80% → 76% | 95% | 33.25% |
| Share of repeat bookings | 25% | 40% → 42% | 105% | 26.25% |
| Calls picked up | 25% | 95% → 95% | 100% | 25% |
| Till discrepancies (0 — 100%, 1 — 80%, 2 — 0) | 15% | 0 → 1 | 80% | 12% |
| **Media buyer:** cost per qualified lead, soums (inverse) | 50% | 40,000 → 50,000 | 80% | 40% |
| Tests of new creatives | 25% | 8 → 8 | 100% | 25% |
| Leads with a recorded source | 15% | 100% → 96% | 96% | 14.4% |
| Days within budget | 10% | 30 → 27 | 90% | 9% |
| **Call agent:** appointments booked | 40% | 30% → 33% | 110% | 44% |
| Calls answered | 25% | 90% → 81% | 90% | 22.5% |
| Call quality, points | 25% | 80 → 84 | 105% | 26.25% |
| CRM completeness | 10% | 100% → 95% | 95% | 9.5% |

If everyone's target bonus is 2,000,000 soums:

| Position | Overall KPI | Bonus |
|---|---|---|
| Social media | 97% | 1,940,000 soums |
| Receptionist | 96.5% | 1,930,000 soums |
| Media buyer | 88.4% | 1,768,000 soums |
| Call agent | 102.25% | 2,045,000 soums |

Two subtle points. Don't give a media buyer both "number of leads" and "cost per lead": with a fixed budget it is one number and you punish twice. Don't give social media staff a follower count: followers can be bought. For rolling the system out by position see [KPIs for employees](/en/blog/kpis-for-employees/).

## How to calculate KPI in Excel and Google Sheets

Eight columns are enough: A — metric, B — weight, C — target, D — actual, E — type (1 — higher is better, 2 — lower is better), F, G, H — formulas.

| Cell | Formula | What it does |
|---|---|---|
| F2 | `=IF(E2=1,D2/C2,C2/D2)` | Completion |
| G2 | `=IF(F2<0.8,0,MIN(F2,1.2))` | The 80% and 120% limits |
| H2 | `=B2*G2` | Contribution |
| H6 | `=SUM(H2:H5)` | Overall KPI |
| B8 | `4000000` | Base salary |
| B9 | `4000000` | Target bonus |
| B10 | `=B9*H6` | Bonus |
| B11 | `=B8+B10` | Gross pay |

Drag F, G and H down to row 5. In a Russian-locale file, use semicolons instead of commas and 0,8 instead of 0.8.

## The law in Uzbekistan: what you cannot do with KPI

As of December 2026, under the [Labour Code](https://lex.uz/ru/docs/6257291):

- **The base cannot be below the minimum wage** (article 248). Since 1 September it is [1,360,000 soums](https://lex.uz/ru/docs/8283680). "KPI only, no base" does not fit an employment contract.
- **Worse terms need the employee's consent** (article 247), with at least two months' notice against signature.
- **Missed KPIs are not deducted from the base.** Article 269 lists the grounds for deductions, and a fine applies to breaches of discipline (article 312).

Show the policy to a lawyer before people sign it.

## Common mistakes

- **The target rises every month.** Someone who hit it three times running feels punished. Review it once a quarter.
- **The employee enters the number.** A figure tied to money comes from an independent source.
- **The bonus comes six weeks later.** The link between work and money breaks.
- **Holidays and sick leave are ignored.** Reduce the target by days worked: 11 out of 22 means 60m, not 120m.

## Questions and answers

### How much do I pay above 100%?

In full up to the limit: under this article's rule each metric counts up to 120%. So you know the largest bonus in advance: 4,000,000 × 120% = 4,800,000 soums.

### What does the inverse formula give when the actual is zero?

An error, because you cannot divide by zero. For mistakes, complaints and shortages use a scale: 0 — 100%, 1 — 80%, 2 — 0.

### How do you calculate an accountant's KPI?

Reports on time (50%), a month without tax or bank fines (30%), a report to the owner by the 5th (20%). The formula is the same: completion × weight.

### What share of pay should be a bonus?

If the result depends fully on the employee (sales), up to half. For support roles 20–30% is enough. This is a practical guide, not a law.

## Conclusion

Calculating KPI takes three actions: completion, weight, sum. Copy the table, put in last month's numbers and run it dry for a month. If you need a realistic target for ads and sales, Level Marketing's free audit works it out with you from your current numbers.

## More on this topic

- [What is a KPI? Key metrics for marketing and sales](/en/blog/what-is-kpi/)
- [KPIs for employees: admin, social media, warehouse and service](/en/blog/kpis-for-employees/)
- [Sales team motivation: base salary, bonus and KPIs](/en/blog/sales-team-motivation/)
