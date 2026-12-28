---
title: Personal expense tracker in Excel: table and formulas
description: Personal expense tracker in Excel: categories, a transaction log, a monthly SUMIFS summary, limits and a chart, with an example in soums.
date: 2026-12-27
slug: personal-expense-tracker-in-excel
type: article
tags: excel, expenses, budget, tracker
key: excel-da-shaxsiy-xarajatlar-hisobi
rubric: biznes
cohort: biz3
---

A personal expense tracker in Excel needs two sheets: one where each spend is a row (date, category, amount, note) and one that compares monthly limits with actual spending using SUMIFS. A minute of logging a day shows you at month end where the money went.

## The transaction sheet

A "Log" sheet, A1:E5 (illustrative):

| Date | Type | Category | Amount | Note |
|---|---|---|---|---|
| 01.12.2026 | Income | Salary | 7,000,000 | |
| 02.12.2026 | Expense | Food | 420,000 | market |
| 03.12.2026 | Expense | Transport | 60,000 | taxi |
| 05.12.2026 | Expense | Utilities | 310,000 | power, gas |

Pick Type and Category from drop-down lists, or "food" and "Food." will be counted apart. Press Ctrl+T to make the range a table.

## The monthly summary

On a "Summary" sheet enter the first day of the month in B1 (01.12.2026):

`=SUMIFS(Log!$D:$D,Log!$C:$C,A4,Log!$A:$A,">="&$B$1,Log!$A:$A,"<="&EOMONTH($B$1,0))`

| Category | Limit | Spent | Left |
|---|---|---|---|
| Food | 2,400,000 | =SUMIFS(…) | =B4-C4 |
| Transport | 600,000 | =SUMIFS(…) | =B5-C5 |
| Utilities | 500,000 | =SUMIFS(…) | =B6-C6 |
| Savings | 700,000 | =SUMIFS(…) | =B7-C7 |

Turn negative remainders red with Conditional Formatting > Less Than 0.

## Making it visible

Build a bar chart from Category and Spent; see [how to make a chart in Excel](/en/blog/how-to-make-a-chart-in-excel/). Track savings as a share of monthly income and watch whether it rises. If your banking app exports a statement file, you will type less.

## What to write in the note

Keep notes short but clear three months later, such as "gift for mum" or "tap repair", and mark whether a large purchase is one-off or recurring. That helps separate habits from accidents when you set limits.

## From Level Marketing's experience: small sums add up

Level Marketing is a Tashkent marketing agency, three years old, that has managed more than 700,000 dollars of Meta ad budgets. The main lesson of ad reporting applies to personal money too: small amounts grow large, and only categories reveal it.

For instance, in our ad accounts a lead-form lead for tool and electronics stores averages 0.39 dollars, which sounds trivial. Thousands of leads make a real expense. So a report should show both the unit price and the total. Daily coffee or taxi rides behave the same way.

If you run a business, we advise keeping personal and business money in separate files. To check your advertising spend together, [request a free audit](/en/request/).

## Keeping the habit

- Log a purchase at once, or photograph the receipt and enter it in the evening.
- Keep to eight or ten categories.
- Spend five minutes reviewing every Sunday.
- Split large yearly payments such as insurance or repairs into monthly limits.
- Never store card numbers, passwords or SMS codes in the file.

For planning by category read [what a budget is](/en/blog/what-is-a-budget/), and if you want AI to sort entries see the [AI budget planner](/en/blog/ai-budget-planner/).

## Setting limits

Record only in the first month. From the second, start from last month's figures and trim one or two categories, not everything at once. Illustratively, on 7,000,000 soums of income a table might hold 3,100,000 for fixed costs, 2,400,000 for daily spending, 700,000 for savings and 800,000 free. That shows the layout only, since every household differs.

## Hidden spending and the yearly view

If "Other" passes 10%, split it. Total subscriptions with =SUMIFS(D:D,C:C,"Subscriptions"). For a yearly view insert a PivotTable with categories in rows, dates grouped by month in columns and amounts as values; the notes column explains the peaks. A couple sharing a cloud file should add a "Who" column and one agreed category list.

## Categories and a savings goal

Start with food, transport, housing, utilities and phone, health, education, clothing, leisure, gifts and savings, kept on one list that feeds data validation. For a goal, =ROUNDUP((B1-B2)/B3,-3) gives the monthly amount from the target, what you already have and the months left: 6,000,000 with 1,500,000 saved over nine months means 500,000 a month. Once a month compare the sheet with real cash and card balances and log any gap as "Unrecorded".

## After the first month

Ask which category was bigger than expected, which spend you could have skipped and what you will change next. Write the answer under the summary and check it a month later. If you miss a few days, restore large items from the bank statement and carry on from today.

## Questions and answers

### Can I do this on a phone?

Yes, add a row in the Excel or Google Sheets app and the formulas calculate.

### How do I record cash?

Mark a withdrawal as a transfer, not an expense, then log each purchase.

### Where do debts go?

On a separate sheet: who, how much and when. Otherwise they distort the monthly result.

### How long should I track?

At least three months, since one month is skewed by random purchases.

## Conclusion

Two sheets, stable categories and SUMIFS are enough. The daily habit matters more than the formula.

## More on this topic

- [What is a budget? Types, formula and a filled example](/en/blog/what-is-a-budget/)
- [How to make a chart in Excel: pick the type, step by step](/en/blog/how-to-make-a-chart-in-excel/)
- [How to calculate hours worked in Excel](/en/blog/how-to-calculate-hours-worked-in-excel/)
