---
title: Funnel math: from a revenue goal back to your ad budget
description: Reverse funnel math: turn a revenue goal into sales, leads, clicks and ad budget, plan with low/base/high ranges and see which funnel step moves revenue the most.
date: 2026-12-01
slug: funnel-math-from-revenue-goal
type: article
tags: sales funnel, ad budget, conversion rate, planning, analytics
key: voronka-matematikasi
rubric: target
---

Many business owners set their ad budget as "whatever we spent last month" or "about 20 million, roughly". The right order is the reverse: first you name the revenue you need, then you break it down into sales, leads, clicks and, only at the end, a budget. In this article we work through the reverse funnel step by step, express the result as a range, and use a sensitivity table to show which step lifts revenue the most when you improve it.

## What a reverse funnel is

A normal funnel reads top to bottom: impressions → clicks → leads → sales. A reverse funnel starts at the bottom: revenue goal → sales needed → leads needed → clicks needed → budget. Each step is a single division, nothing more. If the funnel concept is new to you, start with [What a sales funnel is, in plain words](/en/blog/what-is-a-sales-funnel/).

| Step | Formula | Where the number comes from |
|---|---|---|
| Number of sales | Revenue goal ÷ average order value | Till or CRM |
| Qualified leads | Sales ÷ qualified-lead-to-sale rate | CRM |
| All leads | Qualified leads ÷ share of qualified leads | CRM, sales reps' tags |
| Clicks | Leads ÷ click-to-lead rate | Ad account, website analytics |
| Budget | Clicks × cost per click (CPC) | Ad account |

In some businesses "click" becomes "conversation started" or "form opened". The logic does not change: the output of one step is the input of the next.

## Which numbers you need

The formula is simple; the errors usually sit in the inputs. Follow four rules.

- **Average order value from new customers only.** If repeat purchases slip in, the average grows artificially and the plan shows fewer sales than you really need.
- **Conversion from totals, not from averaged percentages.** Compute the three-month rate as "all sales ÷ all leads". Averaging monthly percentages gives small months too much weight.
- **Account for conversion lag.** A lead arrives in November and the deal closes in December. If you don't know your typical deal length, the latest month's conversion will always look too low.
- **One channel, one calculation.** An Instagram lead form and Google search convert differently. A "blended" plan breaks as soon as the channel mix shifts.

More on counting it correctly: [What is conversion rate? How to calculate and improve it](/en/blog/what-is-conversion-rate/).

## Worked example: 300 million soums of revenue

Illustrative example. A service business wants 300 million soums of revenue from new customers next month. CRM data for the last three months: average order 3 million soums, click-to-lead rate 5%, half of leads are qualified, 20% of qualified leads buy, and a click costs 1,500 soums on average.

| Step | Calculation | Result |
|---|---|---|
| Sales | 300,000,000 ÷ 3,000,000 | 100 |
| Qualified leads | 100 ÷ 0.20 | 500 |
| All leads | 500 ÷ 0.50 | 1,000 |
| Clicks | 1,000 ÷ 0.05 | 20,000 |
| Budget | 20,000 × 1,500 | 30,000,000 soums |

Two derived numbers fall out along the way: cost per lead (CPL) of 30,000 soums and customer acquisition cost (CAC) of 300,000 soums. They are no longer "seems fine" figures; they are targets derived from the plan. If CPL in the ad account climbs to 45,000 soums, you will see the gap in week one, not at month end. How to bring CPL down: [Cost per lead (CPL): what it is and how to lower it](/en/blog/cost-per-lead-cpl-how-to-lower/).

## The margin check: does this budget pay off

The reverse funnel answers "how much do we need", not "is it worth it". For that, look at margin. Say gross margin in our illustrative example is 40%. One sale brings 3 million × 40% = 1.2 million soums of margin, while CAC is 300,000 soums. So after the very first purchase, each customer leaves 900,000 soums: the plan is economically healthy.

If the calculation shows CAC above margin, you have three options: raise the average order, improve conversion, or lower the goal. Simply increasing the budget in that situation only increases the loss. How to find your maximum affordable CAC: [Unit economics: how to know how much you can pay for ads](/en/blog/unit-economics-for-small-business/).

The second check is capacity. Who will handle 1,000 leads? If one rep can hold 25–30 good conversations a day, 500+ leads per person over 22 working days may be too many. Leads wait in a queue, the sales rate drops below 20%, and the whole calculation falls apart.

## Sensitivity table: which step moves the result most

Budget fixed at 30 million soums; in each row only one input changes (illustrative example).

