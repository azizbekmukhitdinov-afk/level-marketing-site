---
title: DataLens explained: a marketing dashboard from Google Sheets
description: What Yandex DataLens is, what it connects to and how to build a spend, leads and CPL dashboard from a Google Sheet in 6 steps. Compared with Looker Studio.
date: 2026-12-12
slug: datalens-for-business
type: article
tags: datalens, yandex datalens, dashboard, google sheets, marketing report
key: datalens-biznes-uchun
rubric: biznes
---

DataLens is Yandex Cloud's BI service: it builds charts and dashboards from spreadsheets, databases and Yandex Metrica. Yandex's pricing page says it is free for individual users, while teams pay per seat. For a marketer it does one main job: show ad spend, leads and cost per lead on a single page.

## What DataLens is and who makes it

DataLens is a product inside Yandex Cloud (documentation at yandex.cloud/en/docs/datalens). It works in three layers: a connection, a dataset, and charts with a dashboard. You connect to a source, describe the fields (spend, leads, campaign), then draw charts.

According to the official documentation the connection types include Google Sheets, Yandex Metrica, ClickHouse, PostgreSQL and files (CSV). An uploaded CSV is limited to 200 MB (as of December 2026, yandex.cloud/en/docs/datalens/concepts/limits). There is also an open-source version (datalens open source) that you can install on your own server, but that needs a developer. Check its current state at github.com/datalens-tech.

## How much DataLens costs

The Yandex Cloud pricing page says DataLens is free for individual users, and teams are billed by the number of seats, one seat per user. New customers get a 15-day trial of team access, extended to 30 days when a billing account is linked. Private embedded charts have a limit of 2,000 queries per seat per month.

The page describes pricing through the seat model, not through "Community" and "Business" names, so we do not compare by those names. The exact sum and whether you can pay from Uzbekistan depend on the region: open the Yandex Cloud pricing page and check the payment methods yourself. We do not promise that payment will work.

## DataLens login: signing in from Uzbekistan

DataLens login needs a Yandex account. In Yandex Cloud you create an organization, and one DataLens instance is tied to an organization or a cloud. We found nothing definite in the official documents about registration and payment specifically from Uzbekistan. Start with the free individual mode and decide about a team plan after checking.

## DataLens AI: what Neuroanalyst does

The documentation mentions "Neuroanalyst", which helps analyse chart data. The limits are official: 2,000 queries per month for an authorised user and 10,000 queries per month per instance for unauthorised objects (embedded, public). What exactly it analyses and in which languages changes often, so read the documentation before use. We found no official confirmation for "datalens mcp", so we do not write about it.

## Step by step: a marketing dashboard from a Google Sheet

Goal: spend, leads and cost per lead (CPL) by campaign on one page.

**Step 1. Prepare the sheet.** One row is one day and one campaign:

| date | campaign | channel | spend_usd | leads |
|---|---|---|---|---|
| 2026-12-01 | Kurs_A | Meta | 12 | 9 |
| 2026-12-01 | Kurs_B | Meta | 8 | 3 |
| 2026-12-02 | Kurs_A | Meta | 15 | 11 |

Headers in Latin letters without spaces; one data type per column; do not include a "Total" row, or it will be counted twice.

**Step 2. Connection.** In DataLens create a connection of the Google Sheets type and paste the link. Set the sheet's access rights as required on the connection screen.

**Step 3. Dataset.** Create a dataset from the connection and check field types: date is a date, spend and leads are numbers.

**Step 4. The CPL field.** Add a calculated field: CPL = SUM([spend_usd]) / SUM([leads]). Important: do not calculate CPL row by row in the sheet and then average it. The average of daily CPLs is not the overall CPL.

Illustrative example: Kurs_A over 2 days: spend $27, 20 leads, CPL $1.35. Kurs_B: $8 and 3 leads, CPL $2.67. A "mean" of the rows (1.33 and 2.67) gives 2.00, while the correct overall CPL is 35/23 = $1.52.

**Step 5. Charts.** Three are enough: (a) spend and leads by day (line); (b) CPL by campaign (columns); (c) totals by channel (table). Add filters for date and campaign.

**Step 6. Dashboard.** Place the charts on a dashboard and put three numbers on top: total spend, total leads, overall CPL. Share by link.

The logic of this build is described in [Marketing dashboard: a one-page panel for business owners](/en/blog/marketing-dashboard/), and working with leads inside the sheet itself in [Google Sheets for marketers](/en/blog/google-sheets-for-marketers/).

