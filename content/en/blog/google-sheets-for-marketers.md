---
title: Google Sheets for marketers: 6 tools around one leads table
description: SUMIFS, pivot tables, QUERY, IMPORTRANGE, data validation and conditional formatting, all built on one leads table, with formulas and a monthly report example.
date: 2026-12-01
slug: google-sheets-for-marketers
type: article
tags: Google Sheets, marketing analytics, leads, reports, formulas
key: google-sheets-marketolog-uchun
rubric: biznes
---

Most small businesses in Uzbekistan already keep leads in a spreadsheet, but the spreadsheet rarely answers questions. It is a list of names and phone numbers, and every month someone counts sales by hand. You do not need fifty functions to fix that. Six tools, built around one properly structured leads table, cover almost everything a marketer and an owner need to see.

## Start with one table, not ten tabs

Every formula below depends on one rule: one row is one lead, and every lead lives in the same tab. Separate tabs per month or per manager look tidy, but they make any summary across months a manual job.

A minimal structure for the "Leads" tab:

| Column | Field | Format | Why it matters |
|---|---|---|---|
| A | Date | Date, not text | Grouping by month and week |
| B | Lead ID | Unique number | Counting without duplicates |
| C | Name | Text | Contact |
| D | Phone | Text, one format | Finding repeat customers |
| E | Source | Dropdown list | Leads and sales by channel |
| F | Campaign | Text or UTM value | Comparing ads inside a channel |
| G | Manager | Dropdown list | Workload and conversion by rep |
| H | Status | Dropdown list | Funnel stages |
| I | Deal amount | Number, no currency text | Revenue |
| J | Close date | Date | Sales cycle and cohorts |

Three habits keep the table usable: a single header row, no merged cells, and no subtotals inside the data. Totals belong in a separate tab. If you need help defining statuses, see [CRM lead statuses](/en/blog/crm-lead-statuses/).

## Tool 1. Data validation: stop the mess at input

The most common reason a monthly report is wrong is not a broken formula. It is that the source column contains "Instagram", "instagram", "Insta", "IG" and "inst ads". A formula that counts "Instagram" will miss the other four.

Data validation (Data → Data validation) turns a column into a dropdown. Keep the allowed values on a separate "Lists" tab, point the rule to that range, and choose "Reject the input" so nobody can type a new spelling. Do this for Source, Manager and Status at minimum.

Source values should match the names you use in UTM tags, so the website, the ad account and the sheet all speak the same language. More on that in [UTM tags: how to know where every customer came from](/en/blog/utm-tags/).

## Tool 2. COUNTIFS and SUMIFS: the monthly table by source

Create a "Report" tab. Put sources in column A (from the same Lists tab) and the first day of each month in row 1 (B1 = 01.11.2026, C1 = 01.12.2026 and so on). Then:

- leads per source per month: `=COUNTIFS(Leads!$E:$E, $A2, Leads!$A:$A, ">="&B$1, Leads!$A:$A, "<"&EDATE(B$1,1))`
- sales: add the condition `Leads!$H:$H, "Sale"`
- revenue: `=SUMIFS(Leads!$I:$I, Leads!$E:$E, $A2, Leads!$H:$H, "Sale", Leads!$J:$J, ">="&B$1, Leads!$J:$J, "<"&EDATE(B$1,1))`

Note that revenue is filtered by close date, while leads are filtered by lead date. Mixing these up is the classic reason a report shows "more sales than last month" when the team simply closed old leads.

Add ad spend per source in a separate row block, and you can compute CPL and CAC directly in the report.

### Worked example (illustrative example)

| Source | Spend, so‘m | Leads | Sales | Revenue, so‘m | CPL | CAC | Revenue per lead |
|---|---|---|---|---|---|---|---|
| Instagram ads | 18,900,000 | 420 | 38 | 136,800,000 | 45,000 | 497,368 | 325,714 |
| Google search | 9,600,000 | 120 | 19 | 85,500,000 | 80,000 | 505,263 | 712,500 |
| Telegram channel | 4,000,000 | 50 | 3 | 9,000,000 | 80,000 | 1,333,333 | 180,000 |

Looking only at CPL, Instagram is the clear winner. Looking at revenue per lead, Google search brings twice as much money from every lead, and its CAC is almost the same. The Telegram channel loses on both. That is the kind of conclusion a table by source makes obvious and a list of names hides. For the formulas behind these metrics, see [Customer acquisition cost (CAC): how to calculate and lower it](/en/blog/customer-acquisition-cost-cac/).

## Tool 3. Pivot tables: when you do not know the question yet

COUNTIFS is good for a fixed monthly report. When the owner asks something new — "which manager closes Google leads best?" — a pivot table answers in a minute.

Select columns A:J of the Leads tab, choose Insert → Pivot table, then:

