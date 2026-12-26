---
title: Excel IF function with business examples
description: How the IF function works: syntax, sales bonus and discount examples, nested IF and IFS, combining AND with OR, and mistakes to avoid.
date: 2026-12-27
slug: excel-if-function-with-business-examples
type: article
tags: excel, if function, formulas, sales bonus
key: excel-da-if-funksiyasi-bilan-shartli-hisoblash
rubric: biznes
cohort: biz3
---

The Excel IF function tests a condition and returns one value when it is true and another when it is false: `=IF(condition, value_if_true, value_if_false)`. For example, `=IF(B2>=C2,"Target met","Missed")`. Businesses use it to calculate bonuses and discounts, label payments as overdue and warn about low stock.

## IF syntax

The function has three parts: the test, the answer for yes and the answer for no.

| Part | What goes there | Example |
|---|---|---|
| logical_test | a comparison | `B2>=C2` |
| value_if_true | result when true | `B2*3%` |
| value_if_false | result otherwise | `0` |

The comparison signs are `=`, `>`, `<`, `>=`, `<=` and `<>` for “not equal”. Text goes in quotation marks, numbers do not. The official description is on the [Microsoft support page](https://support.microsoft.com/en-us/excel/functions/if-function).

## Example: a sales manager's bonus

Illustrative rule: a manager who reaches the target earns 3% of their sales.

| Manager (A) | Sales, so‘m (B) | Target, so‘m (C) | Bonus (D) |
|---|---|---|---|
| Aziza | 62,000,000 | 50,000,000 | 1,860,000 |
| Bekzod | 41,000,000 | 50,000,000 | 0 |
| Lola | 50,000,000 | 50,000,000 | 1,500,000 |

Put `=IF(B2>=C2,B2*3%,0)` in D2 and copy it down. Lola hit the target exactly, which is why the test uses `>=` and not `>`. On a computer with a Russian locale the arguments are separated by `;` rather than a comma.

## Nested IF and IFS for several levels

With three or more levels you place one IF inside another. Say 100% of target pays 3%, 80% pays 1% and anything lower pays nothing:

`=IF(B2>=C2,B2*3%,IF(B2>=C2*0.8,B2*1%,0))`

Newer versions offer IFS, which is easier to read: `=IFS(B2>=C2,B2*3%,B2>=C2*0.8,B2*1%,TRUE,0)`. Order the tests from strictest to loosest, otherwise the first match swallows the higher level.

## From Level Marketing's experience: tie rewards to results

We are a marketing agency in Tashkent, and our specialists' bonus depends on the client renewing. So we know a bonus rule should fit into one sentence, so that a person understands it without reading the formula.

IF also helps in advertising reports. Across our ad accounts a lead-form lead in education averages $1.59: $1.27 in Tashkent and $2.13 in the regions. Set one threshold and flag everything above it as expensive, and a regional campaign gets switched off unfairly. We suggest keeping the threshold in its own cell, one per region or niche, for instance `=IF(B2>C2,"Check","Fine")`.

To look through your own advertising numbers, [ask for a free audit](/en/request/).

A tip: next to each threshold write a short note in a cell, such as “1% from 80% of target”. A new colleague reads the note rather than the formula and asks fewer questions.

When you change a rule, note the date of the change.

Send the rule to the team in writing too.

## IF with AND and OR

Use AND when both conditions must hold and OR when either is enough.

- `=IF(AND(B2>=C2,E2=0),B2*3%,0)` — target met and no returns.
- `=IF(OR(B2="VIP",C2>5000000),"10% off","No discount")` — VIP customer or a large order.
- `=IF(A2="","",B2*C2)` — an empty row stays empty instead of showing zero.

To add values that meet a condition use [SUMIFS](/en/blog/excel-sumifs-function-with-sales-examples/), not IF; to count them use [COUNTIF](/en/blog/how-to-use-countif-in-excel/).

## Common mistakes

Text without quotation marks produces #NAME?. A percentage written as `"3%"` becomes text and can break later calculations. The deeper the nesting, the easier it is to lose a bracket: move the thresholds into a small table and fetch the rate with an approximate [VLOOKUP](/en/blog/how-to-use-vlookup-in-excel/). When the rule changes you then edit one cell instead of every formula.

## A check before you share the sheet

Feed the formula a value just below the threshold, one exactly on it and one above. Then test an empty row. Four quick inputs catch most errors before anyone's pay depends on the result.

## Example: invoice payment status

You need three states: paid, overdue and pending. With the invoice amount in B, the amount paid in C and the due date in D:

`=IF(C2>=B2,"Paid",IF(D2<TODAY(),"Overdue","Pending"))`

| Invoice, so‘m | Paid | Due | Status (27.12.2026) |
|---|---|---|---|
| 2,000,000 | 2,000,000 | 10.12.2026 | Paid |
| 3,500,000 | 1,000,000 | 20.12.2026 | Overdue |
| 1,800,000 | 0 | 05.01.2027 | Pending |

The order matters: test payment first, otherwise an old but settled invoice shows as overdue.

## A stock warning

With stock in D2 and the minimum in E2: `=IF(D2=0,"Out",IF(D2<=E2,"Reorder","Enough"))`. Set a separate minimum for each product, since a fast seller and a monthly one need different levels. Filter the “Reorder” rows and the supplier list is ready.

## Keep rates in cells, not inside the formula

Rates typed into formulas are the most common nuisance: a discount changing from 5% to 7% means hunting down every formula. Put the threshold in H1 (2,000,000) and the rate in H2 (5%), and use `=IF(B2>=$H$1,B2*(1-$H$2),B2)`. An illustrative order of 2,500,000 so‘m becomes 2,375,000, while one of 1,500,000 is unchanged. When the offer ends, enter zero in H2.

## When you do not need IF

For a plain yes or no the comparison is enough: `=B2>=C2` returns TRUE or FALSE. To turn a negative result into zero, `=MAX(B2-C2,0)` is shorter and easier to read.

## Questions and answers

### How do I test for an empty cell?

Use `=IF(A2="","Not filled in",A2)`.

### Can IF colour a cell?

No. Colour needs [conditional formatting](/en/blog/excel-conditional-formatting-for-due-dates/).

### Can I test part of a text?

Yes: `=IF(ISNUMBER(SEARCH("bulk",A2)),"Wholesale","Retail")`.

### Is IF different in Google Sheets?

The structure is the same; the separator follows the regional settings of the file.

## Summary

Write the rule in words first, turn it into a formula and test the boundary. If your sales and ad thresholds are unclear, we can set them together in a [free audit](/en/request/).

## More on this topic

- [Excel SUMIFS function with sales examples](/en/blog/excel-sumifs-function-with-sales-examples/)
- [How to use COUNTIF in Excel to count duplicates](/en/blog/how-to-use-countif-in-excel/)
- [Employee KPI table template: a ready sheet to copy](/en/blog/employee-kpi-table-template/)
