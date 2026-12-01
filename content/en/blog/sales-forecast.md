---
title: Sales forecasting: pipeline, run-rate and seasonality
description: Three ways to forecast sales: a pipeline-weighted forecast, run-rate and a lead-based model, plus a seasonality adjustment, a worked example and an accuracy check.
date: 2026-12-01
slug: sales-forecast
type: article
tags: sales forecast, sales pipeline, seasonality, sales plan, CRM
key: sotuv-prognozi
rubric: sotuv
---

A plan says "how much we want to sell"; a forecast says "how much we will sell if things stay as they are". The gap between the two is the most useful signal an owner can get: it lets you decide on ads, staffing or purchasing early instead of waiting for the month to end. In small businesses the forecast is often replaced by "it'll be like last month". Below are three more accurate methods, a seasonality adjustment and a way to check how well your forecast held up.

## Plan vs forecast: what's the difference

A [sales plan](/en/blog/sales-plan/) starts from the goal: from the revenue you need, you work back to the number of leads. A forecast starts from facts: how many deals are in the pipeline now, how many leads are coming in, what conversion you usually get. Put them side by side:

- if the forecast is more than 10% below plan — act now (boost ads, rework old leads, refresh the offer);
- if the forecast is well above plan — check whether production, stock and staff can cope.

You need at least six months of clean CRM data: which stage each deal is in, when it was created, when it was closed, and its amount.

## Method 1: pipeline-weighted forecast

This method works with the deals you already have. Each stage gets a probability — the share of deals that reached that stage and eventually closed as a sale. Calculate it from your own data, not by feel: if 200 deals reached "price sent" over six months and 80 were won, the probability is 40%.

Formula: **forecast = Σ (number of deals × average amount × stage probability)**.

Key rule: count only deals that can realistically close within the forecast period. If your average sales cycle is 30 days, a deal created yesterday will not fully land in this month. The basics of stages are covered in [what a sales funnel is](/en/blog/what-is-a-sales-funnel/).

The weak spot is that this method depends on how honestly reps keep the CRM. If "dead" deals sit in "negotiation" for months, the forecast inflates. So exclude deals with no activity for more than 60 days, or require reps to close them.

## Method 2: run-rate — the current pace

Run-rate stretches the sales pace of the days already passed across the whole month. Formula: **forecast = month-to-date revenue ÷ working days passed × working days in the month**.

For example, 300 million soums sold in 12 working days, with 24 working days in the month, gives a forecast of 600 million.

Run-rate is simple and great for a quick check within the month. But it misleads in two cases:

- when sales pile up at month end (B2B, end-of-month payments) — the early-month forecast is too low;
- in months with holidays or promotions — one strong week makes the whole month look rosy.

So compare run-rate with the daily distribution of past months: what share of revenue usually comes in the first half?

## Method 3: lead-based model

The third method counts sales that are not yet in the pipeline. Formula: **forecast = expected leads × lead-to-sale conversion × average order × share closing in this period**.

The last multiplier is often forgotten. If a lead takes three weeks on average to become a sale, not all of a month's leads turn into sales that same month — some roll over to the next. Find that share in your CRM: what percentage of sales from a month's leads closed within the same month.

Expected leads come from your ad budget and cost per lead. Take [conversion rate](/en/blog/what-is-conversion-rate/) as the average of the last three months — a single month can be a fluke.

In practice the most reliable forecast is the sum of methods 1 and 3: expected sales from existing deals plus sales from new leads closing this month. Run-rate stays as your in-month check.

## Seasonality adjustment

In Uzbekistan many businesses feel the season strongly: wedding season, Ramadan and the Eid holidays, back-to-school, New Year, the summer slowdown. We mapped the seasons in [marketing calendar 2027](/en/blog/marketing-calendar-2027-uzbekistan/).

A seasonality index is calculated as: **month index = sales in the month ÷ average monthly sales for the year**. With two years of data, average the two indices. The table below is an illustrative example.

| Month | Year 1 sales, mln soums | Index |
|---|---|---|
| January | 510 | 0.85 |
| March | 540 | 0.90 |
| June | 480 | 0.80 |
| September | 660 | 1.10 |
| December | 780 | 1.30 |
| Annual average | 600 | 1.00 |