- Rows: Source; Columns: Manager;
- Values: Lead ID, summarised by COUNTA;
- Filter: Status = Sale for a second pivot, then compare.

Two practical tips. Use whole columns (A:J) rather than a fixed range like A1:J500, so new rows appear automatically. And to group by month, right-click a date in the pivot rows and choose a date-time group such as year-month.

## Tool 4. QUERY: a live filtered view with one formula

QUERY lets you write a small database request inside a cell. The syntax is `QUERY(data, query, [headers])`, as described in the [Google Docs help for QUERY](https://support.google.com/docs/answer/3093343).

A typical marketing summary fits in one formula:

`=QUERY(Leads!A:J, "select E, count(B), sum(I) where H = 'Sale' group by E order by sum(I) desc", 1)`

This returns sources, the number of sales and revenue, sorted by revenue. Text values go in single quotes; column letters refer to the source range.

One trap is worth knowing. According to Google's help, when a column holds mixed types, the majority type sets the column type and the other values are treated as nulls. If a few deal amounts were typed as "1.2 mln" instead of 1200000, QUERY silently ignores them. Data validation on column I (numbers only) prevents this.

## Tool 5. IMPORTRANGE: one owner file, several working files

In practice the marketer keeps ad spend in one file, sales managers work in another, and the owner wants a single summary. IMPORTRANGE pulls a range from another spreadsheet: `=IMPORTRANGE("file URL", "Spend!A:D")`.

What the [IMPORTRANGE help page](https://support.google.com/docs/answer/3093340) says you should know:

- the first time, the destination sheet shows an error asking you to connect the sheets, and you click "Allow access";
- each request is capped at 10 MB of received data, so import summaries rather than raw history where possible;
- the import checks for updates hourly while the document is open.

A good pattern is to wrap it in QUERY: `=QUERY(IMPORTRANGE(url, "Spend!A:D"), "select Col1, sum(Col4) group by Col1", 1)`. Inside an imported range you refer to columns as Col1, Col2 and so on.

## Tool 6. Conditional formatting: make problems visible

A report nobody looks at does not help. Conditional formatting (Format → Conditional formatting) colours the cells that need action. Three rules worth setting with "Custom formula is":

- a new lead with no contact after one day: `=AND($H2="New", TODAY()-$A2>1)` → red;
- an empty source: `=AND($B2<>"", $E2="")` → yellow;
- CPL in the report above your threshold, for example above 70,000 so‘m → orange.

The first rule alone often pays for the whole exercise: a red row is a lead that is getting colder. Why speed matters is covered in [Lead response time: how it affects sales](/en/blog/lead-response-time/).

## Common mistakes

| Mistake | Symptom | Fix |
|---|---|---|
| Dates typed as text | Months do not group, COUNTIFS returns 0 | Format column A as date, re-enter text dates |
| Free-text source | "Other" grows every month | Dropdown with "Reject the input" |
| Amounts with words | Revenue lower than reality | Numbers only in column I |
| A tab per month | Year summary takes a day | One Leads tab, filter by date |
| Everyone can edit formulas | Report breaks silently | Protect the Report tab |

If you prefer to generate formulas with an assistant, see [AI for Excel and Google Sheets: formulas, cleaning, pivots](/en/blog/ai-for-spreadsheets/), but check every formula on a few rows you can count by hand.

## Questions and answers

### Is a spreadsheet enough, or do we need a CRM?

Up to a few hundred leads a month and two or three managers, a well-built sheet works. When reps start losing tasks and reminders, or you need call recordings, a CRM is the next step. The same fields carry over, so the work on the table is not wasted — see [CRM marketing reports: 6 reports and the fields they need](/en/blog/crm-marketing-reports/).

### Who should be allowed to edit the sheet?

Managers edit only their working columns (status, amount, close date). The marketer owns the Lists tab and the spend data. The Report tab is protected so that only one person changes formulas.

### How often should the report be updated?

If formulas reference whole columns, the report updates itself. The human part is weekly: check that every lead has a source and status, and look at the red rows.

### Can I show this to the owner as a dashboard?

Yes. Either build a summary tab with charts, or connect the sheet to Looker Studio — see [Looker Studio owner report: data sources, layout and sharing](/en/blog/looker-studio-report-template/).

## Conclusion

Six tools are enough: data validation to keep input clean, COUNTIFS and SUMIFS for the monthly table, pivot tables for new questions, QUERY for filtered views, IMPORTRANGE to combine files and conditional formatting to see what needs action. All of them work only if leads live in one structured table. If you want a second opinion on how your leads and ad spend are tracked, Level Marketing offers a free audit.

## More on this topic

- [Marketing dashboard: a one-page panel for business owners](/en/blog/marketing-dashboard/)
- [Cohort analysis: a customer retention table in Google Sheets](/en/blog/cohort-analysis/)
- [RFM analysis in Google Sheets: scoring customers 1–5](/en/blog/rfm-analysis/)
