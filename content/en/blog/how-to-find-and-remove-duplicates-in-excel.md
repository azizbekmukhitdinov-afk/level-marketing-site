---
title: How to find and remove duplicates in Excel safely
description: Highlight repeated values, delete duplicates with the Excel command, build a unique list with UNIQUE and clean a Google Sheet without loss.
date: 2026-12-27
slug: how-to-find-and-remove-duplicates-in-excel
type: article
tags: excel, duplicates, data cleaning, customer database
key: excel-da-takroriy-qiymatlarni-topish-va-ochirish
rubric: biznes
cohort: biz3
---

To find duplicates in Excel, select the column and choose Home → Conditional Formatting → Highlight Cells Rules → Duplicate Values. To delete them use Data → Remove Duplicates. Removal permanently erases rows, so copy the sheet first and check the highlighted values before you delete anything.

## Find duplicates by highlighting

This method deletes nothing, it only shows the repeats, so begin here.

1. Select the column to check, for example B2:B500.
2. Home → Conditional Formatting → Highlight Cells Rules → Duplicate Values.
3. Pick a colour and click OK.
4. Add a filter (Ctrl+Shift+L) and filter by that colour.

To see how often each value occurs, put `=COUNTIF($B$2:$B$500,B2)` in the next column, as explained in [counting duplicates with COUNTIF](/en/blog/how-to-use-countif-in-excel/).

## Removing duplicates: which columns to tick

The command keeps the first matching row and deletes the rest. You decide which columns are compared.

| Name | Phone | Product | Phone only | All three |
|---|---|---|---|---|
| Aziz | 901112233 | Chair | stays | stays |
| Aziz | 901112233 | Desk | deleted | stays |
| Aziz | 901112233 | Chair | deleted | deleted |

The data is illustrative, but the main risk is clear: tick only the phone and the customer's second order disappears. Click a cell in the table → Data → Remove Duplicates → choose columns → OK. Excel reports how many rows were removed; press Ctrl+Z at once if something is wrong. See the [Microsoft support page](https://support.microsoft.com/en-us/excel/get-started/filter-for-unique-values-or-remove-duplicate-values).

## Keep the newest record

Because the first row survives, sort the table by date from newest to oldest before removing. The customer's latest state then stays. If dates are stored as text the sort will be wrong, so check that first.

## A unique list with a formula

To get a list without repeats and leave the source untouched, recent versions offer `=UNIQUE(B2:B500)`. The result spills into a separate column and updates with the data. In older versions use Data → Advanced → Unique records only.

## From Level Marketing's experience: repeated numbers confuse ad reports

We are a marketing agency in Tashkent. Our Meta accounts hold a large volume of lead-form data: in education about 92,000 leads at an average of $1.59. A free first step such as a trial lesson or master class makes leads in this niche several times cheaper, and one person may sign up for such offers more than once.

Our advice is not to delete repeats straight away. Add a “first source” column first, so you keep the advert that brought the person in originally and the next budget goes to the right one. A blind clean-up by phone number wipes that out.

We can check how your data flows in a [free audit](/en/request/).

One more practical step: write the cleaning rule on a separate sheet, stating which column is the key, which record survives and who approves deletion, so the result does not depend on who runs it.

Note the number of rows left after cleaning.

Name the cleaned copy with a date.

## What to clean before deleting

Stray spaces make identical entries look different; remove them with `=TRIM(B2)`. Bring phone numbers to one format. Dates formatted differently may be treated as different values. For a large, messy list [cleaning spreadsheets with AI](/en/blog/clean-spreadsheets-with-ai/) can help, but do not upload customer data to open services.

## Remove duplicates in Google Sheets

Select the range and choose Data → Data cleanup → Remove duplicates, then say whether there is a header and which columns to include. The same menu offers Trim whitespace. According to Google's help page, cells that differ only in letter case also count as duplicates.

## Merging two lists and cleaning them

Duplicates usually appear when lists are combined, for example ad enquiries and shop visitors. Make the column order and headers identical, add a Source column and fill it on every row, paste one list under the other, bring phones to one format, sort by date and only then remove duplicates. Without the source column you can no longer tell which channel worked.

## Predict how many rows will go

Count unique numbers with `=COUNTA(UNIQUE(C2:C500))` and filled rows with `=COUNTA(C2:C500)`. The difference estimates the removals: in an illustrative list of 480 rows with 431 unique numbers, 49 are surplus. Blank cells inside the range add one to the unique count, so end the range exactly at the last row.

## Nearly identical records

“Aziz Karimov” and “Karimov Aziz” are different to Excel. Compare on an exact key such as phone or contract number, and review doubtful rows by hand.

## Where duplicates come from

Fixing the source beats cleaning again and again. A person submits a form twice, two managers enter the same customer, files are copied by hand, phones are typed in different ways or an old file is loaded again. One shared table, a search by phone before entry and a single number format remove most of it. A validation rule does not stop pasted values, so keep a short weekly check.

## Check after removal

Compare row count, sales total and number of unique phones before and after. Fewer unique phones means too much was deleted; a lower total suggests that second orders are gone.

## Questions and answers

### Why is Remove Duplicates greyed out?

The sheet may be protected or the data may be outlined. Try removing the grouping.

### How do I find repeats across two sheets?

If `=COUNTIF(Sheet2!$B:$B,B2)>0` is TRUE, the number is on the second sheet too.

### Can I restore deleted rows?

With Ctrl+Z while the file is open; otherwise only from your copy.

### Can I block duplicates at entry?

Yes: Data Validation → Custom with `=COUNTIF($B$2:$B$500,B2)=1`.

## Summary

The order is simple: copy, highlight, clean and only then delete. To connect your customer list with ad leads, book a [free audit](/en/request/).

## More on this topic

- [How to use COUNTIF in Excel to count duplicates](/en/blog/how-to-use-countif-in-excel/)
- [How to create a drop down list in Excel step by step](/en/blog/how-to-create-a-drop-down-list-in-excel/)
- [Customer database sheet template: columns and status](/en/blog/customer-database-sheet-template/)
