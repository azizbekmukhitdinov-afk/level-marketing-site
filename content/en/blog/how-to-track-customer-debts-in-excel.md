---
title: How to Track Customer Debts in Excel: Table and Formulas
description: How to track customer debts in Excel: a customer table, balance and days-overdue formulas, debt ageing groups, reminder messages and a weekly review routine.
date: 2026-12-27
slug: how-to-track-customer-debts-in-excel
type: article
tags: customer debts, receivables, Excel, customers
key: excel-da-qarzdorlar-hisobini-yuritish
rubric: biznes
cohort: biz3
---

To track customer debts in Excel, give each debt its own row: customer, document, date, amount, due date, amount paid and balance. Balance equals amount minus paid, and days overdue equal today minus the due date. Those two formulas tell you whom to contact first.

## Table columns

| Column | Name | What to enter |
|---|---|---|
| A | Customer | person or company |
| B | Phone | contact |
| C | Document | invoice or contract number |
| D | Debt date | day of delivery or service |
| E | Due date | payment deadline |
| F | Amount | UZS |
| G | Paid | total of partial payments |
| H | Balance | formula |
| I | Days overdue | formula |
| J | Status and next step | note |

Keep phone numbers and other personal data in a file with restricted access; see [Customer database and personal data in Uzbekistan: a guide](/en/blog/customer-database-personal-data-uzbekistan/).

## Formulas

H2: =F2-G2. I2: =IF(AND(H2>0, TODAY()>E2), TODAY()-E2, 0). Use commas or semicolons according to your regional settings. To highlight late rows: Home → Conditional Formatting → New Rule → Use a formula, with =$I2>0.

Total owed by one customer: =SUMIFS(H:H, A:A, "Sardor Trade"). A pivot table gives a per-customer summary.

## Filled example (today is 27.12.2026)

| Customer | Due | Amount | Paid | Balance | Days overdue |
|---|---|---|---|---|---|
| Sardor Trade | 30.11.2026 | 8,000,000 | 3,000,000 | 5,000,000 | 27 |
| Lola salon | 20.12.2026 | 2,400,000 | 0 | 2,400,000 | 7 |
| Umid Construction | 05.01.2027 | 15,000,000 | 5,000,000 | 10,000,000 | 0 |
| Nodira | 10.11.2026 | 1,200,000 | 1,200,000 | 0 | 0 |

This is an illustrative example. Open debt totals UZS 17,400,000, of which 7,400,000 is overdue.

## Ageing analysis

Group debts: not yet due, 1–7 days, 8–30 days, over 30. K2: =IF(H2=0,"Closed",IF(I2=0,"Not due",IF(I2<=7,"1-7",IF(I2<=30,"8-30","30+")))). Sum each group with SUMIFS. If the over-30 group keeps growing, decide whether to stop new credit or ask for a deposit.

## Reminder messages

> Hello [name], the payment of UZS [amount] from [date] is coming due. Write to us if you have questions.

> Hello [name], the payment of UZS [amount] is [number] days late. When can you pay? Please send an exact date so we can note it.

Record the promised date in column J. For a dispute, talk to a lawyer.

## From Level Marketing's experience: log who called and when

Level Marketing is a marketing agency in Tashkent, and replying to an enquiry within 30 minutes is one of our service principles. Our own CRM has an AI assistant that checks the quality of sales calls and reminds the team about leads with no call. The same logic helps with debts: a conversation that is not logged is soon forgotten.

We advise giving every overdue debt an owner and a next-call date, and reviewing rows with an empty column J first at the weekly meeting. To find where enquiries slip through, request a [free audit](/en/request/).

The same habit applies to enquiries and debts: end each conversation with a concrete next step such as "call on 29 December" or "send a new invoice".

## Weekly routine

Every Monday spend 15 minutes: enter new payments in G, sort by lateness and assign the five largest debts. At month end compare the open total with your accounts; the terms are explained in [Accounts receivable and payable: table and templates](/en/blog/accounts-receivable-and-payable/). Plan your own payments with [What Is a Payment Calendar and How to Build It](/en/blog/what-is-a-payment-calendar-and-how-to-build-it/).

## Rules before selling on credit

A sheet counts debts, while agreed terms reduce them. Give sellers a one-page rule: new customers pay up front or 50% in advance; reliable regulars get credit within a limit; 8–30 days late means new goods only with the manager's approval; over 30 days means no credit. The thresholds are illustrative, so adjust them to your margin and cash position. Keep a limit for each regular customer and compare it with current debt using =SUMIFS(H:H, A:A, A2). Ask whether the business could survive if that customer never paid; if not, the limit is too high.

## A short report for the manager

A manager does not need the whole table. Put four lines on a separate sheet: total open debt =SUM(H:H), overdue =SUMIFS(H:H, I:I, ">0"), over 30 days =SUMIFS(H:H, I:I, ">30") and the five largest debtors. In our example the overdue share is 7,400,000 ÷ 17,400,000, about 43%. Track it weekly; if it rises, check whether terms are being agreed, invoices sent late or one large customer is driving it. Every debt should have a basis, such as a contract, invoice or signed receipt.

## Questions and answers

### How do I record partial payments?

Enter the running total in G, or keep a Payments sheet with one row per payment and pull the sum with SUMIFS, which preserves history.

### Should I delete paid debts?

No, hide them with a filter. The history helps you decide whether to offer credit again.

### When is a spreadsheet not enough?

When several people edit at once and records get mixed up, move to a CRM or accounting software.

## Conclusion

A balance formula, a lateness formula, ageing groups and 15 minutes a week are the simplest way to keep debts under control.

## More on this topic

- [Accounts receivable and payable: table and templates](/en/blog/accounts-receivable-and-payable/)
- [Simple Cash Book in Excel for a Small Business](/en/blog/simple-cash-book-in-excel-for-small-business/)
- [What Is a Payment Calendar and How to Build It](/en/blog/what-is-a-payment-calendar-and-how-to-build-it/)
