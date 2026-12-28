---
title: Advertising budget spreadsheet template with formulas
description: Advertising budget spreadsheet template: columns to copy, Google Sheets formulas, a filled example in soums and a weekly plan against actual review.
date: 2026-12-26
slug: advertising-budget-spreadsheet-template
type: article
tags: advertising budget, spreadsheet, Google Sheets, reporting
key: reklama-byudjeti-jadvali-namunasi
rubric: target
cohort: biz2
---

An advertising budget spreadsheet is one file that records planned and actual spend, leads and sales for every channel and campaign. Below are columns to copy, the formulas and a filled illustrative example. You can build it in Google Sheets or Excel in about ten minutes and use it every week.

## Which columns you need

One row is one campaign for one week, which makes totals by month or channel easy.

| Column | Header | Filled by |
|---|---|---|
| A | Week start date | Media buyer |
| B | Channel | Media buyer |
| C | Campaign | Media buyer |
| D | Planned spend, soums | Manager |
| E | Actual spend, soums | Media buyer |
| F | Leads | Media buyer |
| G | Qualified leads | Sales manager |
| H | Sales | Sales manager |
| I | Revenue, soums | Accountant or manager |
| J | Comment | Everyone |

If ads are paid in foreign currency, add columns for the amount paid and the exchange rate on the payment date.

## Formulas

Never type calculated columns by hand. For row two:

- K, delivery: `=IFERROR(E2/D2, 0)` formatted as a percentage.
- L, cost per lead: `=IFERROR(E2/F2, "")`
- M, cost per qualified lead: `=IFERROR(E2/G2, "")`
- N, spend per sale: `=IFERROR(E2/H2, "")`
- O, spend share of revenue: `=IFERROR(E2/I2, "")`

To total a channel: `=SUMIF(B:B, "Instagram", E:E)`. The argument separator depends on the file's locale. In the total row, divide total spend by total leads instead of averaging the column.

## Filled example

**Illustrative example**, a furniture shop, one month:

| Channel | Planned | Actual | Leads | Qualified | Sales |
|---|---|---|---|---|---|
| Instagram / Facebook ads | 8,000,000 | 7,600,000 | 190 | 95 | 14 |
| Search ads | 3,000,000 | 3,300,000 | 55 | 40 | 9 |
| Telegram channels | 2,000,000 | 2,000,000 | 25 | 10 | 2 |
| Video production | 3,000,000 | 3,000,000 | — | — | — |
| Total | 16,000,000 | 15,900,000 | 270 | 145 | 25 |

Cost per lead on ad spend is 12,900,000 ÷ 270, about 47,800 soums. Including video, one sale costs 15,900,000 ÷ 25 = 636,000 soums. Record both: the first describes campaign settings, the second the cost to the business.

## From Level Marketing's experience: start from your niche

Level Marketing is a marketing agency in Tashkent with more than 200 projects and over $700,000 of budgets managed in Meta accounts. Average lead-form cost across our ad accounts depends on the niche: about $0.39 in electronics stores, $1.89 in B2B and production and $4.39 in furniture and interiors.

So do not copy one industry's plan to another. Our figures also show that a Tashkent-only audience costs more than a country-wide one in most niches, so we suggest adding a region column. These are advertising numbers, not sales.

One more practical addition is a column for lead response time. Our rule is to reply within 30 minutes, because a late call wastes the money already spent on the ad. That column can reveal that what looks like a budget problem is really a follow-up problem.

To check your spending plan, [request a free audit](/en/request/).

## Plan against actual

Close the sheet weekly on the same day and ask:

1. Did actual spend differ from plan by more than 10%, and why?
2. Which campaign has the cheapest qualified lead?
3. Where are there leads but no sales: is the problem the enquiry or the call?
4. Where does money move next week?

Write the decision in the comment column, because by month end the reason is forgotten. Conditional formatting helps: yellow above 110% delivery, grey below 90%.

## Where the planned figure comes from

Work backwards from the sales goal, as explained in [how to calculate an ad budget](/en/blog/how-to-calculate-an-ad-budget/). Channel shares can be set with the approach in [budget allocation by channel](/en/blog/budget-allocation-by-channel/). Keep a separate row for tests.

Before holidays and promotions, add a separate "season" row so normal weekly averages are not distorted.

## Common mistakes

- Recording spend and leads but no sales.
- Mixing currencies in one column.
- Forgetting video, design and specialist fees.
- Overwriting formula cells; protect those columns.
- Starting a new file every month and losing comparisons.

## Reading the example

In the **illustrative example**, a sale from search costs 3,300,000 ÷ 9 ≈ 367,000 soums, from social ads 7,600,000 ÷ 14 ≈ 543,000 and from Telegram 2,000,000 ÷ 2 = 1,000,000.

Telegram looks like a candidate for switching off, but two sales are too small a sample. Decide on one or two months of accumulated data. Search may also have limited demand, so doubling its budget need not double leads. Move money in steps and check the new cost after each.

## A monthly summary tab

Keep one row per month on a separate tab: plan, actual, leads, qualified leads, sales and revenue. After six months seasonality and channel shifts become visible. Pull values with formulas rather than copying them, and protect closed months from editing.

## Questions and answers

### Is Excel or Google Sheets better?

With several people editing at once, Google Sheets is convenient. For one user Excel is enough, and the formulas are similar.

### Does a small business need all these columns?

Start with date, channel, spend, leads and sales, then add the rest.

### Who should own the file?

One person, while others fill only their columns. The owner makes sure the week is closed.

## Conclusion

A good budget sheet puts spend and sales on the same row. Copy the columns, keep the first month simple and record one decision a week. Working with a lead list is covered in [Google Sheets for marketers](/en/blog/google-sheets-for-marketers/).

## More on this topic

- [How to calculate an ad budget: formula and example](/en/blog/how-to-calculate-an-ad-budget/)
- [How to plan a marketing budget: share of revenue vs goal-based](/en/blog/planning-a-marketing-budget/)
- [Expense sheet template: columns and formulas](/en/blog/expense-sheet-template/)
