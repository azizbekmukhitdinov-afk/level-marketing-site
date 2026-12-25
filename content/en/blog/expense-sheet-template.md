---
title: Expense sheet template: columns and formulas
description: Expense sheet template for a small business: columns and categories, Excel and Google Sheets formulas, a filled example and a weekly check.
date: 2026-12-25
slug: expense-sheet-template
type: article
tags: expense sheet, template, Excel, Google Sheets, bookkeeping
key: xarajatlar-jadvali-namuna
rubric: biznes
cohort: biz
---

An expense sheet is a simple table where each payment is recorded with its date, category, amount, payment method and the person responsible. It shows where money goes and where spending could be cut. Below are the columns, categories, a filled example and the Excel formulas.

## Expense sheet template

| Date | Category | Purpose | Amount, UZS | Payment | Who | Document |
|---|---|---|---|---|---|---|
| 01.12 | Rent | Shop, December | 6,000,000 | Transfer | director | invoice |
| 03.12 | Advertising | Instagram | 1,500,000 | Card | SMM | receipt |
| 04.12 | Transport | Delivery | 180,000 | Cash | driver | receipt |
| 05.12 | Materials | Packaging | 420,000 | Cash | seller | receipt |

The figures are illustrative. One row is one payment; do not merge several purchases, or you cannot analyse them later.

## Which categories you need

Eight to ten are enough. Too many confuse people, too few hide differences.

| Category | Includes | Type |
|---|---|---|
| Rent and utilities | rent, power, water, internet | fixed |
| Salaries | pay, bonuses | fixed or mixed |
| Materials and goods | cost of goods | variable |
| Advertising and marketing | paid ads, video, print | controllable |
| Transport | delivery, fuel | variable |
| Taxes and fees | taxes, bank charges | set by rules |
| Equipment and repairs | devices, servicing | one-off |
| Other | the rest | watched |

Keep “Other” small; if it grows, create a new category.

## Excel and Google Sheets formulas

Total by category: `=SUMIF(B:B,"Advertising",D:D)`. For a month: `=SUMIFS(D:D,A:A,">="&DATE(2026,12,1),A:A,"<="&DATE(2026,12,31))`. Depending on language settings the separator may be a semicolon.

Add a drop-down list to the category column so “Advertising” and “advertising ” are not counted separately. If you are new to spreadsheets, start with SUM and SUMIF before adding anything more complex. The totals can then feed your [financial plan](/en/blog/financial-plan-template/).

## From Level Marketing's experience: tie ad spend to results

Level Marketing is a marketing agency in Tashkent with three years of work, 25+ specialists and more than 600,000 US dollars of managed ad budgets. In an expense sheet advertising usually stays a line saying how much was spent. We suggest two extra columns: number of leads and cost per lead. Then you can see where money works. In our accounts, for example, the average cost of a lead is about 0.39 dollars for electronics and tool shops, 0.49 for clinics and 1.59 for courses. These are advertising figures, not sales. We can estimate your niche with you in a [free audit](/en/request/).

In the monthly review, split advertising by channel: Instagram, Telegram, search. A single “advertising” line hides which one works.

Recording ad spend with its channel and result gives next month’s budget a basis.

## A weekly control routine

1. Five minutes a day: enter receipts.
2. Friday: match cash on hand with the sheet.
3. Month end: category totals and the change against last month.
4. Review the three largest categories separately.

Start cutting with spending that brings no result; our guide to [cutting business costs](/en/blog/cutting-business-costs/) gives an order of steps.

## Common mistakes

- mixing personal and business money;
- not recording cash spending;
- losing receipts and documents;
- filling it in from memory at month end;
- no result column next to advertising.

## Month-end summary table

One short table gives the whole picture (illustrative example):

| Category | November | December | Change |
|---|---|---|---|
| Rent | 6,000,000 | 6,000,000 | 0 |
| Salaries | 9,000,000 | 9,500,000 | +500,000 |
| Advertising | 3,000,000 | 4,000,000 | +1,000,000 |
| Transport | 900,000 | 1,100,000 | +200,000 |
| Total | 18,900,000 | 20,600,000 | +1,700,000 |

A rise is not bad in itself: if advertising went up, check whether leads and sales did too. If not, bring the spending back next month.

## Keeping the sheet alive

A sheet abandoned after two weeks is useless. Set a rule: photograph the receipt and send it to the person responsible. Pre-fill frequent payments so a new row takes a minute. Save a monthly copy and protect formula cells from accidental edits. Record business costs paid from a personal card as well, and mark when they are repaid.

## Comparing with the budget

The sheet shows past spending, the budget shows the plan. Set a monthly limit per category and compare:

| Category | Limit | Spent | Left |
|---|---|---|---|
| Advertising | 4,000,000 | 3,200,000 | 800,000 |
| Transport | 1,000,000 | 1,100,000 | -100,000 |
| Equipment | 2,000,000 | 500,000 | 1,500,000 |

The figures are illustrative. Record why a category went negative: an unexpected repair or a badly set limit. Check limits mid-month too, so overspending can be stopped in time, and reset them after three months of data.

## Questions and answers

### Notebook or spreadsheet?

Either is a start, but a spreadsheet totals categories automatically and cuts errors.

### How long should receipts be kept?

It depends on accounting and tax rules; confirm the period with your accountant or an official source.

### Can it be kept on a phone?

Yes, Google Sheets works on phones and a team can write in one file.

### Who fills it in?

Name one person and have others send receipts to them.

## Conclusion

Seven columns, eight categories and a weekly match are a good start. After a month you will see which costs bring no value.

## More on this topic

- [Financial plan template: revenue, costs and profit](/en/blog/financial-plan-template/)
- [Stock table template: receipts, issues and balance](/en/blog/stock-table-template/)
- [Cutting business costs without killing growth](/en/blog/cutting-business-costs/)
