---
title: How to track daily ad results in Excel: template, formulas
description: How to track daily ad results in Excel: the columns you need, CTR and cost-per-lead formulas, a filled example in Uzbek soums and a simple weekly review.
date: 2026-12-27
slug: how-to-track-daily-ad-results-in-excel
type: article
tags: ad tracking, Excel, cost per lead, analytics, sales
key: reklama-natijasini-excelda-kunlik-yuritish
rubric: sotuv
cohort: biz3
---

To track daily ad results in Excel, give each day and campaign one row with spend, impressions, clicks, leads, qualified leads and sales, then let formulas calculate cost per lead and cost per sale. The routine takes about ten minutes a day and shows which campaigns bring money.

## Which columns the sheet needs

Three groups of columns are enough: figures from the ad account, figures from the sales team and calculated formulas. The longer the sheet, the sooner people stop filling it in.

| Column | What to enter | Source |
|---|---|---|
| A. Date | as 2026-12-21 | manual |
| B. Campaign | same name as in the ad account | ad account |
| C. Spend, UZS | cost for that day | ad account |
| D. Impressions | times shown | ad account |
| E. Clicks | link clicks | ad account |
| F. Leads | forms, calls, direct messages | ad account and CRM |
| G. Qualified leads | answered and suitable | sales manager |
| H. Sales | people who paid | CRM or till |
| I. Revenue, UZS | money from those leads | CRM or till |

Meta Ads Manager data can be exported to a file; the steps are in the [Meta Business Help Center](https://www.facebook.com/business/help/205067636197240) (as of December 2026), and the export window shows the available formats. If copying by hand keeps producing mistakes, use the export.

## Formulas for CTR, cost per lead and cost per sale

Every metric is a simple division, protected against dividing by zero. For row 2:

| Metric | Formula | What it tells you |
|---|---|---|
| CTR | =IFERROR(E2/D2, 0) | share of viewers who clicked |
| CPC | =IFERROR(C2/E2, "") | cost of one click |
| CPL | =IFERROR(C2/F2, "") | cost of one lead |
| Qualified CPL | =IFERROR(C2/G2, "") | cost of a genuinely interested person |
| Cost per sale | =IFERROR(C2/H2, "") | ad money spent per buyer |

Cost columns return a blank, so that a day with no sales does not look like the cheapest one at zero cost. Format the CTR column as a percentage. Whether arguments are separated by a comma or a semicolon depends on your regional settings. The function returns your fallback value instead of an error: see the [IFERROR reference](https://support.microsoft.com/en-us/office/iferror-function-c526fd07-caeb-47b8-8bb6-63f3e417f611). With several campaigns, build weekly totals by campaign and date with [SUMIFS](https://support.microsoft.com/en-us/office/sumifs-function-c9e748f5-7ea7-455d-9406-611cebce642b).

## A filled example: one week of ads

The figures below are an illustrative example: a learning centre in Tashkent ran ads for five days.

| Day | Spend, UZS | Impressions | Clicks | Leads | Qualified | Sales | CPL, UZS |
|---|---|---|---|---|---|---|---|
| Mon | 250,000 | 12,000 | 180 | 12 | 7 | 1 | 20,833 |
| Tue | 260,000 | 12,500 | 175 | 10 | 5 | 1 | 26,000 |
| Wed | 240,000 | 11,000 | 170 | 15 | 9 | 2 | 16,000 |
| Thu | 255,000 | 12,200 | 165 | 8 | 3 | 0 | 31,875 |
| Fri | 270,000 | 13,000 | 195 | 14 | 8 | 2 | 19,286 |
| Total | 1,275,000 | 60,700 | 885 | 59 | 32 | 6 | 21,610 |

For the week, CTR is 1.46%, a qualified lead costs UZS 39,844 and a sale costs UZS 212,500. In the total row, do not average the daily CPL values: divide total spend by total leads.

## From Level Marketing's experience: read numbers against a plan

Level Marketing is a marketing agency in Tashkent with more than 25 specialists and over $700,000 of ad budgets managed in Meta ad accounts. Our process has six steps, strategy is set out as plan versus actual, and the monthly report is presented in person at the client's office.

The practical advice that follows: add a plan column to the daily sheet. Average cost per lead across our ad accounts differs a lot between niches:

| Niche | Average CPL |
|---|---|
| Education | $1.59 |
| Clinics | $0.49 |
| Furniture and interior | $4.39 |

These are lead-form advertising numbers, not sales. Set your plan from your own actual CPL last month and treat the table only as a rough reference. If you want us to look at your tracking, [request a free audit](/en/request/).

## The daily and weekly routine

Daily entries collect the data; make decisions at a weekly review.

1. Each morning, record yesterday, because today's figures are incomplete.
2. Get the number of qualified leads from the sales manager and define "qualified" in advance.
3. If a sale happens later, record it against the date the lead arrived.
4. Once a week, sort campaigns by cost per qualified lead.
5. Note changes in a comment column: when the creative, budget or audience changed.

## Common mistakes

The most expensive mistake is choosing a campaign on cheap leads alone. In the example, Thursday cost UZS 31,875 per lead with no sales, while Wednesday cost UZS 16,000 with two, yet one day is too little to judge. Three more mistakes: mixing dollars and soums in one column, spelling a campaign name differently, and typing a number over a formula. If you pay for ads in dollars, add an exchange rate column using the [Central Bank rate](https://cbu.uz/).

What a monthly report should contain is covered in [the numbers an ad report needs](/en/blog/what-an-ad-report-should-include/), and ways to make leads cheaper are in the guide to [lowering cost per lead](/en/blog/cost-per-lead-cpl-how-to-lower/).

## Questions and answers

### Can I use Google Sheets instead of Excel?

Yes. The formulas work similarly and it is easier for you and the sales manager to fill in one file together. See [Google Sheets for marketers](/en/blog/google-sheets-for-marketers/).

### Should every ad have its own row?

Campaign level is enough for the daily sheet. Compare individual ads and creatives once a week on a separate tab.

### Who enters the sales figures?

The sales team. A marketer should not guess them; if you use a CRM, keep the lead source there.

### How many days before I can draw a conclusion?

It depends on spend and on how long a sale takes. When sales are few, do not judge a campaign on one or two of them; look at qualified lead cost as well.

## Conclusion

Open the sheet today: nine columns, five formulas and one responsible person. After a week you will see which campaign brings qualified leads. For help with the numbers, [ask for a free audit](/en/request/).

## More on this topic

- [What an advertising report should include](/en/blog/what-an-ad-report-should-include/)
- [Analysing ad reports with AI: anomalies, CPL and decisions](/en/blog/ai-ad-report-analysis/)
- [Google Sheets for marketers: 6 tools around one leads table](/en/blog/google-sheets-for-marketers/)
