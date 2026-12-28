---
title: How to filter and sort data in Excel: steps and formulas
description: How to filter and sort data in Excel: the Data tab buttons, multi-level sorting, FILTER and SORT formulas and a worked order table you can copy.
date: 2026-12-27
slug: how-to-filter-and-sort-data-in-excel
type: article
tags: excel, filter, sort, spreadsheets
key: excel-da-filtr-va-saralash
rubric: biznes
cohort: biz3
---

To filter and sort data in Excel, click any cell in your table and open the Data tab. Filter adds arrows to the headers and hides rows that do not match your condition. Sort reorders the rows by one or more columns. Neither deletes anything, so you can always clear the filter and see everything again.

## How to add a filter

Select a cell inside the range and choose Data > Filter. According to [Microsoft's filtering guide](https://support.microsoft.com/en-us/office/filter-data-in-a-range-or-table-01832226-31b5-4568-8806-38c37dcc180e), the header arrow lets you tick values or set a rule through Text Filters or Number Filters, such as Between.

Here is an illustrative table to practise on (A1:E6):

| Date | Client | City | Amount (UZS) | Status |
|---|---|---|---|---|
| 02.12.2026 | Aliyev | Tashkent | 1,250,000 | Paid |
| 03.12.2026 | Karimova | Samarkand | 480,000 | Pending |
| 03.12.2026 | Rahimov | Tashkent | 2,100,000 | Pending |
| 05.12.2026 | Yusupova | Bukhara | 760,000 | Paid |
| 06.12.2026 | Tursunov | Tashkent | 390,000 | Cancelled |

To see unpaid orders from Tashkent, keep Tashkent in City and Pending in Status. Filters add up, so only the Rahimov row remains. Use Clear to remove the conditions.

## Sorting by one column or several

For a single column, click a cell in it and press A to Z or Z to A. For several criteria open Data > Sort and add levels: city alphabetically first, then amount from largest to smallest. You can sort text, numbers, dates and even cell colour ([Microsoft: sort data](https://support.microsoft.com/en-us/office/sort-data-in-a-range-or-table-62d0b95d-2a90-4610-a6ae-2e545c4a4654)).

Never sort one selected column on its own. When Excel offers to expand the selection, accept it, otherwise amounts end up next to the wrong clients.

## FILTER and SORT formulas

Use formulas when you want the result elsewhere and the source untouched. FILTER and SORT work in Microsoft 365, Excel 2021 and Excel 2024.

- Unpaid orders: `=FILTER(A2:E6,E2:E6="Pending","none")`
- Tashkent and above one million: `=FILTER(A2:E6,(C2:C6="Tashkent")*(D2:D6>1000000),"none")`
- Largest amounts first: `=SORT(A2:E6,4,-1)`
- Unpaid, largest first: `=SORT(FILTER(A2:E6,E2:E6="Pending"),4,-1)`

Argument separators depend on regional settings: a comma in English locales, usually a semicolon in Russian or Uzbek settings. In FILTER, `*` means "and" while `+` means "or". Without the third argument, an empty result returns #CALC! ([FILTER function](https://support.microsoft.com/en-us/office/filter-function-f4f7cb66-82eb-4767-8f7c-4877ad80c759)).

## From Level Marketing's experience: filtering a lead sheet

Level Marketing is a marketing agency in Tashkent, three years old, with more than 200 projects behind it. Once ad leads land in a spreadsheet, filtering is the quickest control you have. Our standard is to reply to a lead within 30 minutes, so we advise keeping "Received at" and "Status" columns: every untouched enquiry then collects into one short list.

Across our ad accounts, B2B and production leads from Meta lead forms average 1.89 dollars, at 1.33 in the regions and 2.18 in Tashkent. A gap like that is worth checking in your own file. Add a "Region" column, filter by it and compare how many enquiries become deals in each place, because a cheaper lead is not automatically a better one.

One rule of practice: make status a drop-down list, not free text, or the filter will treat two spellings as two states. If you want a second pair of eyes on the path from ad to order, [request a free audit](/en/request/).

## When filtering goes wrong

| Symptom | Cause | Fix |
|---|---|---|
| Some rows are missing from the filter | A blank row splits the range | Delete it or select the whole range first |
| Numbers sort oddly | Stored as text | Text to Columns or VALUE |
| Dates do not group by month | Dates typed as text | Convert to a real date format |
| The same city appears twice | Extra spaces | Clean with TRIM |
| Total ignores the filter | SUM counts hidden rows too | =SUBTOTAL(109,D2:D6) |

The last row matters most: function code 109 adds only visible cells. In this example all orders total 4,980,000 soums, while the Tashkent filter shows 3,740,000.

For messy files full of duplicates, see how to [clean spreadsheets with AI](/en/blog/clean-spreadsheets-with-ai/).

To put the filtered result on paper, see how to [print a sheet on one page](/en/blog/how-to-print-an-excel-sheet-on-one-page/).

## Questions and answers

### What is the filter shortcut?

On Windows, Ctrl+Shift+L switches filtering on and off while the cursor is inside the table.

### Can I filter by colour?

Yes. The column arrow offers filtering by cell or font colour.

### How do I filter a shared file without disturbing colleagues?

An ordinary filter can change what others see. Put your own view on a separate sheet with FILTER, and the source stays as it was.

### Can I undo a sort?

Press Ctrl+Z straight away. For later, keep a sequence number column and sort by it to restore the original order.

## Conclusion

Use Filter for a quick look, Sort for order and the FILTER and SORT functions for a report that updates itself. A table without blank rows and with fixed status values avoids most problems.

## More on this topic

- [How to make a chart in Excel: pick the type, step by step](/en/blog/how-to-make-a-chart-in-excel/)
- [Excel vs Google Sheets: which one for business](/en/blog/excel-vs-google-sheets/)
- [CRM template in Google Sheets: columns, formulas, routine](/en/blog/crm-template-in-google-sheets/)
