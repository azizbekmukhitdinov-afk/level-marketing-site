---
title: How to fix #N/A and #REF! errors in Excel
description: What #N/A, #REF!, #VALUE!, #DIV/0! and #NAME? mean, how to find the cause of an Excel formula error and when to use IFERROR or IFNA.
date: 2026-12-27
slug: how-to-fix-n-a-and-ref-errors-in-excel
type: article
tags: excel, formula errors, n/a, ref
key: excel-da-formulalar-xatolarini-tuzatish
rubric: biznes
cohort: biz3
---

An Excel formula error tells you the cause: #N/A means a value was not found, #REF! that a referenced cell was deleted, #VALUE! a wrong type of data, #DIV/0! division by zero and #NAME? a misspelled function or text without quotes. Fix the cause first, then replace the error with a readable message if needed.

## Error table: meaning and action

| Error | Usual cause | First check |
|---|---|---|
| #N/A | lookup found nothing | spaces and data type |
| #REF! | a cell or column was deleted | the address in the formula |
| #VALUE! | text where a number is expected | cell formats |
| #DIV/0! | zero or empty divisor | the denominator cell |
| #NAME? | typo or missing quotes | spelling |
| ######## | narrow column | widen it |

## How to fix #N/A

This usually comes from [VLOOKUP](/en/blog/how-to-use-vlookup-in-excel/), XLOOKUP or MATCH when nothing is found. Check in order:

1. Is the value in the source? Search with Ctrl+F.
2. Extra spaces: `=TRIM(E2)`.
3. Number versus text: `=VALUE(E2)` or bring the source to one format.
4. Exact match: last argument FALSE or 0.

If a missing value is normal: `=IFNA(VLOOKUP(E2,$A$2:$C$50,3,FALSE),"Not in the list")`.

## How to fix #REF!

#REF! means the place a formula pointed to is gone. Delete column C from a table that uses `=B2+C2+D2` and the formula breaks, while `=SUM(B2:D2)` simply shrinks its range. Press Ctrl+Z at once; if it is too late, type the right address over `#REF!`. VLOOKUP also shows it when the column number exceeds the range width: `=VLOOKUP(E2,A2:D50,5,FALSE)` is wrong for four columns.

## IFERROR or IFNA

`=IFERROR(formula,"")` hides every error, `=IFNA(formula,"")` only #N/A. The second is safer because a broken reference stays visible. With a Russian locale use semicolons. Microsoft's guide: [detect formula errors](https://support.microsoft.com/en-us/excel/detect-formula-errors-in-excel).

## Division by zero: cost per lead

| Campaign (A) | Spend, $ (B) | Leads (C) | Cost per lead (D) |
|---|---|---|---|
| Reels | 120 | 80 | 1.50 |
| Stories | 45 | 0 | no leads |

D2: `=IF(C2=0,"no leads",B2/C2)`. This beats IFERROR because it states the reason.

## From Level Marketing's experience: a hidden error costs money

We are a marketing agency in Tashkent and have worked with more than $700,000 of ad budgets. If the cost-per-lead formula in a report breaks and is covered by an empty cell, a campaign with no leads keeps spending.

Across our ad accounts a lead-form lead averages $0.39 for electronics and tool stores and $0.49 for clinics and medicine. At such low prices one wrong cell visibly shifts the average. We suggest a control line above the report that counts errors: `=SUMPRODUCT(--ISERROR(D2:D500))`. If it is above zero, do not send the figures to anyone.

To check your report together, [request a free audit](/en/request/).

Another rule: let one person change the report formulas and note the date, so you can tell when and after what an error appeared.

Spend five minutes checking before you send a report.

Mark the check in the report header.

Note the cause in one line.

## Find where the error starts

Under Formulas → Formula Auditing, Evaluate Formula calculates step by step and Trace Precedents draws arrows to the cells involved. Splitting a long formula into helper columns helps too. A sturdier lookup method is covered in [INDEX MATCH](/en/blog/index-match-formula-in-excel-with-example/).

## Quick fixes for #VALUE!, #NAME? and hash marks

#VALUE! usually means text where a number belongs. If C2 reads “5 pcs”, `=B2*C2` fails: move the unit into the header and leave a bare number. `=ISTEXT(C2)` shows which cell is text. #NAME? appears for a misspelled function, text without quotes or a function your version lacks. `########` is not an error but a narrow column; double-click the header border.

## Repair a chain at its source

One bad cell breaks dozens of dependent formulas, so start at the beginning rather than the total. If a price lookup in D2 returns #N/A, the amount in E2 and the total in E100 show it too. Fix D2 and the others recover.

## Prevent errors

- Allow only numbers or list values in input cells with Data Validation.
- Define ranges with an Excel table (Ctrl+T).
- Check Trace Dependents before deleting a column.
- Save a copy before large changes.

## Checklist before sending

Look for error cells with F5 → Special → Formulas → Errors, compare the total with the source, clear every filter, check for external links under the Data tab and state date and currency in the header. The silent risk is a range that stops short of new rows: no error appears, yet the number is wrong.

## When to leave an error visible

While building a sheet do not hide errors, since they reveal gaps in the data. Never substitute zero for a missing price; a message such as “No price” stops the manager in time.

## Comment the formula

Beside a complex formula write in one sentence what it calculates and where the data comes from, so the next person can repair it quickly.

## Questions and answers

### How do I find every cell with an error?

F5 → Special → Formulas and keep only Errors ticked.

### SUM fails because of one error. What now?

`=AGGREGATE(9,6,D2:D500)` adds while ignoring errors.

### What is #SPILL!?

The cells a multi-value result needs are occupied.

### Are errors different in Google Sheets?

The names are nearly the same and a hint appears when you hover over the cell.

## Summary

Find the cause before hiding an error. If you cannot trust the numbers in your ad and sales report, book a [free audit](/en/request/).

## More on this topic

- [How to use VLOOKUP in Excel: syntax and example](/en/blog/how-to-use-vlookup-in-excel/)
- [INDEX MATCH formula in Excel with an example](/en/blog/index-match-formula-in-excel-with-example/)
- [Advertising budget spreadsheet template with formulas](/en/blog/advertising-budget-spreadsheet-template/)
