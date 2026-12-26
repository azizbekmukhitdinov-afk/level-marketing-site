---
title: What Is a Payment Calendar and How to Build It
description: What is a payment calendar and how to build it: plan receipts and payments by date, use a balance formula, follow a UZS example and avoid a cash gap in advance.
date: 2026-12-27
slug: what-is-a-payment-calendar-and-how-to-build-it
type: article
tags: payment calendar, cash flow, finance, planning
key: tolov-kalendari-nima-va-qanday-tuziladi
rubric: biznes
cohort: biz3
---

A payment calendar is a short-term plan showing on which dates money will arrive and which payments will go out. It gives the expected balance for each day and warns you in advance when cash will run short. To build it you need the opening balance, expected receipts and compulsory payments.

## Why you need one

A business can be profitable and still have an empty account on payday, because a customer has not paid yet while rent is due. A calendar shows that gap weeks ahead and gives you time to act: ask for a deposit earlier, agree a later date with a supplier or postpone a purchase. See also [Cash gap: why a profitable business runs out of money](/en/blog/cash-gap/).

## How to build it in six steps

1. Write today's balance in the bank and the till.
2. Enter compulsory dated payments: wages, rent, taxes, loan, utilities.
3. Add confirmed receipts: contract payments and customer debts with a date.
4. Mark possible receipts in a separate column and do not count them in full.
5. Calculate the balance for every day.
6. Compare with actuals weekly and extend the next week.

Tax deadlines depend on your regime and legal form, so confirm them with an adviser or an official calendar.

## Formula

In Excel or Google Sheets use A date, B operation, C in, D out, E balance. Put the opening balance in E2 and =E2+C3-D3 in E3. Highlight negative balances with conditional formatting =$E2<0. For a weekly total: =SUMIFS(C:C,A:A,">="&G1,A:A,"<="&G2). Separators depend on regional settings.

## Example in UZS

An illustrative two weeks, opening balance 20,000,000:

| Date | Operation | In | Out | Balance |
|---|---|---|---|---|
| 01.02 | Opening | | | 20,000,000 |
| 03.02 | Supplier | | 18,000,000 | 2,000,000 |
| 05.02 | Rent | | 9,000,000 | −7,000,000 |
| 07.02 | Customer payment | 25,000,000 | | 18,000,000 |
| 10.02 | Wages | | 22,000,000 | −4,000,000 |
| 12.02 | Sales takings | 15,000,000 | | 11,000,000 |

The calendar shows shortfalls on 5 and 10 February although the two weeks end positive. Options: agree to pay rent after the 7th or ask the customer for part of the money on the 4th. Check: 20,000,000 + 40,000,000 in − 49,000,000 out = 11,000,000.

## From Level Marketing's experience: put advertising in the calendar

Level Marketing is a marketing agency in Tashkent with more than 25 specialists and over $600,000 of ad budgets managed. Ad spend often drops out of the calendar because it is charged to a card in small daily amounts. We advise entering the weekly sum on its own line in advance and comparing it with actuals. In a lean week you can then lower the budget deliberately instead of having a payment fail and a campaign stop.

To judge spend against results, look at lead cost: across our accounts it averages $1.89 in B2B and production and $1.59 in education. A lead is not a sale, so enter only confirmed money as receipts. For help with the plan, request a [free audit](/en/request/).

## Order of payments

When cash does not cover everything, decide the order in advance: first wages, taxes and loan payments, which cannot slip; then the key supplier and rent, which move only by agreement; then equipment and repairs; and last the owner's dividends. Check penalties in your contracts.

## Calendar versus budget

A budget ([What is a budget? Types, formula and a filled example](/en/blog/what-is-a-budget/)) is the plan of income and expenses for a month or year, while the payment calendar tracks money by date. It also differs from a profit report, which records revenue by contract, not cash in the account. Past cash movements are covered in [Cash flow statement: why profit is not money in the bank](/en/blog/cash-flow-statement/).

## Common mistakes

Assuming every debtor pays on time, forgetting taxes and holiday pay, not updating weekly and mixing till and bank into one balance, which hides a cash shortage.

## Plan against actual

Add an Actual column. Each Friday compare planned and real receipts and payments and note the cause of any gap in a word. After a month you see which customers are always late. In an illustrative case, a 25,000,000 receipt planned for 7 February arrives on the 11th: on payday, the 10th, the balance would fall to −29,000,000, not −4,000,000. So write a fallback for every large receipt: ask for a deposit, split the payment or use the reserve. Also run three scenarios, base, cautious and bad, and trust the plan only if all three stay positive.

## Questions and answers

### How far ahead should I plan?

A practical start is 4–6 weeks by day and then a quarter by week.

### Who maintains it?

The accountant or a manager enters data and the owner approves payments weekly.

### What if the balance turns negative?

Note the date and amount, then compare bringing receipts forward, moving a payment or using a reserve. See [How Much Cash Reserve a Small Business Needs](/en/blog/how-much-cash-reserve-a-small-business-needs/).

## Conclusion

It is a simple table, but only weekly updates make it useful. Write today's balance, add two weeks of fixed payments and see where a minus appears.

## More on this topic

- [Cash gap: why a profitable business runs out of money](/en/blog/cash-gap/)
- [Cash flow statement: why profit is not money in the bank](/en/blog/cash-flow-statement/)
- [How Much Cash Reserve a Small Business Needs](/en/blog/how-much-cash-reserve-a-small-business-needs/)
