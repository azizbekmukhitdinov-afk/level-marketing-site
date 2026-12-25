---
title: How to build a dashboard with AI: from sheet to panel
description: How to build a dashboard with AI step by step: choosing metrics, preparing the data table, Google Sheets formulas, ready prompts and a weekly example in so'm.
date: 2026-12-25
slug: how-to-build-a-dashboard-with-ai
type: article
tags: dashboard, AI tools, Google Sheets, analytics
key: ai-bilan-dashboard-yaratish
rubric: biznes
cohort: biz
---

To build a dashboard with AI, pick five to seven metrics that drive decisions, organise your data in one clean table, then ask a chatbot for the formulas, chart choices and a one-screen layout. Google Sheets is enough to start. The AI guides the build and writes formulas, while you are responsible for the accuracy of the data.

## Which metrics a dashboard needs

A dashboard exists for decisions, so for every number you should know what you will do if it gets worse. A starter set for sales and advertising:

| Metric | Formula | If it worsens |
|---|---|---|
| Enquiries | total count | check ads and offers |
| Cost per lead | spend ÷ enquiries | change creatives and audience |
| Share of qualified leads | qualified ÷ all | change the form questions |
| Sales conversion | purchases ÷ qualified | listen to calls |
| Cost per customer | spend ÷ purchases | move budget |

A wider list for the whole company is in [business owner dashboard](/en/blog/business-owner-dashboard/).

## How to prepare the data table

Before asking for charts, tidy the source table: one row is one enquiry or one day, and one column holds one kind of value, for instance date, source, campaign, status and amount. Follow these rules:

- no merged cells and no total rows inside the data;
- statuses come from a drop-down list such as new, qualified and sold;
- ad spend sits on a separate tab with date and campaign;
- do not send customer phone numbers to the chat; column names and five made-up rows are enough for the AI.

## Prompts, step by step

Split the work into four requests:

1. "My columns are date, source, status and amount. Suggest six metrics for a sales team with a formula for each."
2. "Give me a Google Sheets COUNTIFS formula that counts this week's enquiries from the Leads tab, and explain each argument."
3. "Rewrite the formulas with IFERROR so that division by zero does not show an error."
4. "Sketch a one-screen layout: four large numbers on top and two charts below. What question does each chart answer?"

If a formula fails, send the error text and your column positions. The basics are covered in [AI for Excel and Google Sheets](/en/blog/ai-for-spreadsheets/).

## A weekly dashboard example

Illustrative example: 6,000,000 so'm spent on ads in one week.

| Metric | Value |
|---|---|
| Enquiries | 200 |
| Cost per lead | 30,000 so'm |
| Qualified leads | 80 (40%) |
| Purchases | 20 (25% of qualified) |
| Cost per customer | 300,000 so'm |
| Revenue | 40,000,000 so'm |

The weak point is that 60% of enquiries are not qualified. The decision: add one question about budget or timing to the form and compare after a week.

## From Level Marketing's experience: what to watch on the panel

We are a marketing agency in Tashkent, three years old. Our process has six steps: brief, strategy with plan against actual, content, launch, optimisation and report, and we present the monthly report in person at the client's office. That leads to our first tip: keep a plan column next to every metric. An actual figure on its own does not say whether it is good or bad.

The second tip is to show unanswered enquiries in a separate red cell. In our own CRM, an AI assistant reminds the team about leads that have not been called, and we aim to reply to a lead within 30 minutes. In a small spreadsheet a simple filter does the same job. To review your metrics with us, [request a free audit](/en/request/).

## Which tool to use

Google Sheets is enough at the start. Once you have more data and several sources, move to a dedicated visualisation service; for example, see how a [marketing dashboard is built in DataLens](/en/blog/datalens-for-business/). When choosing, consider who updates the data, who reads it and whether it is legible on a phone. We suggest running it by hand for a month before automating anything, so you learn which numbers people actually use.

## Choosing charts and testing the panel

Choose a chart by the question it answers: a large number with its plan for the current state, a line for change over time, horizontal bars for comparing sources and a funnel for where customers drop off. Remove any chart that answers nothing.

Before sharing the panel, count one week by hand and compare it with the formula, check that an empty day causes no error, and open it on a phone. Dates typed as text silently break weekly totals, so add data validation to the date column.

## Questions for the weekly review

When you open the panel, answer three questions: which number is furthest from plan, what you think the cause is, and which single thing you will change next week. Write the answer in a dated log beside the dashboard, with the name of the person responsible. If you change many things at once, you will not know what worked.

## Questions and answers

### Can I build a dashboard without programming?
Yes. Google Sheets formulas and built-in charts are enough, and the AI can explain each formula.

### How many metrics should it show?
Five to seven key numbers on one screen are comfortable to read. Put the rest on a second tab.

### Will the data update by itself?
If rows arrive in the sheet automatically through a form, a CRM export or an integration, the panel recalculates. After connecting, compare the row counts.

### Can AI draw conclusions from the dashboard?
Given summary figures it can suggest hypotheses, but confirm the cause through calls, reviews and testing.

## The bottom line

Start with decision metrics, then a clean table, then formulas and charts. AI speeds up every step, but it will not repair bad data. If your advertising numbers need a second look, begin with a free audit.

## More on this topic

- [Marketing dashboard: a one-page panel for business owners](/en/blog/marketing-dashboard/)
- [Business owner dashboard: 15 metrics on one page](/en/blog/business-owner-dashboard/)
- [What is a KPI? Key metrics for marketing and sales](/en/blog/what-is-kpi/)
