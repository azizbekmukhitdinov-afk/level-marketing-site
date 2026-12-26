---
title: What is Google BigQuery and how to use it: pricing
description: Google BigQuery is a cloud data warehouse: free tier and query price, starting with the sandbox, controlling costs and an advertising data example.
date: 2026-12-26
slug: what-is-google-bigquery-and-how-to-use-it
type: article
tags: BigQuery, Google Cloud, analytics, SQL
key: google-bigquery-nima-va-qanday-ishlatiladi
rubric: biznes
cohort: biz2
---

Google BigQuery is a data warehouse in Google Cloud that needs no server setup: you analyse large tables with ordinary SQL. You pay mainly for the data a query reads and for storage, and monthly free limits let even a small business try it.

## What BigQuery is for

It brings data from ad accounts, a website, a CRM and the till into one place so you can ask questions: which campaign's leads actually bought, which branch has more returns. A plain spreadsheet slows down and gets confused at that size. See [what data analytics is](/en/blog/what-is-data-analytics/).

## Pricing: free tier and on-demand

On the [official pricing page](https://cloud.google.com/bigquery/pricing), as of December 2026, on-demand queries include the first 1 TiB of processed data each month free and cost $6.25 per TiB after that; the first 10 GiB of storage is free. Rates can differ by region, and capacity (slot) pricing exists too.

| Illustrative case | Query volume a month | Cost |
|---|---|---|
| Small shop report | 20 GiB | $0 (within limit) |
| Agency reporting | 1 TiB | $0 |
| Heavy analytics | 3 TiB | 2 TiB × $6.25 = $12.50 |

Storage and other services are billed separately.

## The sandbox: start without a card

The [BigQuery sandbox](https://cloud.google.com/bigquery/docs/sandbox) lets you experiment with no credit card or billing account. Limits: 10 GiB lifetime storage, 1 TiB of queries a month and tables expiring after 60 days; DML and streaming are unavailable.

1. Open [BigQuery Studio](https://console.cloud.google.com/bigquery) with a Google account.
2. Choose your country and accept the terms.
3. Create a project.
4. Query a public dataset.
5. Upload a CSV and create your own table.

Check at sign-up whether paid billing can be opened from Uzbekistan.

## How BigQuery differs from an ordinary database

The database behind a site or CRM keeps adding and changing small records. BigQuery is for reading large volumes and summarising them, such as monthly revenue or spend by campaign; it stores data by column. Do not use it as an app's everyday database, where something like [PostgreSQL](/en/blog/what-is-postgresql-and-how-to-use-it/) fits.

## A practical small business setup

Illustrative example: a Tashkent furniture shop uploads ad spend and CRM leads and sales as CSV weekly, joins them by campaign name and shows the result in Data Studio (formerly Looker Studio, [renamed in April 2026](https://cloud.google.com/blog/products/data-analytics/looker-studio-is-data-studio)), so cost per sale sits beside cost per lead. Campaign names must match in both sources. Before building anything, decide which decision the report supports, who updates the data and who reads it.

## From Level Marketing's experience: comparing ad numbers

Level Marketing is a marketing agency in Tashkent; our ad accounts have handled more than $600,000, and we studied about 3,000 of our own ad videos by hook rate, hold rate and lead cost. Such analysis needs every video described in the same columns.

Before moving to BigQuery, tidy one table: date, account, campaign, spend, leads, sales status. In our accounts a Tashkent-only and a country-wide audience priced differently: courses $1.58 against $0.55. You need a region column to see it. We have more than 25 education projects. To check whether your data supports decisions, [ask for a free audit](/en/request/).

Fill in that table by hand for a week first and you will quickly see which column is missing.

## Keeping costs under control

- name the columns you need instead of `SELECT *`, since BigQuery reads by column;
- look at the estimated bytes before running;
- partition tables by date and limit the period in `WHERE`;
- set a daily quota and a budget alert.

```
SELECT campaign, SUM(spend) AS spend, SUM(leads) AS leads
FROM `project.marketing.ads`
WHERE date >= '2026-12-01'
GROUP BY campaign
ORDER BY spend DESC;
```

## When you do not need it

With a few thousand rows, Google Sheets or Data Studio is enough (our [report guide](/en/blog/looker-studio-report-template/) uses the old name). BigQuery expects SQL skill and tidy data. Start with [what SQL is](/en/blog/what-is-sql/) and [Google Cloud for business](/en/blog/google-cloud-for-business/).

## Team access

Give roles: an analyst queries, a manager only views dashboards. Before loading personal customer data, ask whether it is needed and permitted; an ID instead of a phone number lowers risk.

## Loading data

The easiest route is uploading a CSV and setting column types. A Google Sheet can be connected as an external source, though it is slower at scale, and steady flows need a connector or script. Compare row counts with the source after each load: one missing day spoils the whole report.

## Questions and answers

### Is BigQuery free?

It can be within the limits; beyond them it is paid.

### Do I need SQL?

Simple queries are learnable, and [AI prompts for SQL](/en/blog/ai-sql-query-generator/) help, but check results.

### Can I upload Excel files?

CSV is the easiest format.

### Where is data stored?

You pick a region when creating a dataset; choose one that fits your requirements.

## Conclusion

BigQuery analyses data from many sources with SQL. Try the sandbox, limit cost by columns and dates and ask a clear question.

## More on this topic

- [What is SQL: commands, query examples and who needs it](/en/blog/what-is-sql/)
- [What is data analytics: types, tools and a worked example](/en/blog/what-is-data-analytics/)
- [Looker Studio report for business owners: step-by-step build](/en/blog/looker-studio-report-template/)
