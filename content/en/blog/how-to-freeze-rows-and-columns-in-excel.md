---
title: How to freeze rows and columns in Excel and Sheets
description: Freeze the header row and first column in Excel and Google Sheets, lock several rows at once, unfreeze them and repeat headers when printing.
date: 2026-12-27
slug: how-to-freeze-rows-and-columns-in-excel
type: article
tags: excel, freeze panes, header row, google sheets
key: excel-da-sarlavha-qatorini-muzlatish
rubric: biznes
cohort: biz3
---

To freeze the top row in Excel, open View → Freeze Panes → Freeze Top Row; the header then stays visible as you scroll down. To lock rows and columns together, select the cell below and to the right of them and choose Freeze Panes. Undo it with Unfreeze Panes.

## Freeze the top row or first column

The View tab has ready-made options that need no selection.

| What you want | Command |
|---|---|
| Row 1 only | Freeze Top Row |
| Column A only | Freeze First Column |
| Both | select B2 → Freeze Panes |
| Cancel | Unfreeze Panes |

## Freeze several rows and columns

There is one rule: everything above and to the left of the selected cell gets frozen. If rows 1–3 hold a title and filters and columns A–B hold date and customer, select C4.

An illustrative layout:

| | A | B | C | D |
|---|---|---|---|---|
| 1 | December sales | | | |
| 2 | Manager: all | | | |
| 3 | Date | Customer | Product | Amount, so‘m |
| 4 | 02.12 | Aziz | Chair | 450,000 |

Here you pick C4. Scroll to the very top of the sheet before using the command. If row 1 is off screen when you freeze, the rows above the view end up hidden. The steps are on the [Microsoft support page](https://support.microsoft.com/en-us/excel/get-started/freeze-panes-to-lock-rows-and-columns).

## Repeat the header on every printed page

Freezing affects the screen only. For the header to repeat on paper, open Page Layout → Print Titles and enter `$1:$1` under Rows to repeat at top. Then check page two in print preview.

## Freeze versus Split

Freeze keeps headers in place. Split divides the window into panes that scroll on their own, which helps when comparing the top and bottom of one sheet. For an everyday table, freezing is enough.

## From Level Marketing's experience: a report has to be readable at the client's desk

We are a marketing agency in Tashkent and present each monthly report in person at the client's office. Open a 200-row sheet with no visible header and the listener soon loses track of which column is leads and which is spend.

In furniture and interiors a lead-form lead across our ad accounts averages $4.39: interior design is the most expensive direction, while ready furniture and mattresses can cost much less. With the product name column frozen too, it stays clear what each number refers to when you scroll right. Before a meeting we suggest freezing the header and the name column and setting the zoom to fit one screen.

To go through the structure of your report, [ask for a free audit](/en/request/).

One more habit: before sending a report, scroll back to the top and save, so the recipient opens it at the header.

Set the frozen panes in the report template itself.

Show a new colleague how the template works.

Tell the team when the template changes.

## Freezing in Google Sheets

Select a row or column, open View → Freeze and choose how many rows or columns to lock. The same menu has the options for no frozen rows or columns. See the [Google help page](https://support.google.com/docs/answer/9060449?hl=en).

## When freezing does not work

The command is inactive while a cell is being edited, so press Enter or Esc. It does not apply in Page Layout view; return to Normal. If part of the sheet will not scroll, clear an earlier freeze first. Each sheet keeps its own setting.

## What to freeze in different tables

The right spot depends on the layout. For a list of enquiries use Freeze Top Row. For a stock sheet select B2 so both the header and product code stay. For a report with months across and two header rows select B3, keeping the measure names visible as you move right. Do not freeze too much: on a small laptop many locked rows eat the working area. Three rows is a sensible ceiling.

## Prepare the header itself

A frozen row helps when names are short and precise: “Date”, “Customer”, “Amount, so‘m”. Wrap long ones onto two lines. Avoid merged cells, which get in the way of filtering and sorting. Put a filter on the header with Ctrl+Shift+L and you can narrow the data straight from the frozen row.

## Two sheets side by side

To see two sheets of one file at once, choose View → New Window and then Arrange All. Each window freezes independently, so both headers stay visible.

## Viewing on a phone

Managers often open a report on a phone, where frozen rows take a lot of space, so one header row and one name column are enough. Make a “Summary” sheet with five or six key figures pulled by formula, freeze its first row, put it first in the file and check it on a phone before sending.

## Similar commands that differ

Hide removes a row or column from view, Group folds them with a button and Freeze keeps them on screen. With many spare columns, group them first so the frozen column takes a smaller share.

## Save the view

Save, reopen and check that the panes stay.

## Questions and answers

### Can I freeze a row in the middle of the table?

No. Only what lies above and left of the selected cell can be frozen.

### Do I need it for an Excel table (Ctrl+T)?

A long table shows headings in place of column letters, but freezing the first column is still useful.

### Will others see the frozen panes?

The setting is saved with the file; mobile apps may look a little different.

### Does freezing protect the data?

No. For that there is [password protection of the sheet](/en/blog/how-to-protect-an-excel-sheet-with-a-password/).

## Summary

In a long table lock the header first: select B2 and click Freeze Panes. If your enquiry and ad reports need order, start with a [free audit](/en/request/).

## More on this topic

- [How to protect an Excel sheet with a password](/en/blog/how-to-protect-an-excel-sheet-with-a-password/)
- [Excel keyboard shortcuts for daily work](/en/blog/excel-keyboard-shortcuts-for-daily-work/)
- [Expense sheet template: columns and formulas](/en/blog/expense-sheet-template/)
