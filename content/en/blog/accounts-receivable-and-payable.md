---
title: Accounts receivable and payable: table and templates
description: Accounts receivable and payable in plain words: an ageing table, the turnover formula, rules for selling on credit in Uzbekistan and ready reminder messages.
date: 2026-12-06
slug: accounts-receivable-and-payable
type: article
tags: accounts receivable, accounts payable, selling on credit, finance
key: debitor-va-kreditor-qarz
rubric: biznes
---

Accounts receivable is money owed to you: a customer has taken the goods but has not paid yet. Accounts payable is money you owe: a supplier has delivered and you have not settled the bill. You wait for the first and prepare for the second, so track both separately and by due date.

## Receivable vs payable: the difference

| Question | Receivable | Payable |
|---|---|---|
| Who owes? | The customer owes you | You owe the supplier |
| Example | Goods sold on credit, an advance paid to a supplier | Unpaid goods, a customer's prepayment, wages, taxes |
| On the balance sheet | Asset | Liability |
| If it grows | Your money is with others, the till empties | The money is with you for now, but the date is coming |
| Risk | It is never repaid | Penalties, deliveries stop |
| What to do | Remind and limit | Pay by the calendar |

One person can be on both lists: a shop owes you 10 million soums and you took 3 million worth of packaging from it. Offset that with a document, not in your head.

## Debit and credit in simple words

Debit and credit are the left and right columns of an account. Every event is written twice, as a debit in one account and a credit in another, for the same amount. In asset accounts (cash, goods, customer debts) a debit is an increase and a credit is a decrease.

You gave a shop goods worth 10 million soums on credit:

| Event | Debit | Credit | Amount |
|---|---|---|---|
| Goods sold | Customer debts (up) | Sales revenue | 10 million |
| The shop paid | Money in the bank (up) | Customer debts (down) | 10 million |

