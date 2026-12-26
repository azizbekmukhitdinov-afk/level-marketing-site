---
title: Excel conditional formatting for due dates
description: Highlight overdue and upcoming payments in Excel with conditional formatting formulas, a worked table, rule management and Google Sheets.
date: 2026-12-27
slug: excel-conditional-formatting-for-due-dates
type: article
tags: excel, conditional formatting, due dates, google sheets
key: excel-da-shartli-formatlash-qanday-qilinadi
rubric: biznes
cohort: biz3
---

Conditional formatting colours cells automatically when they meet a condition. For due dates, select the range, open Home → Conditional Formatting → New Rule → Use a formula to determine which cells to format, enter the formula and choose a colour. Overdue rows turn red and payments coming up soon turn yellow.

## Built-in rules without formulas

Simple cases need no formula: Highlight Cells Rules offers Greater Than, Between, Text that Contains, A Date Occurring and Duplicate Values. To mark debts above 5 million so‘m, select the amount column and enter 5000000 under Greater Than.

## Formulas for payment due dates

To colour a whole row you need a formula rule. An illustrative table:

| Customer (A) | Amount, so‘m (B) | Due (C) | Paid (D) |
|---|---|---|---|
| Ravshan shop | 3,200,000 | 20.12.2026 | No |
| Nur LLC | 7,500,000 | 30.12.2026 | No |
| Oila cafe | 1,100,000 | 15.12.2026 | Yes |

Select A2:D100 starting at A2 and add two rules:

| State | Formula | Colour |
|---|---|---|
| Overdue | `=AND($C2<>"",$C2<TODAY(),$D2<>"Yes")` | red |
| Due within 7 days | `=AND($C2>=TODAY(),$C2<=TODAY()+7,$D2<>"Yes")` | yellow |

On 27.12.2026 the Ravshan row is red, Nur is yellow and Oila stays plain. The dollar in `$C2` locks the column while the row number moves, so the whole row is coloured. With a Russian locale use semicolons between arguments. The method is described on the [Microsoft support page](https://support.microsoft.com/en-us/excel/use-conditional-formatting-to-highlight-information-in-excel).

## Managing rules and their order

Conditional Formatting → Manage Rules lists every rule so you can edit, delete or reorder them. When two rules match the same cell, the one higher in the list takes priority. Copying rows tends to split and multiply rules, so tidy them up now and then.

## From Level Marketing's experience: a colour should lead to an action

We are a marketing agency in Tashkent and work to replying to an incoming lead within 30 minutes. The same idea fits a spreadsheet: let an unanswered enquiry stand out, not only an unpaid bill.

In B2B and production a lead-form lead across our ad accounts averages $1.89, and for such buyers a call button often works better than a form. A lead you paid for and left waiting is money wasted. We suggest logging the enquiry time in column A and the call time in B, then colouring red with `=AND($B2="",$A2<>"",NOW()-$A2>TIME(0,30,0))`. The formula refreshes when the sheet recalculates.

To check how fast your sales team responds, [request a free audit](/en/request/).

Another suggestion: give each colour one action and one owner. Write the rule at the top of the sheet: red means call today, yellow means remind this week.

It also helps to note the number of red rows every Monday.

Describe the rules in a note on the sheet.

Review the thresholds quarterly.

## Conditional formatting in Google Sheets

Select the cells, open Format → Conditional formatting, choose Custom formula is from the condition list and enter the formula. To refer to another sheet, [Google's help page](https://support.google.com/docs/answer/78413?hl=en) points to the INDIRECT function.

## When a rule does not fire

A date typed as text will not compare: switch the cell to General format and a real date turns into a number while text stays the same. The row in your formula must match the first row of the selected range. To show how many days are left, use the method for [days between two dates](/en/blog/how-to-calculate-days-between-dates-in-excel/).

## Keep a text status beside the colour

Colour is visible but not always easy to count or filter, so add a text column. In E2:

`=IF(D2="Yes","Closed",IF(C2<TODAY(),"Overdue "&(TODAY()-C2)&" days",(C2-TODAY())&" days left"))`

On 27.12.2026 this shows 7 days overdue for Ravshan, 3 days left for Nur and Closed for Oila. The overdue amount is then one formula: `=SUMIFS(B2:B100,C2:C100,"<"&TODAY(),D2:D100,"No")`, which gives 3,200,000 so‘m in the example.

## Three reminder steps

A week before, send a polite message (yellow). On the due date, call (orange) with `=AND($C2=TODAY(),$D2<>"Yes")`, placed above the yellow rule so the wider condition does not override it. Once overdue, show the manager and agree a new date (red). Stop If True keeps lower rules from firing.

## If the sheet slows down

Rules using TODAY over thousands of rows make a file heavy. Apply them to the used range only and move settled records to an archive sheet.

## Test a rule before using it

Try a new rule on five rows first: a past date, today, three days ahead, ten days ahead and an empty cell. With today as 27.12.2026 you should see red, yellow, yellow, plain and plain (today turns orange if you added the due-date rule). A red empty cell is the usual mistake, because Excel treats blank as zero, a very old date; the `$C2<>""` test prevents it.

## A note for new staff

Add three lines at the top saying what red and yellow mean and when a row stays plain, and name who marks an invoice as paid, so nobody chases a customer who has already settled.

## Archive

Move paid rows to an archive sheet each month end.

## Questions and answers

### Can I sort by colour?

Yes, the filter menu has Sort by Color.

### How many colours should I use?

Two or three: red for now, yellow for soon, plain for no action.

### Do colours print?

On a colour printer yes; for black and white keep a status column too.

### How do I copy the format to another range?

Use Format Painter and then check the references in the formula.

## Summary

A few rules turn a table into a reminder. If tracking debts and leads no longer fits in a sheet, we can choose a solution in a [free audit](/en/request/).

## More on this topic

- [Excel IF function with business examples](/en/blog/excel-if-function-with-business-examples/)
- [How to calculate days between dates in Excel](/en/blog/how-to-calculate-days-between-dates-in-excel/)
- [Accounts receivable and payable: table and templates](/en/blog/accounts-receivable-and-payable/)
