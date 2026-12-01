---
title: Plan vs actual analysis in marketing: reading variance
description: How to build a marketing plan vs actual table, calculate variance in money and percent, split it by driver and turn it into concrete actions for next month.
date: 2026-12-01
slug: plan-vs-actual-analysis
type: article
tags: plan vs actual, analytics, marketing report, budget
key: plan-fakt-tahlili
rubric: biznes
---

"The plan was 120 million, actual was 108" explains nothing at the end of a month. The job of plan vs actual analysis is not to show the gap but to split it into causes and turn it into a specific decision for next month. This article covers the table structure, variance in soums and percent, splitting variance by driver, and the usual mistakes.

## How plan vs actual differs from a normal report

A normal report answers "what happened": 320 leads, 40 sales, 108 million in revenue. Plan vs actual answers three questions:

- **How far off are we?** In soums and in percent.
- **Why are we off?** Which driver (lead volume, conversion, average deal, cost per lead) created the gap.
- **What do we do now?** Who does what, by when.

Without an answer to the third question the analysis becomes just another report, and next month goes the same way. Plan vs actual only works when there is a plan, so you need a numeric target first. How to build one is covered in the articles on the [sales plan](/en/blog/sales-plan/) and [planning a marketing budget](/en/blog/planning-a-marketing-budget/).

## Table structure

Build the table in funnel order: spend first, then leads, then sales and money. That way the eye reads the cause-and-effect chain from top to bottom.

| Metric | Plan | Actual | Variance (units) | Variance, % | Good direction |
|---|---|---|---|---|---|
| Ad budget, soums | | | actual − plan | (actual − plan) ÷ plan | close to plan |
| Leads | | | | | higher |
| Cost per lead (CPL), soums | | | | | lower |
| Lead-to-sale conversion | | | p.p. | | higher |
| Sales | | | | | higher |
| Average deal, soums | | | | | higher |
| Revenue, soums | | | | | higher |
| Customer acquisition cost (CAC), soums | | | | | lower |

The last column matters: for CPL and CAC a positive variance is bad, for revenue it is good. Colour the table based on that column, otherwise the team sees a green "+18%" and assumes all is well.

For percentage metrics such as conversion, write variance in **percentage points** (p.p.). Going from 10% to 12.5% is +2.5 p.p. or +25%. Both are correct, but pick one for the table and label it. How to calculate conversion is explained in [what is conversion rate](/en/blog/what-is-conversion-rate/).

## Calculating variance in money and percent

The formulas are simple:

- Absolute variance = Actual − Plan
- Relative variance = (Actual − Plan) ÷ Plan × 100%
- Attainment = Actual ÷ Plan × 100%

Look at both numbers together. On a small channel −40% looks alarming but may be 2 million soums. On your main channel −8% may be 15 million. So set the attention threshold with two conditions, for example **variance above ±10% AND above 5 million soums** gets a separate review; everything else is just noted. Adjust the thresholds to the size of your business; the figures here are illustrative.

## Splitting variance by driver

Revenue is a product of several multipliers:

> Revenue = Leads × Conversion × Average deal

Leads in turn = Budget ÷ CPL. So the revenue gap can be split into four causes: budget, cost per lead, conversion and average deal. The method is **chain substitution**: you swap drivers from plan to actual one at a time and record how much revenue changes at each step.

One important rule: fix the substitution order once (for example volume first, then quality, then price) and keep it every month. If the order changes, the split between effects shifts slightly and months stop being comparable.

## Worked example (illustrative example)

A training center planned its month like this:

- Budget 20,000,000 soums, CPL 50,000 soums → 400 leads
- Conversion 10% → 40 sales
- Average deal 3,000,000 soums → revenue 120,000,000 soums

Actual:

- Budget 19,000,000 soums, 320 leads (CPL ≈ 59,400 soums)
- Conversion 12.5% → 40 sales
- Average deal 2,700,000 soums → revenue 108,000,000 soums

Total variance: −12,000,000 soums (−10%). Sales count matched the plan, so the surface conclusion is "sales did their job, everything is fine". Now split it by driver:

| Step | Calculation | Effect on revenue |
|---|---|---|
| Lead volume | (320 − 400) × 10% × 3,000,000 | −24,000,000 |
| Conversion | 320 × (12.5% − 10%) × 3,000,000 | +24,000,000 |
| Average deal | 320 × 12.5% × (2,700,000 − 3,000,000) | −12,000,000 |
| **Total** | | **−12,000,000** |

