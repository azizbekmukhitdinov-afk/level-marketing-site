---
title: Looker Studio report for business owners: step-by-step build
description: How to build an owner report in Looker Studio: connect GA4, ad and CRM sheets, lay out the pages, blend ad spend with sales, and set sharing and credentials.
date: 2026-12-01
slug: looker-studio-report-template
type: article
tags: Looker Studio, reporting, analytics, Google Sheets, GA4
key: looker-studio-hisobot
rubric: target
---

Many business owners open three files once a month: a screenshot from the ad account, a CRM export and a manager's spreadsheet. The numbers never match, and nobody has time to reconcile them. Looker Studio is Google's free tool that pulls those sources into one report behind one link and keeps it updated. This article covers which data sources to connect, how to lay out the pages, how to blend ad data with CRM data, and how to share the report safely.

**The name has changed:** since April 2026 Google calls this tool [Data Studio](https://cloud.google.com/blog/products/data-analytics/looker-studio-is-data-studio) again. Below we keep the familiar name, Looker Studio.

## What Looker Studio does and does not do

Looker Studio does not store or calculate your data. It turns data that lives somewhere else into charts and tables. If the source field in your CRM is empty, or ad spend never made it into the sheet, even the prettiest report will lead to the wrong conclusion. So the work starts with clean data, not with the report.

What the tool is good at:

- several sources on one page (GA4, Google Sheets, Google Ads and others);
- filters by period and channel, with a date range the owner picks;
- sharing by link, where each person sees what their access allows;
- no manual copying: when a source updates, the report updates.

What it is not for: complex calculations, cleaning large tables, removing duplicates. Do those in Google Sheets or inside the CRM. The general logic of which metrics belong on a panel is in our [marketing dashboard](/en/blog/marketing-dashboard/) article; this one is the concrete build order.

## Data sources: the minimum set

A small or mid-sized business usually needs three sources.

| Source | What it gives | How it connects | Refresh |
|---|---|---|---|
| GA4 | Site sessions, source, conversion events | Google Analytics connector | Every 12 hours by default |
| Google Sheets: ads | Day, channel, campaign, spend, impressions, clicks | Google Sheets connector | Every 15 minutes by default |
| Google Sheets: CRM export | Lead date, source, campaign, status, amount | Google Sheets connector | Every 15 minutes by default |

Refresh rates come from Google's [data freshness help page](https://docs.cloud.google.com/looker/docs/studio/manage-data-freshness); settings can change, so check the current rule before you launch. How to set up GA4 itself is covered in [Google Analytics 4 basics](/en/blog/google-analytics-4-basics/).

Why does Meta spend go through a sheet instead of a direct connection? Looker Studio has connectors for Google products, while Meta is only available through paid third-party connectors. For a small business, a weekly export from Ads Manager pasted into a sheet is often cheaper and more reliable.

### Rules for the sheets

The Google Sheets connector reads the first row as field names. So:

- the header is a single row, with no merged cells;
- each column holds one data type: only dates in the date column, only numbers in the amount column;
- one row = one event (one day of one campaign, or one lead);
- no "Total" rows inside the sheet, Looker Studio will sum things itself;
- channel and campaign names are spelled the same way in both sheets, which requires one shared dictionary of [UTM tags](/en/blog/utm-tags/).

## Report page structure

An owner should be able to read the report in 2–3 minutes. We recommend three pages.

**Page 1: "Overview".** Six scorecards at the top: spend, leads, CPL, sales, revenue, ROMI. Each one compared with the previous month (the "comparison date range" setting). Below them, a daily chart of leads and spend. A date range control in the top right corner.

**Page 2: "Channels".** One table: channel, spend, leads, CPL, sales, CAC, revenue. Conditional formatting turns CAC red when it is above plan. A channel filter applies to the whole page.

**Page 3: "Sales team".** From the CRM sheet: leads by status, lost reasons, conversion by sales rep, first response time. How to build those numbers is explained in [CRM marketing reports](/en/blog/crm-marketing-reports/).

Three design rules: no more than 8 visual elements per page; bar charts instead of pie charts; every chart title phrased as a question, such as "Which channel brings sales at the lowest cost?".

## Blended data: joining ads and CRM

The most useful number, CAC by channel, comes from two sources: spend from the ad sheet and sales from the CRM sheet. In Looker Studio that is done with a blend. According to [Google's documentation](https://docs.cloud.google.com/looker/docs/studio/how-blends-work-in-looker-studio), one blend can hold up to five tables; it supports inner, left outer, right outer, full outer and cross joins, and join conditions only support equality.

In practice:

1. Left table: ad spend. Dimensions: date, channel, campaign. Metric: spend.
2. Right table: CRM. Dimensions: lead date, channel, campaign. Metrics: number of leads, number of sales, revenue.
3. Join key: date + channel + campaign.
4. Join type: left outer, so every row with spend is kept and campaigns with no CRM leads stay visible.
5. Calculated field: CAC = SUM(spend) / SUM(sales).

Two traps. The first is naming: if the ad sheet says "Instagram" and the CRM says "instagram" or "IG", the key will not match and the sales disappear. The second is date logic: a sale can close weeks after the lead. In the blend, use the CRM lead date, not the sale date, or sales from October ads will land in November.

### Illustrative example: the blended result

The figures below are an illustrative example, not real client data. Monthly ad spend is 40 million soums.

| Channel | Spend, m soums | Leads | CPL, k soums | Sales | CAC, k soums |
|---|---|---|---|---|---|
| Instagram | 22 | 520 | 42 | 26 | 846 |
| Google Search | 12 | 150 | 80 | 21 | 571 |
| Telegram channels | 6 | 130 | 46 | 5 | 1,200 |
| Total | 40 | 800 | 50 | 52 | 769 |

Looking only at the ad account, Instagram gives the cheapest lead. After blending, Google Search turns out to bring a sale about 1.5 times cheaper, and Telegram channels are the most expensive. The decision: review the Telegram placements and grow the search budget in steps. If lead counts in the ad account and the CRM differ noticeably, check the causes in [Ads Manager leads don't match your CRM](/en/blog/ad-leads-vs-crm-mismatch/) first.

## Sharing and credentials

You share a Looker Studio report the way you share a Google Doc: view or edit. The data source has a separate setting that decides whose access is used to read the data. Google's [data credentials page](https://docs.cloud.google.com/looker/docs/studio/data-credentials-article) explains the two main options: owner's credentials (viewers do not need access to the underlying source) and viewer's credentials (each viewer needs their own access to it).

Practical rules:

- owners and partners get view-only access with owner's credentials;
- the data sources belong to a shared company Google account, not an employee's personal email, or the report breaks when that person leaves;
- edit rights stay with one or two people;
- if the CRM sheet contains phone numbers and names, prepare a separate tab for the report without them.

## Launch plan

| Step | What happens | Who | Time |
|---|---|---|---|
| 1 | Dictionary of channel and campaign names | Marketer | 1 day |
| 2 | Ad spend sheet and export routine | Marketer | 1 day |
| 3 | CRM export sheet, field check | Head of sales | 1–2 days |
| 4 | Connect sources, blend, calculated fields | Analyst or marketer | 1 day |
| 5 | Three pages, filters, comparisons | Analyst | 1 day |
| 6 | Review with the owner: do the numbers match the till | Owner | 1 hour |

Do not skip the last step. If revenue in the report is noticeably different from the accounts or the till, the owner will stop trusting it. The full guide to linking the chain from ad to payment is in [end-to-end analytics](/en/blog/end-to-end-analytics/).

## Questions and answers

### Is Looker Studio paid?

The core version is free. The paid Looker Studio Pro adds team management and enterprise features; a small business is usually fine on the free version. Check prices and terms on Google's current page.

### Why does the report load slowly?

Usually because of a very large sheet or several blends on one page. Roll older periods up by month on a separate tab and reduce the number of charts per page.

### Can I connect Meta ads directly?

There is no official Google connector, and third-party ones are paid. If monthly spend is modest, a weekly export from Ads Manager into a sheet is enough.

### Who should own the report?

The marketer and the head of sales enter data, but the report should have one owner. When a number is wrong, everyone should already know who fixes it.

## Conclusion

A Looker Studio report sits on top of tidy data: consistent names, one row per event, a filled-in source field in the CRM. With that in place, three pages and one blend answer the owner's main question: which channel brings sales, and at what cost. At Level Marketing we present the report in the client's office every month and compare plan against actual. If you want to see where your numbers are getting lost, book a free audit.

## More on this topic

- [Marketing dashboard: a one-page panel for business owners](/en/blog/marketing-dashboard/)
- [Business owner dashboard: 15 metrics on one page](/en/blog/business-owner-dashboard/)
- [What an advertising report should include](/en/blog/what-an-ad-report-should-include/)