The index fits neatly into the lead-based model: "a normal month brings 800 leads, January's index is 0.85, so we expect 680". Apply it only to the season-dependent part: it does not affect deals already in the pipeline. What to do with ads in weak months is covered in [advertising in the low season](/en/blog/advertising-in-low-season/).

## Worked example

Illustrative example. A kitchen furniture manufacturer is forecasting January. Average order is 20 million soums; a lead takes 25 days on average to become a sale.

**Existing deals (method 1):**

| Stage | Deals | Average amount | Probability | Expected revenue |
|---|---|---|---|---|
| Measurement done | 30 | 20 mln | 20% | 120 mln |
| Design and price sent | 20 | 20 mln | 40% | 160 mln |
| Agreed, awaiting prepayment | 10 | 20 mln | 80% | 160 mln |
| Total | 60 | | | 440 mln |

**New leads (method 3):** a normal month brings 800 leads; January index 0.85 → 680. Lead-to-sale conversion 5%, share closing in the same month 40%. Calculation: 680 × 5% × 40% = 13.6 sales × 20 mln = 272 million soums.

**Forecast:** 440 + 272 = 712 million soums.

**Cross-check:** last January brought 600 million, annual growth is about 15% — that gives 690 million. The two approaches are close, so the forecast is credible. If they differed by more than 20%, the first thing to check would be dead deals in the CRM and the conversion calculation.

If the January plan is 800 million soums, the gap is about 90 million (4–5 sales). Closing it needs decisions in the second half of December: for example, a call-back round to the 30 clients at "measurement done" and planning the ad budget for early January.

## Checking forecast accuracy

A forecast is only useful if you check it. At the end of each month, record both numbers and calculate the error: **error = |actual − forecast| ÷ actual**. The table is an illustrative example.

| Month | Forecast, mln | Actual, mln | Error | Direction |
|---|---|---|---|---|
| July | 640 | 610 | 4.9% | Over |
| August | 700 | 620 | 12.9% | Over |
| September | 680 | 655 | 3.8% | Over |
| October | 720 | 690 | 4.3% | Over |
| November | 760 | 700 | 8.6% | Over |

An average error of 6.9% is a good result for a small business (within ±10% is a realistic target for a monthly forecast). But notice something else: the forecast was above actual in all five months. That is systematic optimism — stage probabilities are probably out of date, or reps are not closing deals on time. The fix: recalculate probabilities from the last six months and clean out inactive deals.

## Common mistakes

- **Mixing up forecast and plan.** A forecast is not there to please the boss. If reps inflate it to "look good", it becomes useless.
- **Guessing stage probabilities.** The default percentages in a CRM template may not fit your business.
- **Ignoring the sales cycle.** Leads that arrive at month end will not show up in this month's sales.
- **A single number.** Build three scenarios — pessimistic, base, optimistic — for example by moving conversion one point up or down.
- **Never checking accuracy.** If you don't record the error, the forecast never improves.

## Questions and answers

### How often should the forecast be updated?

Build the monthly forecast at the start of the month and update it weekly, watching run-rate and pipeline changes — weekly [sales reports](/en/blog/sales-reports/) are the natural basis for that. Quarterly and annual forecasts can be updated once a month.

### Can I forecast without a CRM?

Roughly, yes: from the same month last year, the growth rate and seasonality. But a pipeline forecast needs deal stages and dates; you can keep those in Excel too, as long as you are disciplined.

### What if the business is new and has no data?

Start with the lead-based model: planned ad budget, expected cost per lead and a cautious conversion rate. The error will be large in the first two or three months — that's normal; what matters is correcting the model with real numbers every month.

### Who should build the forecast?

The head of sales, but the numbers come from the CRM, not from reps' verbal estimates. The owner compares the forecast with the plan and makes the decisions.

## Conclusion

A good sales forecast has three parts — deals in the pipeline, new leads and a seasonality adjustment — plus a monthly accuracy check. It lets a manager act without waiting for month end. If your forecast shows a shortage of leads, start with Level Marketing's free audit — together we will work out how many leads, and of what quality, your ads can deliver.

## More on this topic

- [Sales plan: how to build one from a revenue target back to leads](/en/blog/sales-plan/)
- [Marketing calendar 2027: holidays and sales seasons in Uzbekistan](/en/blog/marketing-calendar-2027-uzbekistan/)
- [What a sales funnel is, in plain words](/en/blog/what-is-a-sales-funnel/)
