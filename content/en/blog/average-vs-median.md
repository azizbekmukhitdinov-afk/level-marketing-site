---
title: Average vs median: why averages lie in marketing data
description: When the mean misleads in deal size, CPL and response time, when to use the median, percentiles or a weighted average, with worked examples in soums.
date: 2026-12-01
slug: average-vs-median
type: article
tags: analytics, median, average, CPL, reporting
key: ortacha-va-mediana
rubric: biznes
---

"Our average deal is 10 million soums" sounds like a fact, but it can describe almost none of your real deals. Marketing data is full of outliers: one wholesale order, one campaign that spent its budget on five leads, one lead that waited two days for a call. The arithmetic mean absorbs all of them and hands you a number that looks precise and points in the wrong direction. This article explains when the mean is fine, when to switch to the median, percentiles or a weighted average, and how to put all of this into a report an owner can act on.

## Why the mean breaks on marketing data

The mean is the sum divided by the count. It works well when values sit close together and are roughly symmetric, for example the price of a fixed menu item. Marketing numbers are rarely like that. Deal sizes, cost per lead, time to first contact and sales cycle length are all **skewed**: most values are small and a few are very large. A handful of large values pull the mean up, while the typical case stays where it was.

The **median** is the middle value after you sort the list. Half of the values are below it and half above. One huge order moves the mean a lot and the median barely at all. That is the whole point: the median answers "what does a normal case look like", the mean answers "what is the total divided evenly".

Both answers are useful, but for different decisions. The total matters for budgeting and revenue forecasts. The typical case matters for pricing, scripts, staffing and judging whether a channel works.

## Worked example 1: deal size with one big order

Illustrative example. A furniture workshop closed 10 deals in a month (amounts in million soums):

| Deal | Amount |
|---|---|
| 1–2 | 3.0, 3.5 |
| 3–5 | 4.0, 4.0, 4.5 |
| 6–9 | 5.0, 5.0, 5.5, 6.0 |
| 10 | 60.0 (an office fit-out) |

- Sum: 100.5 million, so the **mean is 10.05 million**.
- Sorted, the 5th and 6th values are 4.5 and 5.0, so the **median is 4.75 million**.

Nine deals out of ten are below 6 million, yet the mean says 10. If the owner uses 10 million to calculate the acceptable cost per customer, marketing will overspend by about two times on every ordinary client. If the owner uses 4.75 million and ignores the office project, he misses that a B2B segment exists and may deserve its own campaign.

The right move is to report both and split the outlier into its own line: "retail: median 4.75 million, 9 deals; corporate: 1 deal, 60 million". This connects directly to [average order value](/en/blog/average-order-value-aov/), where the same trap appears in shop receipts.

## Worked example 2: averaging CPLs is not the blended CPL

A very common reporting error is to average ratios. Illustrative example, three campaigns in one month:

| Campaign | Spend, soums | Leads | CPL, soums |
|---|---|---|---|
| A | 2,000,000 | 100 | 20,000 |
| B | 500,000 | 5 | 100,000 |
| C | 1,000,000 | 40 | 25,000 |
| Total | 3,500,000 | 145 | ? |

The simple average of the three CPLs is (20,000 + 100,000 + 25,000) / 3 = **48,333 soums**. The real cost of a lead for the business is total spend divided by total leads: 3,500,000 / 145 = **24,138 soums**. The first number is twice as high because the tiny campaign B gets the same weight as campaign A, which bought twenty times more leads.

Rule: for any rate (CPL, CPC, conversion, CTR) the total is **sum of numerators divided by sum of denominators**, never an average of the rates. That is a weighted average, where the weight is the denominator. The same applies to conversion by manager or by branch. If you want to dig deeper into lead cost itself, see [cost per lead (CPL)](/en/blog/cost-per-lead-cpl-how-to-lower/).

## Worked example 3: response time and percentiles

Illustrative example. A sales team answered 200 leads in a week. The mean time to first call is 41 minutes, the median is 9 minutes. Which one is true? Both, and neither is enough. The median says a typical lead is handled fast. The mean says something is dragging the total up. The **90th percentile** (p90) tells you what: 10% of leads waited more than 2 hours and 40 minutes, mostly those that came in after 19:00.

