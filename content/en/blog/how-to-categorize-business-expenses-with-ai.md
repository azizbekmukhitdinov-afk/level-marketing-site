---
title: How to categorize business expenses with AI: method
description: How to categorize business expenses with AI: clean the bank statement, fix a category list, use a ready prompt, total in Excel and check the result.
date: 2026-12-27
slug: how-to-categorize-business-expenses-with-ai
type: article
tags: expenses, bank statement, Excel, artificial intelligence
key: bank-kochirmasidagi-xarajatlarni-ai-bilan-turkumlash
rubric: biznes
cohort: biz3
---

To categorize business expenses with AI, download the bank statement as Excel, remove account numbers and names, give the model your own category list and ask for a category and confidence level for every payment. Check the doubtful rows by hand before you total anything.

## You need a category list first

If AI invents categories, new names appear every month and months cannot be compared. Keep a fixed list of 8 to 12 categories. Cost types are explained in [types of costs](/en/blog/types-of-costs/).

| Category | What goes in | Type |
|---|---|---|
| Stock purchases | Payments to suppliers | Variable |
| Rent | Shop, office, warehouse | Fixed |
| Payroll and taxes | Staff, budget payments | Mostly fixed |
| Advertising | Targeted ads, bloggers, print | Controllable |
| Logistics | Delivery, fuel | Variable |
| Communications and software | Internet, subscriptions | Fixed |
| Bank services | Fees, card acquiring | Variable |
| Not an expense | Transfers between own accounts, loan principal | Separate |

The last row matters: counting a transfer to your own card or loan principal as an expense distorts profit.

## Preparing the statement

- Download it from internet banking or the app, as Excel or CSV if possible.
- Delete account and card numbers, tax IDs and individuals' names, or use codes such as "Supplier 1".
- Keep date, amount, payment purpose and a row ID.
- Put incoming and outgoing money in separate columns.

See [AI data privacy](/en/blog/ai-data-privacy/) for what should never be uploaded.

## A ready prompt

`Payments follow with ID, purpose and amount. Give each one category from this list only: Stock purchases, Rent, Payroll and taxes, Advertising, Logistics, Communications and software, Bank services, Not an expense. Confidence: high, medium or low. If unclear write Ask, do not guess. Format: ID | category | confidence | reason.`

Then: `List the low-confidence and Ask rows separately and write one question to me for each.`

Add company rules to the prompt, for example: "a lease agreement number in the purpose means Rent".

## Example: a monthly summary (illustrative example)

| Category | Amount, soum | Share |
|---|---|---|
| Stock purchases | 62,000,000 | 62% |
| Rent | 12,000,000 | 12% |
| Payroll and taxes | 16,000,000 | 16% |
| Advertising | 6,000,000 | 6% |
| Logistics | 2,500,000 | 2.5% |
| Communications, software, bank | 1,500,000 | 1.5% |
| Total | 100,000,000 | 100% |

Take totals from Excel, not from the model: use `=SUMIF(C:C,"Advertising",D:D)` or a pivot table, which avoids arithmetic slips. Expenses plus "Not an expense" must equal the outgoing amount on the statement.

## From Level Marketing's experience: keep advertising as its own line

Level Marketing is a three-year-old marketing agency in Tashkent with more than 25 specialists and over $700,000 of ad budgets managed in Meta accounts. Ad spend should not get lost among other payments: the date in the ad account and the date of the bank charge can differ, so keep a campaign or channel column for reconciliation.

Across our ad accounts average lead cost depends strongly on niche: $0.49 in clinics and medicine and $1.89 in B2B and production. You can only calculate your own once advertising is separated, by dividing spend by the number of enquiries. To go through your figures together, [request a free audit](/en/request/). A practical tip: where possible pay for advertising from one card or account, so those charges stand out in the statement and do not mix with personal purchases.

## Checking the result

1. Reconcile total expenses with outgoing amounts on the statement.
2. Review the 10 largest payments, where mistakes cost most.
3. Compare low-confidence rows with documents.
4. Filter to see that one supplier falls into the same category each month.
5. Add solved cases to a dictionary of "word in purpose, category".

As the dictionary grows, formulas handle more payments and AI has less to do. For tax accounting your accountant's classification is the reference; this table serves management reporting.

## A keyword dictionary: gradually replace AI with formulas

In the first month, write the decisions that the model proposed and you confirmed on a separate sheet. In later months the dictionary classifies most rows by itself.

| Word in purpose | Category | Note |
|---|---|---|
| lease, rent | Rent | If it is housing, check the business link |
| advertising | Advertising | For foreign-currency charges use the soum amount |
| fee, commission | Bank services | Review monthly |
| loan | Ask | Separate interest from principal |

In Excel test for a word with `=ISNUMBER(SEARCH("rent",B2))` inside an `IFS` function. Only unmatched rows go to the model, so less data leaves your computer and there is less to verify.

## Reading the summary

Compare with last month and answer four questions: which category grew faster than revenue, which regular charge pays for something no longer used, how much fixed cost you pay even in a month without sales, and whether unclear rows are falling. Cash spending does not appear on a statement, so add it from a cash book, or the profit will look higher than it is.

## Common mistakes

Three slips damage a summary most: a supplier refund booked as revenue instead of reducing purchases, a large advance for several months of rent falling into one month, and the same payment counted twice from the statement and the cash book. Filter identical amounts on the same date and look at them before totalling.

## Questions and answers

### Can I upload the whole statement to ChatGPT?

Only without confidential columns and with company permission. Bank data needs care.

### How accurate is the categorisation?

Good when the payment purpose is clear, weaker when it is short or generic. That is why you ask for confidence.

### Should I categorise incoming money too?

Yes. Separating sales, loans and your own money makes cash flow clearer.

### How often should I do it?

Weekly with many transactions; monthly is enough for a small business.

## Summary

A fixed category list, a cleaned statement and totals from formulas give dependable management figures. A ready layout is in the [expense sheet template](/en/blog/expense-sheet-template/).

## More on this topic

- [Types of costs: fixed, variable and more](/en/blog/types-of-costs/)
- [Expense sheet template: columns and formulas](/en/blog/expense-sheet-template/)
- [AI and data privacy: what never to paste and which plan to use](/en/blog/ai-data-privacy/)
