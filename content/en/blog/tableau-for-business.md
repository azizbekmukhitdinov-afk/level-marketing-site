---
title: Tableau for business: what it is, licences and 3 uses
description: What Tableau is, how Creator, Explorer and Viewer licences work, why Tableau Public is risky for client data, and a funnel dashboard example with illustrative numbers.
date: 2026-12-12
slug: tableau-for-business
type: article
tags: tableau, bi tool, dashboard, tableau public, data visualisation
key: tableau-biznes-uchun
rubric: biznes
---

Tableau is a business intelligence tool owned by Salesforce: it turns numbers from spreadsheets, a CRM or a database into charts and interactive dashboards. Its free version, Tableau Public, makes everything you publish visible to everyone, so client data must never go there (as of December 2026).

## What Tableau is and what it consists of

Tableau helps you see data: you connect a source (Excel, Google Sheets, a SQL database, a CRM export), click filters and look at the numbers by region, manager or month. You do not rebuild the report by hand every time: when the source updates, the dashboard updates.

The product has several parts:

- **Tableau Desktop** — a program on your computer where you build reports.
- **Tableau Cloud** — Tableau's hosted service where finished dashboards are shared with a team.
- **Tableau Server** — a version on your own server (an IT specialist is needed).
- **Tableau Public** — a free cloud space where everything is public.

Tableau does not store your business data itself: it reads and draws it. So it does not replace a CRM or accounting software, and your data must already be collected in order.

## Tableau pricing: licence types (December 2026)

Tableau is sold as a per-user subscription, and licences are split by role:

| Role | What it can do | Who needs it |
|---|---|---|
| Creator | connects data, builds and publishes dashboards | 1 analyst or marketer |
| Explorer | builds own reports on prepared data | department heads |
| Viewer | views and filters finished dashboards | owner, managers |

