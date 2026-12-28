---
title: What is predictive analytics: example and methods
description: What predictive analytics is, which questions it answers, forecasting with averages and seasonality in a spreadsheet, a worked example and common mistakes.
date: 2026-12-25
slug: what-is-predictive-analytics
type: article
tags: predictive analytics, forecasting, data analysis, AI
key: bashoratli-analitika-nima
rubric: biznes
cohort: biz
---

Predictive analytics is estimating how likely future events are from past data. It gives a rough but grounded answer to questions such as “how much will we sell next month?”, “which customer may leave?” and “which lead will buy?”.

## Levels of analytics

Forecasting is one level.

| Type | Question | Example |
|---|---|---|
| Descriptive | What happened? | Last month’s sales |
| Diagnostic | Why? | Why leads fell |
| Predictive | What will happen? | Next month’s demand |
| Prescriptive | What should we do? | Budget split |

## Main methods

Start simple: averages and moving averages, a seasonal coefficient, regression (how price or ad budget relates to sales) and classification (will a lead buy). Complex AI models pay off only with a lot of data. A forecast function in Excel or Google Sheets is often enough.

## A worked example in soum

Illustrative: a learning centre had 120, 130 and 140 leads over three months. Average growth is 10, so expect about 150 next month. If 8 per cent pay and a course costs 1 200 000 soum:

| Measure | Calculation | Result |
|---|---|---|
| Leads | 140 + 10 | 150 |
| Payers | 150 × 8% | 12 |
| Revenue | 12 × 1 200 000 | 14 400 000 soum |

Seasons (September, holidays) can break the line, so compare the forecast with actual results every month using [plan versus actual analysis](/en/blog/plan-vs-actual-analysis/).

## Where it is used

Demand and stock planning, cash flow, customer churn, lead scoring and ad budgets. A good start is [cohort analysis](/en/blog/cohort-analysis/), which shows how customers return and gives a base for forecasting.

## Data quality decides it

A model cannot be better than its data. If CRM stages are left blank or managers tag leads differently, the forecast gets confused. Before starting, set rules: each lead has a source, date and outcome, rejection reasons come from a list and duplicates are merged. Work that way for a month and recalculate; this step often helps more than any model.

## From Level Marketing's experience: plan with numbers

We are a marketing agency in Tashkent, three years old, with more than 200 projects. In our six-step process the strategy is built as plan versus actual: we write the assumption first and compare it with the result later.

In our ad accounts the average lead cost in B2B and production is 1.89 dollars, 1.33 in the regions and 2.18 in Tashkent. Such figures can start a budget forecast but are no guarantee, since your product, price and sales team change outcomes. Our advice: treat the first month as a small test and update the forecast after it. [Request a free audit](/en/request/).

Show the forecast to the team; when sales adds its observations, the estimate improves.

Each month note the gap between forecast and reality and explain it in one sentence.

## Choosing a tool

Start with a spreadsheet. For large files, AI analysis tools such as [Julius AI](/en/blog/julius-ai-for-business/) let you question Excel and CSV data; still check the output and remove personal data before uploading.

## Forecasting mistakes

1. Quoting an exact number from little data.
2. Ignoring season and holidays.
3. Treating a promotion month as normal.
4. Never checking the forecast later.
5. Reading probability as a guarantee.

Give a range, “140–160 leads”, not one figure, so the risk of a decision is visible.

## Three scenarios

Make three versions instead of one number.

| Scenario | Leads | Payment share | Revenue (course 1.2 m) |
|---|---|---|---|
| Cautious | 130 | 7% | 10 920 000 soum |
| Middle | 150 | 8% | 14 400 000 soum |
| Good | 165 | 9% | 17 820 000 soum |

Figures are illustrative. Plan budget and staff on the cautious case and treat the good one as upside. Note each month which you are closest to.

## Which question to start with

Pick the most expensive uncertainty. In a shop it is stock, what will run out. In a service firm it is lead flow, whether managers are busy or idle. In a learning centre it is group fill. Write the question in one sentence, list the data needed to answer it and start collecting it if missing.

## Link the forecast to a decision

A forecast earns nothing by itself; it helps if it changes a choice. Write in advance: below 130 leads we change the ad text, above 165 we add a manager. Such rules shorten debate and let you steer by numbers.

## Who to involve

Forecasting is not only a marketer’s job. Sales knows lead quality, accounting knows when money arrives and the warehouse knows stock. A half-hour monthly review of the numbers together sharpens the estimate.

## Record assumptions

Next to each forecast write the assumption, date and data source. Later you can find which one failed and the team learns from it.

## Questions and answers

### Do I need a developer?

Not for a simple forecast; a spreadsheet and clean data are enough.

### How much history is needed?

At least a year shows seasonality, though three to six months give a start.

### Is a forecast always right?

No. It is a probability and fails when conditions change.

### Which data do I start with?

Date, lead source, amount and deal status.

## Conclusion

Predictive analytics moves decisions from guesses to data. Pick one question, calculate simply and check it monthly.

## More on this topic

- [Cohort analysis: a customer retention table in Google Sheets](/en/blog/cohort-analysis/)
- [Plan vs actual analysis in marketing: reading variance](/en/blog/plan-vs-actual-analysis/)
- [Julius AI: analysing Excel and CSV by chat, price and privacy](/en/blog/julius-ai-for-business/)
