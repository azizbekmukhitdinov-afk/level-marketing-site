---
title: Simple Cash Book in Excel for a Small Business
description: A simple cash book in Excel for a small business: columns, running balance and SUMIFS formulas, a filled example in UZS, daily reconciliation and common mistakes.
date: 2026-12-27
slug: simple-cash-book-in-excel-for-small-business
type: article
tags: cash book, Excel, cash control, small business
key: excel-da-kassa-daftari-yuritish
rubric: biznes
cohort: biz3
---

A simple cash book in Excel for a small business is a table where every cash movement gets its own row: date, document number, note, category, money in, money out and balance. The running balance is the previous balance plus money in minus money out. At the end of each day you compare it with the cash you count.

## Why keep a cash book

It shows where money came from and where it went. The owner can answer three questions: how much should be in the till today, which expense has grown, and how much was taken for personal use. This is a management sheet. It does not replace official cash documents, a fiscal register or receipts, so check the legal procedure with your accountant. Related reading: [What is cash discipline: rules, checks and a template](/en/blog/what-is-cash-discipline/) and [Online cash register rules in Uzbekistan: who issues receipts](/en/blog/online-cash-register-requirements/).

## Columns

Row 1 holds headers, entries start in row 2:

| A: Date | B: Doc no. | C: Note | D: Category | E: In | F: Out | G: Balance |
|---|---|---|---|---|---|---|
| 01.12 | — | Opening balance | Balance | | | 1,500,000 |
| 01.12 | 001 | Retail takings | Sales | 4,200,000 | | 5,700,000 |
| 01.12 | 002 | Delivery | Transport | | 180,000 | 5,520,000 |
| 01.12 | 003 | Packaging bought | Materials | | 320,000 | 5,200,000 |
| 01.12 | 004 | Deposited at bank | Deposit | | 3,000,000 | 2,200,000 |

This is an illustrative example. Turn the range into a table (Insert → Table, Ctrl+T) and formulas copy themselves to new rows.

## Formulas

Type the opening balance in G2. In G3 enter =G2+E3-F3 and fill down. For a monthly category total on another sheet use =SUMIFS(Cash!F:F, Cash!D:D, "Transport", Cash!A:A, ">="&B1, Cash!A:A, "<="&B2), where B1 and B2 hold the first and last day of the month. Depending on regional settings the separator is a comma or a semicolon. See [Microsoft's SUMIFS page](https://support.microsoft.com/en-us/office/sumifs-function-c9e748f5-7ea7-455d-9406-611cebce642b).

To keep categories consistent, add a drop-down through Data → Data Validation: Sales, Rent, Wages, Materials, Transport, Taxes, Owner draw, Deposit.

## Daily reconciliation

In the evening count the cash and fill in three lines:

> Balance per sheet: ______ UZS
> Cash counted: ______ UZS
> Difference and reason: ______

If the sheet shows 2,200,000 and you count 2,150,000, do not close the day until the 50,000 is explained. Record a difference on its own line rather than adjusting figures.

## From Level Marketing's experience: give ad spend its own line

Level Marketing is a marketing agency in Tashkent trusted by more than 30 brands, with over $700,000 of ad budgets managed. We advise giving advertising its own category in the cash or bank sheet so it does not blend with rent and materials. You can then place it next to the number of enquiries and work out what each one costs.

For scale, across our accounts a lead-form enquiry averages $1.59 in education and $4.39 in furniture. These are ad figures, not sales, so record enquiries and sales separately. To review your budget together, request a [free audit](/en/request/).

Put one rule on the till: nobody records a payment later "from memory".

## Common mistakes

- Money in and out in one column with signs: filters and totals go wrong.
- Owner withdrawals booked as business expenses: see [How to Separate Business and Personal Money: 7 Steps](/en/blog/how-to-separate-business-and-personal-money/).
- Typing over the balance formula.
- Card payments entered in the cash book: keep a separate sheet for cards and bank.
- Expenses with no receipt: at least keep a note and a photo.

## When a spreadsheet is not enough

Dozens of entries a day, several cashiers or branches call for accounting software, because a sheet makes it hard to see who changed a row. To see upcoming payments, add [What Is a Payment Calendar and How to Build It](/en/blog/what-is-a-payment-calendar-and-how-to-build-it/). The article [Cash gap: why a profitable business runs out of money](/en/blog/cash-gap/) explains why a profitable business can still run out of cash.

## Month-end summary

At month end, total the categories. An illustrative example: opening balance 1,500,000, takings 96,000,000, materials 41,000,000, transport 4,500,000, owner draw 12,000,000, bank deposits 37,000,000, closing balance 3,000,000. The check is opening plus money in minus all money out, so 1,500,000 + 96,000,000 − 94,500,000 = 3,000,000. Owner draws and bank deposits are not business expenses, so keep them apart when you calculate profit. After closing, protect the sheet (Review → Protect Sheet) and fix errors with a correcting row rather than deleting one.

## The first week

On day one set up the columns and opening balance. Then get the cashier into the habit of recording each transaction immediately. At the end of the week check that differences are explained, document numbers run in order and bank deposits match the statement.

## Questions and answers

### Does each cashier need a separate sheet?

One shared table with a cashier column is often enough, with totals via filters. Separate sheets make sense when the tills are physically separate.

### When should I start a new file?

A sheet per month is practical: carry the closing balance into G2 of the next one.

### Can I keep it on a phone?

Yes, with mobile Excel or Google Sheets, but protect the formula columns.

## Conclusion

Seven columns, one balance formula and a daily count are the core of a cash book. Watch the categories for a week and merge the ones you do not need.

## More on this topic

- [What is cash discipline: rules, checks and a template](/en/blog/what-is-cash-discipline/)
- [How to make a cash flow statement: 2 methods and template](/en/blog/how-to-make-a-cash-flow-statement/)
- [How to Track Customer Debts in Excel: Table and Formulas](/en/blog/how-to-track-customer-debts-in-excel/)
