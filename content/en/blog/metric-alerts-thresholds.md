---
title: Metric alerts: thresholds for CPL, leads and conversion
description: How to take a normal range from history, which thresholds to set for CPL, lead volume, conversion and response time, who reacts, and simple alerts in Google Sheets.
date: 2026-12-01
slug: metric-alerts-thresholds
type: article
tags: analytics, CPL, alerts, Google Sheets, KPI
key: metrikalar-ogohlantirishlari
rubric: biznes
---

In many businesses a problem only shows up in the monthly report: the cost per lead doubled three weeks ago, and the website form was broken for five days. An alert system removes that delay. Each important number gets a "normal" range, and when the number leaves it, a named person starts a named check. Below: how to take thresholds from history, which metrics to watch and how to build it all in a simple spreadsheet.

## Why an alert is not a dashboard

A dashboard answers questions, but someone has to open it. An alert arrives on its own, and only when something unusual happens. So they do different jobs:

- **Dashboard** — to understand the situation: trends, channels, plan vs actual.
- **Alert** — to act fast: "something broke today, who checks it".

A good alert meets three conditions: it is rare (otherwise people stop looking), it goes to one specific person, and it comes with the first step written down. "CPL went up" is useless. "CPL above 55,000 soums two days in a row — the media buyer checks payment, ad review status and creative frequency" works.

## Taking the normal range from history

Don't set thresholds by gut feeling. Take the last 8–12 weeks of data and calculate a range from it. Use the median and percentiles, not the average, because one strange day distorts the average. More on that in [average vs median](/en/blog/average-vs-median/).

A simple method:

1. Record the metric for each day or week (for example, daily CPL).
2. Find the median — the "usual" value.
3. Find the 10th and 90th percentiles — the "normal" corridor. About 80% of days fall inside it.
4. Yellow threshold = the 90th percentile (on the bad side). Red threshold = the median plus twice the distance from the median to the 90th percentile.

Two corrections matter. First, weekdays: if weekends bring fewer leads, don't compare Sunday with Monday; calculate each day type separately or work with weekly numbers. Second, season: before holidays or in the summer dip the corridor moves. If you have a [seasonality index](/en/blog/seasonality-index/), multiply the thresholds by it.

## Which metrics need thresholds

Don't put an alert on everything. Four or five metrics are enough for a small or mid-sized business:

| Metric | Period | When to signal | Who reacts | First check |
|---|---|---|---|---|
| CPL (cost per lead) | daily, 2 days in a row | above 90th percentile | Media buyer | Payment, ad review, frequency, audience |
| Lead volume | daily | below 10th percentile or zero | Media buyer + admin | Form, website, integration, budget |
| Lead-to-sale conversion | weekly | 30% below median | Head of sales | Lead quality, manager, price |
| First response time | daily | above the standard | Head of sales | Shift, queue, notifications |
| Daily spend | daily | ±25% from plan | Media buyer | Budget settings, campaign status |

A few notes:

- **CPL** for a single day is noisy, so signal on the "two days in a row" rule. On the metric itself: [cost per lead and how to lower it](/en/blog/cost-per-lead-cpl-how-to-lower/).
- **Zero leads** is the most important alert. Usually the cause is not the ads but something technical: the form, the integration or the CRM. If the ad account shows leads and the CRM doesn't, use the checklist in [Ads Manager leads vs CRM](/en/blog/ad-leads-vs-crm-mismatch/).
- **Conversion** jumps around at small numbers. With 15 leads a week, the gap between 2 and 4 sales can be pure chance. For conversion, use a period with at least 30–50 leads.
- **Response time** comes from a standard, not from history. At Level Marketing, for example, the rule is to reply to a lead within 30 minutes. Why it matters for sales: [lead response time](/en/blog/lead-response-time/).

## Illustrative example: calculating a CPL threshold

Illustrative example. A training centre recorded its daily CPL for 10 weeks. From the sorted values:

- median: 38,000 soums;
- 10th percentile: 31,000 soums;
- 90th percentile: 47,000 soums.

Thresholds:

- **Green:** up to 47,000 soums — no action.
- **Yellow:** above 47,000 two days in a row — the media buyer writes down the cause by end of day.
- **Red:** above 38,000 + 2 × (47,000 – 38,000) = 56,000 soums — action the same day: swap the creative or rework the campaign.