| Change | Sales | Revenue | vs base |
|---|---|---|---|
| Base | 100 | 300 mln | — |
| Click → lead 5% → 6% | 120 | 360 mln | +20% |
| Qualified share 50% → 55% | 110 | 330 mln | +10% |
| Qualified → sale 20% → 25% | 125 | 375 mln | +25% |
| Average order +10% | 100 | 330 mln | +10% |
| CPC 10% cheaper | 111 | 333 mln | +11% |

The table leads to an important conclusion. A funnel is a chain of multiplications, so improving any step by the same **relative** amount, say 20%, lifts the result by exactly 20%. "Which step matters most" is the wrong question. The right one is: which step can you improve most cheaply and quickly?

- Low-percentage steps (5% and 20%) gain more from the same "+1 point": going from 5% to 6% is +20%, while 50% to 51% is only +2%.
- The sales step can often be improved almost for free: replying to leads within 30 minutes, a call script, a follow-up call. More in [Sales rep conversion: who turns leads into sales](/en/blog/sales-rep-conversion/).
- Cutting CPC by 10% takes new creatives and audience tests, which cost time and content.
- Raising the average order (bundles, add-on services) does not touch the ad budget at all.

Practical rule: fill in the sensitivity table every month and pick one step that offers 10–20% growth at the lowest cost. If you change several steps at once, you won't know what worked.

## Conversion rates don't stay still when budget grows

The biggest trap of the reverse funnel is that it is linear. By the formula, a 60 million soum budget gives 200 sales. In practice it doesn't: as budget grows, ads reach less interested people, frequency rises, clicks get pricier and lead quality drops. Each extra customer ends up costing more than the average. There is a separate article on this: [Marginal CAC: why the next 100 customers cost more than average](/en/blog/marginal-cac/).

So if your goal is more than 30–50% above the current result, don't keep input rates at historical levels. Assume worse rates, or raise the budget in steps and check actual numbers at each step.

## Plan with a range, not a single number

A one-number plan creates false precision. Build three scenarios: low, base and high. For the low one take the worst rates of recent months; for the high one, the best (illustrative example, goal again 100 sales).

| Input | Low | Base | High |
|---|---|---|---|
| Click → lead | 4% | 5% | 6% |
| Qualified share | 45% | 50% | 55% |
| Qualified → sale | 18% | 20% | 22% |
| CPC | 1,700 soums | 1,500 soums | 1,300 soums |
| Budget needed | ~52.5 mln | 30 mln | ~17.9 mln |

For the same goal the budget differs almost threefold. That does not make the plan bad; it shows how big the uncertainty is. In practice, start with the base case, plug in actual rates after 10–14 days, and recalculate the budget for the rest of the month. How to work with a monthly forecast: [Sales forecasting: pipeline, run-rate and seasonality](/en/blog/sales-forecast/).

## Common mistakes

- **Treating ad-account "results" as sales.** The platform counts leads or conversations; only the CRM knows sales.
- **Lumping all channels into one funnel.** Build a reverse funnel per channel, then add the budgets.
- **Including repeat customers in the goal.** If part of the 300 million comes from regulars, the goal for ads is smaller.
- **Not checking sales capacity.** More leads with the same number of reps means lower conversion.
- **Not reviewing the plan during the month.** A reverse funnel is a weekly control sheet, not a one-off calculation.

## Questions and answers

### Where do I get conversion rates without a CRM?

Keep a simple sheet for a month: each lead, its source, qualified or not, and whether it bought. 100–200 leads are enough for first rough rates. Then update the numbers monthly.

### What period should the reverse funnel cover?

One month, but with conversion lag in mind. If deals take 3–4 weeks to close on average, this month's budget mostly works for next month's revenue. For such businesses a two-month window is more accurate.

### Which number should I watch first?

Weekly CPL and the share of qualified leads. Both show up quickly in the ad account and CRM. The sales rate arrives with a delay, so check it by cohort (leads from a given week) rather than at month end.

### What if the goal doesn't fit the calculated budget?

Look at the sensitivity table first: which step can be improved cheaply. If none is realistic, lower the goal or spread it over two months. Blindly raising the budget will, because of marginal CAC, deliver less than the formula promises.

## Conclusion

Funnel math moves your ad budget from gut feeling to calculation. Start from the revenue goal, break it down through average order and conversion rates, check the result against margin and plan with a range. Then use the sensitivity table to find the cheapest growth lever. If you'd like an outside view of your numbers, book a free audit with Level Marketing: we'll work through your funnel together and point to its weakest step.

## More on this topic

- [Sales plan: how to build one from a revenue target back to leads](/en/blog/sales-plan/)
- [How to plan a marketing budget: share of revenue vs goal-based](/en/blog/planning-a-marketing-budget/)
- [Unit economics: how to know how much you can pay for ads](/en/blog/unit-economics-for-small-business/)