Debtor and creditor come from the same pair: the debtor owes and the creditor is owed. In Uzbekistan the accountant takes account numbers from the [NAS No. 21 chart of accounts](https://lex.uz/docs/7282759); the owner only needs the balance and the due date.

## An accounts receivable ageing table

The total debt tells you nothing. The problem shows when you split it by age. **Illustrative example:** a wholesaler in Tashkent, 6 December, million soums.

| Customer | Total | Not due yet | 1–30 days | 31–60 | 61–90 | 90+ |
|---|---|---|---|---|---|---|
| Shop A | 18 | 18 | | | | |
| Market B | 25 | 10 | 15 | | | |
| Café C | 12 | | 4 | 8 | | |
| Shop D | 9 | | | | 9 | |
| Contractor E | 6 | | | | | 6 |
| **Total** | **70** | **28** | **19** | **8** | **9** | **6** |

The notebook says 70 million, but 42 million of it, or 60%, is overdue. Give each column a probability of loss (illustrative: 1%, 5%, 20%, 40%, 80%): 0.28 + 0.95 + 1.6 + 3.6 + 4.8 = 11.23 million. So the honest figure for your plan is about 58.8 million soums, not 70.

A Google Sheets template: A is the customer, B the amount, C the due date. In cell D2:

`=IF(TODAY()<=C2,"Not due yet",IF(TODAY()-C2<=30,"1–30",IF(TODAY()-C2<=60,"31–60",IF(TODAY()-C2<=90,"61–90","90+"))))`

The column total: `=SUMIF(D:D,"31–60",B:B)`. If your sheet rejects commas, use semicolons.

## The receivables turnover formula

The formula shows how many days customers take to pay on average:

> Collection period, days = average receivables ÷ credit sales × days in the period

Illustrative example, one quarter: credit sales 240 million, receivables 50 at the start and 70 at the end, 60 million on average. 60 ÷ 240 × 90 = **22.5 days**. If the contract says 14 days, customers take 8.5 days of free credit from you.

Payables work the same way: purchases 180 million, average debt 30 million, 30 ÷ 180 × 90 = **15 days**. If goods stay in stock for 25 days, the cash cycle is 25 + 22.5 − 15 = **32.5 days**. That is how long you feed the business with your own money.

Why it matters: credit sales per day are 240 ÷ 90 = 2.67 million. Shorten the collection period by 5 days and 13.3 million soums return to the till. This is how you close a [cash gap](/en/blog/cash-gap/) without a loan.

## Rules for selling on credit (nasiya)

First, know what credit costs. Your margin is 20% and goods worth 5 million soums were never paid for; they cost you 4 million. To recover that you need 4 ÷ 0.2 = **20 million soums** of new sales. One bad debt eats the profit of four good orders.

1. **First two purchases for cash.** Credit comes after a track record. For ready phrases see [taking prepayment](/en/blog/taking-prepayment/).
2. **A limit formula.** Average monthly purchases ÷ 30 × payment days. For a customer buying 12 million a month on 14 days: 12 ÷ 30 × 14 = 5.6 million. Half of that, 2.8 million, for a new one.
3. **Overdue debt means no new shipment.** Only the head of the business makes exceptions, not the salesperson.
4. **Documents.** A contract, an invoice and the recipient's signature. A line in a notebook is weak evidence in court.
5. **Bonuses on money received.** Pay the salesperson's percentage on payments, not shipments. That one change makes reminders their own business; see [what is a KPI](/en/blog/what-is-kpi/) for how to write it down.
6. **A reconciliation statement every quarter.** Both sides sign the amount owed.
7. **Different terms.** Do not give everyone the same limit: new and regular buyers are different [types of customers](/en/blog/types-of-customers/).

### What the law in Uzbekistan says

As of December 2026, for contracts between businesses:

- A buyer who pays late owes a penalty of **0.4%** of the overdue sum per day, up to 50% ([Law No. 670-I](https://lex.uz/en/docs/10872), Article 32). Example: 20 million soums, 25 days: 20 × 0.4% × 25 = 2 million soums. A court may reduce the penalty.
- The general limitation period is **three years** ([Civil Code](https://lex.uz/ru/docs/111181), Article 150). If the debtor does something that acknowledges the debt, the period starts again (Article 157). That is what the signed reconciliation statement is for.

This is general information; ask a lawyer about your own case.

## How to remind about a debt: ready messages

A reminder is a schedule, not a reproach. Agree on it before any debt appears and always write on the same days.

**3 days before:**

> Hello, Jasur! Payment for invoice No. 47, 5,600,000 soums, is due on 9 December. Our bank details are attached. If you have any question about the documents, I will sort it out today.

**On the due date:**

> Hello! Today is the payment date for invoice No. 47: 5,600,000 soums. If you have already paid, please send the receipt and I will mark it.

**3 days late:**

> Jasur, the 5,600,000 soums for invoice No. 47 have not arrived yet. Which day will you transfer it? Give me a date and we will prepare your next order around it.

**10 days late:**

> Jasur, the payment is now 10 days late. As agreed, the next shipment is on hold. There are two options: pay in full today, or split it, half today and half by 25 December. Which suits you better?

**After 30 days:** a written claim with the contract number, the sum, the penalty calculation and a deadline for reply. Do not remind people in a group chat or in front of acquaintances: you lose both the relationship and the evidence.

## How to manage accounts payable

Payables are not bad: the supplier is giving you interest-free credit. Forgetting them is bad. Three rules are enough:

- Keep all payments in one calendar: date, to whom, how much.
- Set the order: taxes and wages, then the supplier you cannot replace, then the rest.
- If you will be late, say so early. Three days before the date it is a negotiation; three days after, it is a loss of trust.

## Questions and answers

### Is accounts receivable an asset or a liability?

An asset: it is your money, only still in someone else's hands. But it is one of the softest assets: no bank or investor will value a debt older than 90 days at the full amount.

### What is a bad debt?

A debt that can no longer be recovered. Article 313 of the [Tax Code](https://lex.uz/docs/4674893) lists debts ended by a court decision, debts of a bankrupt, liquidated or deceased debtor, and debts past the limitation period. Check with your accountant when they can be deducted for profit tax.

### How do I refuse credit to someone I know?

Tie the rule to the system, not the person: "The software will not issue a new invoice while there is an overdue one, and it does not ask me either." Then offer a choice: a small discount for paying now, or half in advance.

### How often should I check debts?

Review the ageing table once a week, 15 minutes on Monday morning. Everyone who has moved into the "31–60" column gets a call the same day.

## Conclusion

Receivables are your money with others, and payables are others' money with you. Spread your debts over the five columns today and set limits and reminder days. If you want new customers who pay up front, Level Marketing's free audit will show you what kind of customers your advertising brings.

## More on this topic

- [Cash gap: why a profitable business runs out of money](/en/blog/cash-gap/)
- [Cash flow statement: why profit is not money in the bank](/en/blog/cash-flow-statement/)
- [Taking prepayment: when to ask and how to phrase it](/en/blog/taking-prepayment/)