We could not read the full price page ([tableau.com/pricing](https://www.tableau.com/pricing)) this time: the site did not answer an automated request. That is why we give no sums. The official page lists a per-user monthly price for each role and for the Standard and Enterprise editions — check it directly.

The calculation rule is simple: **1 Creator + as many Viewers as needed**. In most small teams one person builds the dashboard and the rest only look. Buying Creator for every employee is the most common wasted spend.

## Can you buy and use Tableau from Uzbekistan

Tableau's official pages do not describe separate sales terms for Uzbekistan. We could not confirm the payment method (international card or invoice), country restrictions or a local partner. Before you decide, write to Tableau sales and ask: is sale to Uzbekistan possible, in which currency and how is payment accepted.

We did not find Uzbek among the interface languages, so plan to work in English or Russian. Uzbek data is not a problem: Tableau displays text, it does not translate it.

## AI in Tableau: Agent and Pulse

Tableau's help centre ([help.tableau.com](https://help.tableau.com/current/tableau/en-us/tableau_gai_solutions.htm)) describes AI features in a separate section. Two are confirmed:

- **Tableau Agent** — an AI assistant that helps create visualisations and understand a dashboard.
- **Tableau Pulse** — a module that sends key metrics (for example weekly sales) to email or Slack on its own. According to the help pages it now comes with Tableau Cloud.

Some AI functions are in higher editions (Tableau+) and are off by default. Before turning them on, as a site administrator, check where your data goes.

## From Level Marketing's experience: which numbers belong in the dashboard

Level Marketing is a marketing agency in Tashkent, 3 years old: more than 25 specialists, more than 200 projects, over $700,000 of ad budgets managed in Meta ad accounts. We present a monthly report to the client in person at their office, so we know well which numbers a report needs.

Rule one: put spend, number of leads and cost per lead (CPL) in the dashboard together, not separately. Across our ad accounts the average lead cost depends strongly on the niche (lead-form ads, all periods to November 2026):

| Niche | Average CPL |
|---|---|
| Education | $1.59 |
| Clinics and medicine | $0.49 |
| B2B and production | $1.89 |
| Furniture and interior | $4.39 |

These are ad numbers, not sales. What follows for you: a single overall "average CPL" in a dashboard is useless — split it by niche, region (Tashkent vs regions) and channel. In most niches in our accounts, ads for Tashkent only cost more than ads for the whole country; medicine is the exception.

Rule two: without a "plan vs actual" column a dashboard is just a picture. In our process the plan goes into the strategy step and the actual goes into the report. Rule three: add a speed metric such as lead response time (we reply to a lead within 30 minutes) — a cheap lead is lost to a slow reply.

Want to know which numbers work for your business? [Request a free audit](/en/request/) and we will go through your ads and report structure together.

## 3 practical tasks in Tableau

### 1. Sales by region and manager

Take a monthly sales export from your CRM or accounting system: date, manager, region, amount. In Tableau build a map or heat table: region as rows, month as columns, amount as colour. You see at a glance which manager has dropped. If you are new, start with this single sheet.

### 2. Marketing funnel

Fields: ad spend, leads, answered calls, meetings, sales. Draw the funnel step by step and show the conversion of each stage ([what is conversion rate](/en/blog/what-is-conversion-rate/)). Look where the biggest loss is.

### 3. Cohorts: repeat purchases

Group customers by the month of their first purchase and show what share came back in the following months. Learn the logic first in [cohort analysis in Google Sheets](/en/blog/cohort-analysis/): Tableau makes the same table look good and interactive.

## Step-by-step example (illustrative example)

Say a shop with 3 branches: ad spend is 20,000,000 soums a month, leads 800, CPL 25,000 soums. 640 were reached by phone (80%), 160 came to a meeting, 64 bought. The funnel: lead → call 80%, call → meeting 25%, meeting → sale 40%.

In the dashboard these three percentages stand side by side. If "meeting → sale" falls, the problem is the salesperson, not the ads; if "lead → call" falls, it is reply speed. That is Tableau's strength: everything on one page. But these three numbers can also be shown in Google Sheets; Tableau pays off when data grows (tens of thousands of rows, several sources).

## Tableau vs Power BI vs Looker Studio

Comparison by neutral criteria (check prices on the official sites):

| Criterion | Tableau | Power BI | Looker Studio |
|---|---|---|---|
| Owner | Salesforce | Microsoft | Google |
| Free option | Public (everything open) | Desktop app exists, sharing is paid | free, needs a Google account |
| Strength | freedom of visualisation | Microsoft and Excel ecosystem | Google Ads, Sheets, GA4 |
| Difficulty | medium–high | medium | low |
| For whom | a team with analysts | a company on Microsoft | small business, marketer |

For ad reports a small business is usually fine with free [Looker Studio reporting](/en/blog/looker-studio-report-template/). If you work in a Microsoft environment, look at [Power BI Copilot](/en/blog/power-bi-copilot-for-business/) too. We covered the one-page-panel idea in the [marketing dashboard](/en/blog/marketing-dashboard/) article.

## Tableau Public: why you must not upload client data

Tableau's help ([Tableau Public FAQ](https://help.tableau.com/current/pro/desktop/en-us/public_faq.htm)) states plainly that work and data published to Tableau Public are not private and are accessible to anyone. If you put a sales table, a client list or a price calculation there, anybody can see it.

Rule: in Public, play only with open data (statistics, a practice example for your portfolio). For real business data use paid Cloud/Server or another tool.

## Who needs Tableau and who does not

You need it if data sits in several sources, you have at least one analyst, reports are regular and complex, and management wants an interactive view.

You do not need it if you have a couple of tables, sales live in one Excel file and you prepare the report once a month. Then Google Sheets and Looker Studio are cheaper and faster.

Before choosing, answer 3 questions: who builds, who views, where the data comes from. If the answer to the last is "still a mess", tidy the data first.

## Questions and answers

### What is Tableau used for?

To turn numbers from different sources into interactive charts and dashboards: sales, the marketing funnel, repeat purchases.

### Is Tableau free?

Tableau Public is free, but everything in it is open to everyone. Business data needs a paid licence; check the current price at tableau.com/pricing.

### What is Tableau Desktop?

A program on your computer: you connect data, build a dashboard, then share it with the team through Cloud or Server.

### Can I buy Tableau in Uzbekistan?

We found no separate terms for Uzbekistan on the official pages. Ask Tableau sales in advance about payment method and availability.

## Conclusion

Tableau is powerful but not for everyone: it suits teams with several sources and regular complex reports. A small business usually starts fine with free tools. If you do not know which numbers should be in your dashboard, start with Level Marketing's free audit.

## More on this topic

- [Power BI Copilot explained: requirements, price, 3 uses](/en/blog/power-bi-copilot-for-business/)
- [Looker Studio report for business owners: step-by-step build](/en/blog/looker-studio-report-template/)
- [Marketing dashboard: a one-page panel for business owners](/en/blog/marketing-dashboard/)
