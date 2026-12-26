---
title: What is Power Query and how to use it in Excel
description: Power Query is the data cleaning and combining tool in Excel and Power BI. Four phases, a branch sales example, common errors and a checking list.
date: 2026-12-26
slug: what-is-power-query-and-how-to-use-it
type: article
tags: Power Query, Excel, data cleaning, Power BI
key: power-query-nima-va-qanday-ishlatiladi
rubric: biznes
cohort: biz2
---

Power Query is a Microsoft tool that pulls data from different sources, cleans it, combines it and loads it into a table. In Excel it is also known as Get & Transform, and it is built into Power BI. Its main benefit is that steps are set up once and repeated next month with a refresh.

## What Power Query does

According to [Microsoft Learn](https://learn.microsoft.com/en-us/power-query/power-query-what-is-power-query), it is a data transformation and preparation engine that connects to hundreds of sources and offers more than 350 transformations. You can work without code. It does not store data itself: results go to Excel, Power BI or another service. The source file stays unchanged.

## Where it is available

The [Microsoft help page](https://support.microsoft.com/en-us/excel/about-power-query-in-excel) lists Excel for Microsoft 365 and Excel 2016 to 2024, on Windows, Mac and the web. Available connectors may differ between versions.

## The four phases

| Phase | What happens | Example |
|---|---|---|
| Connect | choose a file, folder, site or database | 12 monthly sales files |
| Transform | remove columns, set types, filter | drop empty rows |
| Combine | append or merge tables | join a price list |
| Load | send to a sheet or data model | feed a pivot table |

## Example: three branches

Three branches in Tashkent send separate Excel files with date, product, quantity and amount.

1. Put the files in one folder with identical column names.
2. On the Data tab choose Get Data from a folder.
3. Combine the files into one table.
4. Set the date and number types.
5. Remove duplicates and "Total" rows.
6. Make a Branch column from the file name.
7. Close and load, then build a pivot table.

Illustrative result:

| Branch | Sales | Amount |
|---|---|---|
| Chilanzar | 210 | 84,000,000 soums |
| Yunusabad | 180 | 90,000,000 soums |
| Sergeli | 140 | 49,000,000 soums |

That is 530 sales and 223,000,000 soums, an average ticket of about 420,755 soums. Next month add the new file and press Refresh All.

## Common errors

A column renamed by one letter breaks a step. Amounts read as text do not sum. "1.000" and "1,000" are read differently by regional settings. A moved file needs a new source path. After each query compare row count and total with the source.

## Keeping queries tidy

Give queries clear names, remove unneeded columns early and never edit values by hand, because a manual fix disappears at the next refresh. Correct errors at the source or in a query step. When handing the file to a colleague, note which folder is needed. For large tables, load to the data model rather than a sheet.

## Power Query or formulas

For a one-off job a formula is faster; for monthly cleaning across files Power Query wins. For dashboards see [How to build a dashboard with AI: from sheet to panel](/en/blog/how-to-build-a-dashboard-with-ai/).

## From Level Marketing's experience: reports and real numbers

Level Marketing is a marketing agency in Tashkent with more than 25 specialists and over $600,000 of ad budgets managed in Meta accounts. In our six-step process the strategy stage compares plan with actual, and we present the monthly report at the client's office. We studied about 3,000 of our own ad videos, comparing hook rate, hold rate and lead cost.

Often the problem is inconsistent spelling: one source says "insta", another "Instagram", a third "IG", and the report counts three channels. Replace values with one name and use one phone format.

A practical tip: join the ad report, CRM export and sales file in Power Query on one key such as date, source or phone, so you see whether cheap leads became sales. Keep customer data out of shared folders. To review your report structure, ask for a [free audit](/en/request/).

## Checklist

Matching column names, correct types, totals equal to the source, clearly named steps, a stable folder path and a second person able to refresh.

## A first-week practice plan

Connect one CSV file and fix column types, then remove empty and duplicate rows, merge two tables on a product code, combine a folder of files and finally add a new file to test Refresh All. Practise on a copy without confidential data. If stuck, click through the query steps one by one to see where the table went wrong. When several departments rely on many linked tables, consider Power BI or a database.

## Questions and answers

### Is Power Query free?
It is part of Excel and is not sold separately, but you need an Excel licence.

### Does it work on a Mac?
Microsoft lists Excel for Mac, though some sources may differ.

### Do I need code?
No. The M language is there for advanced work.

### Can I use Google Sheets files?
Download them as CSV or Excel and place them in the folder.

Note how long the report took before and how long it takes now.

## Conclusion

Power Query turns repeated cleaning into a process set up once. Test on one report, check the figures and then expand.

## More on this topic

- [AI for Excel and Google Sheets: formulas, cleaning, pivots](/en/blog/ai-for-spreadsheets/)
- [Excel vs Google Sheets: which one for business](/en/blog/excel-vs-google-sheets/)
- [How to build a dashboard with AI: from sheet to panel](/en/blog/how-to-build-a-dashboard-with-ai/)