## DataLens, Looker Studio and Power BI: a comparison table

| Criterion | DataLens | Looker Studio | Power BI |
|---|---|---|---|
| Maker | Yandex Cloud | Google | Microsoft |
| Google Sheets | yes (in the official list) | yes (a Google product) | check the official list |
| Yandex Metrica | yes (in the official list) | check the official list | check the official list |
| Price model | free for individuals, teams per seat | check the official page | check the official page |
| Payment from Uzbekistan | check | check | check |

The "check" cells are deliberate: we could not confirm them on official pages, and prices and payment terms change fast. Steps for Looker Studio are in [Looker Studio report for business owners: step-by-step build](/en/blog/looker-studio-report-template/), and for Power BI in [Power BI Copilot explained: requirements, price, 3 uses](/en/blog/power-bi-copilot-for-business/).

## From Level Marketing's experience: which numbers belong on the dashboard

Level Marketing is a marketing agency in Tashkent, 3 years old, with 25+ specialists, more than 200 projects and more than $700,000 of ad budgets managed in Meta accounts. We work in 6 steps: brief and point A, strategy (plan vs actual), content, launch, optimisation, report and point B. The monthly report is presented in person in the client's office. A dashboard is useful when it shows exactly that: plan against actual.

The numbers below are averages across our ad accounts (lead-form ads), ad figures rather than sales. Compare your CPL with benchmarks like these:

| Niche | Average CPL |
|---|---|
| Education | $1.59 |
| Clinics and medicine | $0.49 |
| Furniture and interior | $4.39 |
| Real estate | $2.02 |

Practical rules. First, split CPL by region. In our accounts education costs $1.27 in Tashkent and $2.13 in the regions (in medicine there is almost no difference). A blended average hides two different audiences, so add a "region" column to the dashboard. Second, cost per lead is not a sale. If CPL falls while unprocessed leads pile up, profit does not grow; add a "contacted" column to the sheet. Third, replying to a lead within 30 minutes is our standard, and it can go on the dashboard too. Fourth, instead of many charts keep one question per month: "how many leads did we plan, how many did we get, where does the gap come from?" If a number is not followed by a decision (which campaign is switched off, which gets budget), the chart is surplus.

Want to review your dashboard together? Leave a request for a [free audit](/en/request/).

## How to read the dashboard every week

On Monday set aside 10 minutes and answer in order:

1. Did total spend go over plan? Because of which campaign?
2. How did overall CPL change from last week? A change of more than 20% is a reason to look for the cause (the threshold is illustrative, set your own).
3. Where is there spend but no leads? Stop it or change the creative.
4. Did the leads reach the sales team? Check against the "contacted" column.

Without these four questions nobody opens the dashboard.

## Connecting Yandex Metrica

DataLens's strong side is a direct connection to Yandex Metrica. Set up goals in Metrica ([How to set up Yandex Metrica: counter, goals and Webvisor](/en/blog/how-to-set-up-yandex-metrica/)), then create a connection to the counter and show leads by source next to the spend table. To join two sources you need a shared key, such as the campaign name or a UTM tag, so write UTM tags consistently.

## When you do not need DataLens

- With 3 to 5 leads a day, the Google Sheet alone is enough.
- If all your advertising sits in the Google ecosystem, Looker Studio may be handier.
- Do not put customer data (name, phone) on the dashboard: a report needs only totals. For the rules see [Customer database and personal data in Uzbekistan: a guide](/en/blog/customer-database-personal-data-uzbekistan/).

## Questions and answers

### What is DataLens?

Yandex Cloud's BI service: it builds charts and dashboards from spreadsheets and databases.

### Is DataLens free?

Per the pricing page it is free for individual users, and teams pay per seat. Check current terms on the page.

### Is there an open-source DataLens?

Yes, Yandex published an open-source version; installing it is a developer task. See github.com/datalens-tech for its status.

### Does it work with Google Sheets?

Yes, Google Sheets is in the official list of connections.

## Conclusion

DataLens suits a small team: it gathers spend and leads from a Google Sheet on one page and connects to Yandex Metrica. First build the sheet properly (one row per day and campaign), calculate CPL from sums and separate the region. To compare your dashboard with actual ad results, request Level Marketing's free audit.

## More on this topic

- [Marketing dashboard: a one-page panel for business owners](/en/blog/marketing-dashboard/)
- [Looker Studio report for business owners: step-by-step build](/en/blog/looker-studio-report-template/)
- [Power BI Copilot explained: requirements, price, 3 uses](/en/blog/power-bi-copilot-for-business/)
