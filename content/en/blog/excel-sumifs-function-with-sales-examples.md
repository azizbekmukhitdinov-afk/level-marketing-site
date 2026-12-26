---
title: Excel SUMIFS function with sales examples
description: Total sales by manager, product and date with SUMIFS: syntax, a worked sales table, a month-by-month report, wildcards and error checks.
date: 2026-12-27
slug: excel-sumifs-function-with-sales-examples
type: article
tags: excel, sumifs, sales report, formulas
key: excel-sumifs-bilan-shart-boyicha-summa-hisoblash
rubric: biznes
cohort: biz3
---

SUMIFS adds the numbers only in rows that meet one or more conditions: `=SUMIFS(sum_range, criteria_range1, criteria1, …)`. One formula can give you, for instance, a single manager's December sales of one product. There is no need to filter the table and add the visible rows by hand, and the total updates as new sales are entered.

## SUMIFS syntax

The column of amounts always comes first, followed by pairs of range and condition.

`=SUMIFS(D2:D7,B2:B7,"Aziza",C2:C7,"Chair")`

You can use up to 127 pairs and every condition must be true at once. Keep the ranges the same size. The older SUMIF takes one condition and puts the sum range last. See the [Microsoft support page](https://support.microsoft.com/en-us/excel/functions/sumifs-function).

## Worked example on a sales table

Illustrative data sits in A1:D7.

| Date (A) | Manager (B) | Product (C) | Amount, so‘m (D) |
|---|---|---|---|
| 02.12.2026 | Aziza | Chair | 1,350,000 |
| 05.12.2026 | Bekzod | Desk | 2,400,000 |
| 09.12.2026 | Aziza | Desk | 1,200,000 |
| 14.12.2026 | Aziza | Chair | 900,000 |
| 21.12.2026 | Bekzod | Chair | 450,000 |
| 03.01.2027 | Aziza | Chair | 1,800,000 |

All of Aziza's sales: `=SUMIFS(D2:D7,B2:B7,"Aziza")` returns 5,250,000. Chairs only, with the formula above, returns 4,050,000. Read the name from a cell to make the report flexible: `=SUMIFS(D2:D7,B2:B7,F2)`.

## Totals for a date range or a month

A month needs two conditions: on or after the first day, and before the first day of the next month. With 01.12.2026 in F1:

`=SUMIFS(D2:D7,A2:A7,">="&F1,A2:A7,"<"&EDATE(F1,1))`

The result is 6,300,000. The comparison sign goes in quotes and the cell is joined with `&`. Writing `">=F1"` is the most frequent mistake. With a Russian locale, replace commas between arguments with semicolons.

## A report you build once

Put managers in rows, months in columns and copy one formula across the grid. With names in column F and month start dates from G1:

`=SUMIFS($D$2:$D$500,$B$2:$B$500,$F2,$A$2:$A$500,">="&G$1,$A$2:$A$500,"<"&EDATE(G$1,1))`

Note the dollar signs: `$F2` locks the column and `G$1` locks the row.

## From Level Marketing's experience: splitting ad spend

We are a marketing agency in Tashkent; we have managed over $600,000 of Meta ad budgets and present the monthly report in person at the client's office. One grand total is not enough at such a meeting: spend and enquiries need to be split by channel, product and region.

The numbers show why the regional split matters. Across our ad accounts a lead-form lead in B2B and production averages $1.89: $1.33 in the regions and $2.18 in Tashkent. Divide one SUMIFS (spend) by another (leads) and you get the cost for each region. Do not average averages; add up the totals first and divide afterwards.

A related example is the [TEH wholesaler case](/en/blog/case-teh-power-tools/). For a look at your own report, [request a free audit](/en/request/).

Another useful habit: do not type a total row into the data sheet. If it falls inside the range, SUMIFS may count the amounts twice.

Update the report on the same day each time.

Also name who checks the report.

## Special conditions

| What you need | Criterion |
|---|---|
| Products starting with “Chair” | `"Chair*"` |
| Everyone except Aziza | `"<>Aziza"` |
| Orders above 1 million so‘m | `">1000000"` |
| Non-empty cells | `"<>"` |

## When the result is zero

Check whether amounts are stored as text: numbers hugging the left edge often are. TRIM removes stray spaces in names. Dates can be text too, and then the month condition matches nothing. To verify, filter the table and compare the visible total with the formula. A [drop-down list](/en/blog/how-to-create-a-drop-down-list-in-excel/) keeps names spelled the same way.

## Share of sales and target progress

After the total comes the question of whether it is a lot. For a manager's share use `=SUMIFS(D2:D7,B2:B7,F2)/SUM(D2:D7)` and format as a percentage. In the example Aziza has 5,250,000 of 8,100,000, about 65%.

With the target in G2, progress is `=SUMIFS(D2:D7,B2:B7,F2)/G2`. For a monthly target add the date conditions, or a year-to-date sum gets divided by a monthly plan and produces a flattering but wrong figure.

## Average order and number of sales

COUNTIFS counts rows and AVERAGEIFS averages them under the same conditions. For Aziza the table gives 5,250,000 in sales, 4 orders and an average of 1,312,500 so‘m. Put the three side by side and you see whether a drop comes from fewer orders or smaller ones, which call for different action.

## Check that the report adds up

Add a control cell: the totals by manager should equal the grand total, `=SUM(D2:D500)-SUM(G2:G10)`, where column G holds the SUMIFS results. If it is not zero, some sale belongs to nobody because the name is blank, misspelled or new. In an illustrative case with 8,100,000 in total and 7,650,000 by manager, the gap of 450,000 points to one mistyped name.

## Split the report into sheets

Keep data, criteria and results on three sheets. Records are only added to the first, month and manager are chosen on the second and the third holds formulas only, so new sales never break the report.

## Questions and answers

### Can SUMIFS apply an OR condition?

Not directly. Add two formulas together or write `=SUM(SUMIFS(D2:D7,B2:B7,{"Aziza","Bekzod"}))`.

### Can it read another sheet?

Yes, include the sheet name, such as `Sales!D2:D500`.

### What if I need to count rows rather than add them?

Use COUNTIFS.

### Is a pivot table better?

It is quicker for exploring; formulas suit a report with a fixed layout.

## Summary

With clean dates and consistent names SUMIFS keeps your report current on its own. If you want to measure ad returns by channel, start with a [free audit](/en/request/).

## More on this topic

- [How to use COUNTIF in Excel to count duplicates](/en/blog/how-to-use-countif-in-excel/)
- [Excel IF function with business examples](/en/blog/excel-if-function-with-business-examples/)
- [Expense sheet template: columns and formulas](/en/blog/expense-sheet-template/)