For lead volume: the daily median is 24, the 10th percentile is 15. Rules: fewer than 15 is yellow; fewer than 8, or no leads at all by 2 p.m., is red, and the form and integration are checked immediately.

Now in money. At 900,000 soums of spend per day, if CPL rises from 38,000 to 56,000, you get about 16 leads instead of 24. If this runs for 10 days unnoticed until the report, about 80 leads are lost. At a 10% lead-to-sale rate, that is 8 sales. One alert rule cuts that loss down to a day or two.

## Who reacts and how

Half of an alert is technology, half is routine. For each rule, write down three things:

- **Owner.** One person, not a group. "The marketing team" means nobody.
- **Deadline.** Yellow — a comment by end of day. Red — first action within 2 hours.
- **First three checks.** For zero leads, for example: (1) fill in the website form yourself; (2) check campaign and payment status in the ad account; (3) check whether the test lead reached the integration and the CRM.

When an alert is closed, write the cause in one line: "card limit", "creative fatigue", "public holiday". After a month this log becomes the most useful document you have: you can see which problems keep coming back and fix them at the system level.

## Simple alerts in Google Sheets

You don't need a special service. One sheet is enough:

| Column | Content |
|---|---|
| A | Date |
| B | Spend |
| C | Leads |
| D | CPL = B / C |
| E | Median (last 70 days) |
| F | 90th percentile |
| G | Status: "green / yellow / red" |

The idea of the formulas: column E uses `MEDIAN` over the last 70 rows, column F uses `PERCENTILE` with 0.9, column G uses `IF` for the status. Then conditional formatting colours the yellow and red cells. The owner looks at one column in the morning — it takes five seconds.

The next step is an automatic message. With Apps Script, Google Sheets can send an email when the status turns red; sending a Telegram message through a bot is also not hard technically. But run it manually for a month first: that is how you find out whether the thresholds are right.

The data source matters. Ideally CPL comes from the ad account and lead volume from the CRM: if the ad account shows leads and the CRM doesn't, that is an alert in itself.

## Common mistakes

- **Too many rules.** Ten messages a day and nobody reads them after a week. Start with five.
- **Absolute thresholds.** "CPL above 50,000 is bad" ignores the season. Take the range from history and update it every quarter.
- **Reacting to one day of noise.** CPL rises for a day, the campaign is switched off, learning starts again. The two-day rule protects against nervous decisions.
- **No owner.** A message in a shared chat is seen by everyone and acted on by no one.
- **Only looking at the bad side.** If CPL suddenly drops and leads double, that is also a signal: often it means spam or the wrong audience. Check lead quality.

Which metrics are worth tracking at all, and which only look good, is covered in [what is a KPI](/en/blog/what-is-kpi/).

## Questions and answers

### How do I set a threshold with little history?

With less than 4 weeks of data, set a temporary threshold: planned CPL +30% is yellow, +60% is red. Add new data every week and switch to percentiles after 8 weeks.

### Are daily or weekly alerts better?

For technical failures (zero leads, spend stopped), daily or even intraday. For efficiency metrics (conversion, cost per sale), weekly, because daily numbers are too small.

### Aren't the ad platforms' own notifications enough?

Rules inside ad accounts only see their own platform. They don't know about CRM sales, response time or managers' work. Use them as an extra, but your main sheet should combine the ad account and the CRM.

### How often should thresholds be updated?

Once a quarter, or after a big change in the business: a new product, a price change, a new channel. An old threshold in a new situation gives false signals.

## Conclusion

Alerts are not complex software; they are agreements: a normal corridor taken from history, two threshold levels, a named owner and the first three checks. Once the system has run by hand for a month, automating it is easy. If your ad and CRM numbers are not yet in one place, start with Level Marketing's free audit: we will look together at which metrics to track and where data gets lost.

## More on this topic

- [Marketing dashboard: a one-page panel for business owners](/en/blog/marketing-dashboard/)
- [Analysing ad reports with AI: anomalies, CPL and decisions](/en/blog/ai-ad-report-analysis/)
- [Lead response time: how it affects sales](/en/blog/lead-response-time/)