Now open up the lead shortfall. A 19 million budget at the planned 50,000 soum CPL would have bought 380 leads. So 20 leads were lost because budget was underspent, and 60 because cost per lead rose.

The picture is completely different: the problem is not in sales. The main losses are a 19% rise in CPL and a 10% drop in average deal. The conversion gain covers half of the loss. Which raises a question: did conversion rise because there were fewer leads and managers spent more time on each one? If so, conversion may fall back when lead volume grows next month, and the plan should allow for that.

## From variance to next month's actions

For each material variance add three more columns: **cause (hypothesis)**, **action**, **owner and deadline**.

| Variance | Likely cause | Action | Owner |
|---|---|---|---|
| CPL +19% | Creative fatigue, frequency up | 4 new creatives in 2 weeks, switch off 2 old ones | Media buyer |
| Average deal −10% | Frequent discounts, more cheap plans sold | Review discount rules, track sales by plan separately | Head of sales |
| Budget −5% | Card payment delayed | Top up ad balance on a schedule | Accountant |
| Conversion +2.5 p.p. | Fewer leads, more follow-up calls | Keep response speed when lead volume grows | Head of sales |

Next month's plan comes out of this table. If the CPL rise is temporary, keep the old CPL in the plan. If the market price has changed, update the plan, otherwise the same "variance" appears every month and the team learns that the plan is not serious.

## Linking it to lead value

Drawing conclusions from CPL alone is risky. A 59,000 soum lead looks expensive, but if conversion went up, each lead may have brought in more money. So add a **revenue per lead** row (revenue ÷ leads): in our example the plan was 300,000 soums and actual 337,500 soums. More on this metric in the article on [lead value](/en/blog/lead-value/). To see whether the spend was actually profitable, tie marketing results to your [profit and loss statement](/en/blog/profit-and-loss-statement/).

## How to present plan vs actual in a meeting

A 30-row table does not work in a meeting. Show three things: the total revenue variance, its split by driver (4 rows) and the action table. Keep the detailed channel rows in an appendix and go back to them only if a question comes up. The meeting should end not with a discussion of numbers but with an approved list of actions with owners and deadlines. A month later, start by checking what from that list was done and how it showed up in the numbers.

## Common mistakes

- **No plan, only comparison with last month.** In seasonal months this misleads: December can beat November and still miss the plan.
- **Ad platform leads mixed with CRM leads.** If the plan was built on CRM data, actuals come from the CRM too.
- **Only the total row.** Channel variances cancel each other out: Instagram −30%, Google +25%, total close to zero.
- **Overlapping periods.** Leads from the end of the month turn into sales next month. Use one rule for conversion (for example, by the month the lead arrived) and write it down.
- **Comments without actions.** "The market was slow" is not a cause. A cause has to be measurable.

## Questions and answers

### How often should we run plan vs actual?

A full review once a month. But comparing budget, leads and CPL against a weekly interim plan is useful: if you spot a variance mid-month, there is still time to fix it.

### What if the plan is too optimistic?

If variance goes the same way three months in a row, the problem may be the plan, not the execution. Rebuild the plan from historical numbers and write the assumptions (CPL, conversion, deal size) down separately.

### Do we need special software to split variance by driver?

No. A plain Google Sheets or Excel table is enough: four rows with one formula each. What matters is keeping the substitution order fixed.

### Who prepares plan vs actual when working with an agency?

At Level Marketing it is part of the work: the plan is set at the strategy stage, and at month end the report is presented in the client's office, comparing plan with actual. Whoever prepares the table, agree on the data sources in advance.

## Conclusion

Plan vs actual is not about recording the gap but about splitting it into causes and turning it into actions. Build the table in funnel order, look at variance in money and percent, split revenue into leads, conversion and deal size, and give every material variance an owner and a deadline. If you want a fresh look at how your advertising tracks against plan, sign up for Level Marketing's free audit.

## More on this topic

- [What an advertising report should include](/en/blog/what-an-ad-report-should-include/)
- [What is a KPI? Key metrics for marketing and sales](/en/blog/what-is-kpi/)
- [Media plan: what it is and how to build one, with a template](/en/blog/media-plan/)
