---
title: Conversion lag: why this month's ads pay off next month
description: Conversion lag explained: why this month's ads bring money next month, how to measure days from lead to sale, adjust your reports and avoid cutting campaigns too early.
date: 2026-12-01
slug: conversion-lag
type: article
tags: conversion, ad analytics, CRM, reporting, CAC
key: konversiya-kechikishi
rubric: target
---

The month-end report arrives: 16 million soums spent on ads, and only a handful of sales. The owner wants the campaign switched off, and then next month the November leads start buying one after another. That is conversion lag: the lead arrives today, the money arrives days or weeks later. Here is how to measure the lag, how to adjust your reports and which rules keep you from cutting a good campaign too early.

## What conversion lag is

Conversion lag is the time between the ad interaction (a click, a form submission) and the sale. In most businesses it is not zero:

- furniture, renovation, real estate — the customer decides after a measurement visit, a quote and a family discussion;
- training centers — people wait for a new group to start;
- clinics — a consultation first, treatment later;
- B2B — proposal, approval, contract, payment.

When the lag is long, the month-end report always shows an **incomplete** number. Leads from the last days of the month have not had time to decide. As a result the latest months always look worse, and older months "improve" over time.

## How ad platforms handle it

Platforms have lag too, and you need to know their rules:

- Google Ads records a conversion [on the date of the ad interaction, not the date of the conversion](https://support.google.com/google-ads/answer/7457111?hl=en-GB). That is why last week's numbers keep growing for several days.
- The Google Ads conversion window is [30 days by default and can be set from 1 to 90 days](https://support.google.com/google-ads/answer/3123169?hl=en). A sale outside the window is not credited to the ad.
- Google Ads reports have a [«Days to conversion» segment](https://support.google.com/google-ads/answer/6239119?hl=en) that shows how many days passed between the click and the conversion.
- In Meta the result depends on the attribution window — see [Meta attribution window](/en/blog/meta-attribution-window/).

For setup details, read [Google Ads conversion tracking](/en/blog/google-ads-conversion-tracking/). But the biggest lag lives not in the platform but **in your CRM**: a form lead becomes a "result" in the ad account instantly, while the sale shows up in the CRM weeks later.

## Measuring lag in your CRM

You need two dates: when the lead was created and when the deal was won (payment received). If your CRM stores both, the calculation is simple.

1. Export won deals for the last 6–12 months: source, lead date, payment date.
2. For each deal compute the difference in days: payment date − lead date.
3. Find the median and the 80th percentile. The median is the "typical" customer; the 80th percentile is the time within which 80% of sales close.
4. Build a cumulative curve: what share of all won deals closed within 7, 14, 30, 60 and 90 days.
5. Do this separately by source and product: hot search traffic closes faster, cold audiences more slowly.

Do not use the average: a few 200-day deals will distort it. Also flag deals with no lead date or with a payment date earlier than the lead date — these are data entry errors to fix or exclude, or the curve will be wrong. We cover sales cycles in more depth in [sales cycle length](/en/blog/sales-cycle-length/).

### A lag curve (illustrative example)

For a company making furniture to order:

| Days after the lead | Deals closed in the period | Cumulative share |
|---|---|---|
| 0–7 | 30% | 30% |
| 8–14 | 25% | 55% |
| 15–30 | 20% | 75% |
| 31–60 | 20% | 95% |
| 61–90 | 5% | 100% |

Here the median is about 12 days, and the 80th percentile is beyond 30 days. So a month's sales keep arriving for at least another month after the lead flow stops.

## Worked example: how CAC "lies" (illustrative example)

In November the company got 400 leads at a CPL of 40,000 soums, a budget of 16 million soums. Historically 10% of leads buy, so 40 sales are expected in the end. The target CAC is up to 600,000 soums.

On 30 November the report shows 20 sales. CAC = 16,000,000 / 20 = 800,000 soums — above target. The urge is to switch the campaign off. Now split the leads by week and by "age":

| Lead week | Leads | Lead age, days | Expected cumulative share | Sales so far | Projected sales |
|---|---|---|---|---|---|
| 1–7 Nov | 100 | ~26 | 70% | 7 | 10.0 |
| 8–14 Nov | 100 | ~19 | 61% | 6 | 9.8 |
| 15–21 Nov | 100 | ~12 | 48% | 5 | 10.4 |
| 22–30 Nov | 100 | ~5 | 21% | 2 | 9.5 |
| Total | 400 | | | 20 | ≈ 40 |

Projected sales = sales so far / expected cumulative share. The result: expected CAC ≈ 16,000,000 / 40 = 400,000 soums — well below target. The campaign is working; the report was simply read too early.

## How to adjust your reports

### Tie each sale to the lead's month

There are two different counts: "how many sales happened in November" and "how many sales came from November's leads". To judge ads you need the second — the logic of [cohort analysis](/en/blog/cohort-analysis/). Each month's leads are a row; the columns show sales after 7, 14, 30 and 60 days.

### Separate mature and immature months

A month whose leads are older than the 80th percentile of the lag is mature, and its numbers are nearly final. The latest month is immature: show it with a projection and a clear label.

### Add early signals

When sales come late, make decisions on intermediate metrics: share of qualified leads, measurement visits booked, people who showed up for a meeting. These arrive before the sale and historically track it. More in [micro-conversions](/en/blog/micro-conversions/).

### Send sales back to the ad platform

When CRM sales flow back into the ad system, the algorithm gets better at finding real buyers. For Meta this is done with [offline conversions](/en/blog/meta-offline-conversions/).

For a general list of what belongs in a report, see [what an advertising report should include](/en/blog/what-an-ad-report-should-include/).

## Rules to avoid cutting a campaign too early

- **Decision date = 80th percentile of the lag.** Make the final call only after most leads have "matured".
- **Early decisions only on early signals.** In the first weeks watch CPL and the share of qualified leads, not CAC.
- **Judge budget changes with the lag too.** The result of the week you raised the budget shows up weeks later.
- **Account for seasonality.** December leads often close in January; judging December by December sales is a mistake.
- **Refresh the coefficients.** Recalculate the lag curve every quarter: when your sales process changes, so does the curve.

## Calculating lag in Google Sheets

You do not need a complex system — a CRM export and one sheet are enough.

| Column | Content | Formula or source |
|---|---|---|
| A | Lead date | CRM export |
| B | Payment date | CRM export |
| C | Source | CRM export |
| D | Lag, days | =B2-A2 |
| E | Lead month | =TEXT(A2,"yyyy-mm") |

Then on a separate tab:

- median — =MEDIAN(D:D), 80th percentile — =PERCENTILE(D:D,0.8);
- share closed within 7 days — =COUNTIF(D:D,"<=7")/COUNT(D:D), and the same for 14, 30, 60 and 90 days;
- median by source — with FILTER or a pivot table.

The separator in formulas (comma or semicolon) depends on your spreadsheet's locale settings. Updating this sheet once a month takes 15–20 minutes.

## Can you shorten the lag?

Part of the lag is the customer's natural decision time, but part of it is created by the business itself. In many cases a faster first reply to the lead, easy booking of a measurement visit or consultation, and a clear offer deadline speed up the decision. Recalculate the curve after each change: if the median gets shorter, money comes back sooner and your ad budget turns over faster.

## Questions and answers

### How much data do I need to measure lag?

At least 50–100 won deals, ideally covering 6–12 months. With fewer, the curve is a rough estimate — use it only as a guide.

### What if my lag is short?

If 80% of sales close within a few days (an online store or food delivery, for example), lag barely affects the monthly report. Just keep an eye on the last few days of each month.

### How far can I trust the projection?

The projection assumes the historical curve repeats. If price, offer or the sales team change, the error grows. So next month, compare the projection with actual sales.

### Which date should the report use?

For finance, the payment date; for judging ads, the lead date. Mixing them is a mistake: keep two tables side by side.

## Conclusion

Conversion lag does not hide your ad results — it only delays them. Store lead and payment dates in the CRM, build a lag curve, read months by lead month and make the final call once leads have matured. If you want to check whether your reports account for lag, book a free audit with Level Marketing.

## More on this topic

- [Meta attribution window: how to read results in your report](/en/blog/meta-attribution-window/)
- [Micro-conversions: how to judge ads when sales are few](/en/blog/micro-conversions/)
- [CAC payback period: how many months to earn back a customer](/en/blog/cac-payback-period/)
