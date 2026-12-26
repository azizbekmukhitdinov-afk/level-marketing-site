---
title: Google Sheets QUERY Function Examples for Sales Data
description: Google Sheets QUERY function examples: syntax, select, where, group by, order by, date filters and ready-made formulas on a small shop sales table you can copy.
date: 2026-12-27
slug: google-sheets-query-function-examples
type: article
tags: Google Sheets, QUERY, formulas, sales report
key: google-sheets-da-query-funksiyasi
rubric: biznes
cohort: biz3
---

Google Sheets QUERY function examples all follow one pattern: =QUERY(A1:E100, "select B, sum(E) group by B", 1). The formula filters, totals and sorts rows in one step. The query language resembles SQL, but columns are addressed by letter (A, B) rather than by header name.

## Syntax

QUERY takes three arguments: the data range, the query text in quotes and the number of header rows (optional). If you omit the third, Google guesses it, so it is safer to write 1 or 0. The official description is in [Google's help page](https://support.google.com/docs/answer/3093343). The argument separator depends on the locale (comma or semicolon); column lists inside the query itself are always separated by commas.

If one column mixes numbers and text, the type is decided by the majority and the rest is treated as empty. Do not type words such as "negotiable" into an amount column.

## Sample table

Illustrative shop sales sit in A1:E7 (A date, B manager, C product, D quantity, E amount in UZS):

| A: Date | B: Manager | C: Product | D: Qty | E: Amount |
|---|---|---|---|---|
| 01.12 | Aziza | Carpet | 2 | 3,200,000 |
| 01.12 | Bekzod | Curtains | 5 | 2,500,000 |
| 02.12 | Aziza | Curtains | 3 | 1,500,000 |
| 03.12 | Dilnoza | Carpet | 1 | 1,600,000 |
| 04.12 | Bekzod | Carpet | 4 | 6,400,000 |
| 05.12 | Aziza | Blanket | 6 | 2,400,000 |

## Ready-made formulas

| Task | Formula |
|---|---|
| Aziza's sales only | =QUERY(A1:E7,"select * where B = 'Aziza'",1) |
| Deals above UZS 2 million | =QUERY(A1:E7,"select B, C, E where E > 2000000",1) |
| Total by manager | =QUERY(A1:E7,"select B, sum(E) group by B order by sum(E) desc",1) |
| Three largest deals | =QUERY(A1:E7,"select * order by E desc limit 3",1) |
| Custom header | =QUERY(A1:E7,"select B, sum(E) group by B label sum(E) 'Total'",1) |

The manager summary returns Bekzod 8,900,000, Aziza 7,100,000 and Dilnoza 1,600,000, a total of UZS 17,600,000.

## Filtering by date

Dates are written as date 'yyyy-mm-dd', not as plain text. From 3 December: =QUERY(A1:E7,"select * where A >= date '2026-12-03'",1). To read the date from a cell, build the string: ="select * where A >= date '"&TEXT(G1,"yyyy-mm-dd")&"'". The user then changes only G1.

Text filters use single quotes: where C = 'Curtains'. For partial matches use contains: where C contains 'Carp'.

## From Level Marketing's experience: write the question first

Level Marketing is a three-year-old marketing agency in Tashkent that has managed more than $600,000 of Meta ad budgets. At that volume a table that answers no question is just a list. We advise writing the question as one sentence before the formula: "which source brings the cheapest lead?" or "which manager has leads with no reply?".

One difference worth looking for: across our ad accounts, a Tashkent-only audience costs more than a country-wide one in most niches, for example $0.68 against $0.45 for a tools store. Add a region column and group by it. To review your report with us, ask for a [free audit](/en/request/).

A second tip: write that question above each formula on the report tab. A month later a colleague will still know why the table exists.

## Common errors

- "Unable to parse query string": quotes are mixed up; use double quotes outside and single quotes inside.
- Empty result: the date was typed as text; format the cells as dates.
- #REF!: something else occupies the output area.
- Column letters fail: if the range comes from IMPORTRANGE or a {} array, write Col1, Col2.
- Case: where B = 'aziza' will not match Aziza; use where lower(B) = 'aziza'.

## When to use QUERY and when not

For a total with one condition, SUMIFS is enough. For several columns with grouping and sorting, QUERY is shorter. To merge files, see [How to Use IMPORTRANGE in Google Sheets, With Examples](/en/blog/how-to-use-importrange-in-google-sheets/). If you need charts and filters on a dashboard, look at [Looker Studio report for business owners: step-by-step build](/en/blog/looker-studio-report-template/). The column order for bookkeeping tables is covered in [Simple Cash Book in Excel for a Small Business](/en/blog/simple-cash-book-in-excel-for-small-business/).

## Several conditions, pivot and averages

Combine conditions with and or or: =QUERY(A1:E7,"select A, B, E where C = 'Carpet' and E > 2000000",1) leaves two rows, Aziza (3,200,000) and Bekzod (6,400,000).

To see managers side by side for each product, use pivot: =QUERY(A1:E7,"select C, sum(E) group by C pivot B",1). Count and avg reveal deal numbers and ticket size: =QUERY(A1:E7,"select B, count(E), avg(E) group by B",1). Aziza has three deals averaging about UZS 2,366,667, while Bekzod has two averaging 4,450,000, a difference the total alone hides.

## Building a query step by step

Start with select *, add where and check the rows, then add group by, order by and label. Order matters: select, where, group by, pivot, order by, limit, label.

## Questions and answers

### Can I use header names instead of letters?

A normal range uses column letters. The header text does not work as an identifier in the query.

### Can the result appear on another sheet?

Yes: =QUERY(Sales!A1:E500, "select B, sum(E) group by B", 1) works from any tab.

### Does QUERY change the source data?

No. It only reads and outputs the result separately.

## Conclusion

Five words (select, where, group by, order by, label) cover most reports. Write your question, adapt an example to your range and check one result row by hand.

## More on this topic

- [How to Use IMPORTRANGE in Google Sheets, With Examples](/en/blog/how-to-use-importrange-in-google-sheets/)
- [CRM template in Google Sheets: columns, formulas, routine](/en/blog/crm-template-in-google-sheets/)
- [Excel prompts: 22 ready-made prompts and a formula check](/en/blog/excel-prompts/)