Percentiles describe the tail, and the tail is often where money is lost. A lead that waits three hours has often already talked to someone else. For service standards, set the target on a percentile, not on the mean: for example "90% of leads get a reply within 30 minutes" (Level Marketing's own rule is to reply to leads within 30 minutes). A mean of 20 minutes can hide dozens of leads that never got a call.

## Which measure to use: a decision table

| Question you are answering | Use | Why |
|---|---|---|
| How much revenue will 100 customers bring? | Mean | Totals scale with the mean |
| What does a typical deal or receipt look like? | Median | Not moved by rare giants |
| What is our CPL / conversion across campaigns? | Weighted average (sum ÷ sum) | Gives each campaign its real weight |
| Do we keep the service promise? | Percentiles (p75, p90) | Shows the slow tail |
| Did the typical result change after a test? | Median plus mean | Separates a shift from one outlier |
| Noisy daily data with rare spikes | Trimmed mean (drop top and bottom 5–10%) | Keeps most data, removes extremes |

A simple warning sign: if the mean is more than about 1.3 times the median, the data is skewed enough that a single number is misleading. Show both, and look at the largest values one by one.

## Where marketing reports usually go wrong

- **Daily averages of averages.** A dashboard shows the "average CPL for the month" as the mean of 30 daily CPLs. Days with 2 leads count as much as days with 40. Recalculate from monthly totals.
- **Mixing segments.** Retail and wholesale, Tashkent and regions, new and repeat clients in one mean. Split first, then average inside each group.
- **Reporting the mean of a short period.** With 8 deals, one large deal changes everything. Show the list of deals instead of a statistic.
- **Removing outliers silently.** Excluding the 60 million order to make the chart "cleaner" hides real business. Move it to a separate line, do not delete it.
- **Comparing a mean with a median.** Last month's mean against this month's median looks like a drop that never happened. Fix the measure in the report template.
- **No count next to the number.** "Median deal 4.75 million" needs "n = 9" beside it. Without the count, nobody knows how much to trust it.

A good [advertising report](/en/blog/what-an-ad-report-should-include/) shows totals, the right type of average and the count in the same row.

## How to calculate it in a spreadsheet

In Google Sheets or Excel you do not need anything special:

- Mean: `=AVERAGE(range)`
- Median: `=MEDIAN(range)`
- Percentile: `=PERCENTILE(range, 0.9)` for p90
- Weighted CPL: `=SUM(spend)/SUM(leads)`
- Trimmed mean: `=TRIMMEAN(range, 0.1)` drops 10% of values in total, half from each end

Put the median and the count next to every average on your [marketing dashboard](/en/blog/marketing-dashboard/), and add a small histogram for deal size once a quarter. A histogram shows at a glance whether you have one market or two.

## Questions and answers

### Should I stop using the average altogether?

No. The mean is the correct measure for totals: revenue forecast, budget, stock. The problem is using it to describe a "typical" customer or campaign. Keep both and label which question each one answers.

### How many data points do I need for a median to be meaningful?

There is no magic number, but with fewer than 10–15 values any statistic is fragile. Show the raw list, and wait for more data before making a pricing or budget decision on the median alone.

### Is it fine to remove outliers before analysis?

Remove only errors: test leads, duplicates, wrong currency, a deal entered with an extra zero. Real but rare events, like a large corporate order, stay in the data as a separate segment. Deleting them makes reports look stable and hides opportunities.

### What about comparing two campaigns: mean or median?

For rates, compare weighted totals and check whether the difference is bigger than random noise; our guide to [statistical significance](/en/blog/statistical-significance/) explains how. For values per deal, compare medians and look at the spread, not only the centre.

## Conclusion

The average is not wrong, it is just often used for the wrong question. Use the mean for totals, the median for the typical case, weighted averages for rates and percentiles for service standards, and always show the count. If your reports still mix these up, Level Marketing can review them during a free audit and show which numbers your decisions should rest on.

## More on this topic

- [Average order value (AOV): formula, median and how to raise it](/en/blog/average-order-value-aov/)
- [Statistical significance in marketing tests, in plain words](/en/blog/statistical-significance/)
- [Correlation vs causation: 5 traps in marketing decisions](/en/blog/correlation-vs-causation/)
