---
title: Stock table template: receipts, issues and balance
description: Stock table template for a small warehouse: item list, movement log, balance formula, minimum stock alert and a stock count routine.
date: 2026-12-25
slug: stock-table-template
type: article
tags: stock table, template, inventory, Excel, warehouse
key: ombor-hisobi-jadvali-namuna
rubric: biznes
cohort: biz
---

A stock table shows how much of each item came in, how much went out and how much is left. The simplest structure has three sheets: an item list, a movement log and balances. The balance formula is opening stock + receipts − issues. Below are the columns, an example, the formulas and a counting routine.

## Stock table template

**Sheet 1: item list**

| Code | Item | Unit | Purchase price, UZS | Minimum stock |
|---|---|---|---|---|
| A-01 | White curtain fabric | metre | 45,000 | 50 |
| A-02 | Brown curtain fabric | metre | 48,000 | 40 |
| F-10 | Hardware set | piece | 12,000 | 100 |

**Sheet 2: movement log**

| Date | Code | Type | Quantity | Document | Who |
|---|---|---|---|---|---|
| 01.12 | A-01 | Receipt | 200 | delivery note | storekeeper |
| 03.12 | A-01 | Issue | 65 | order 14 | storekeeper |
| 05.12 | A-01 | Issue | 90 | order 19 | storekeeper |

The figures are illustrative. Each movement is its own row; do not delete a mistake, add a correction row instead.

## How the balance is calculated

Balance = opening + receipts − issues. Here the opening stock is 0: 0 + 200 − 65 − 90 = 45 metres. The minimum is 50, so A-01 needs ordering.

| Code | Opening | Receipts | Issues | Balance | Status |
|---|---|---|---|---|---|
| A-01 | 0 | 200 | 155 | 45 | Order |
| A-02 | 30 | 100 | 60 | 70 | Enough |
| F-10 | 500 | 0 | 420 | 80 | Order |

Quantity received: `=SUMIFS(D:D,B:B,"A-01",C:C,"Receipt")`. Status on the balance sheet (the minimum comes from sheet 1, named Items): `=IF(E2<VLOOKUP(A2,Items!A:E,5,FALSE),"Order","Enough")`. The argument separator depends on your language settings.

## Setting the minimum stock

A simple method is average daily sales × delivery days + buffer. Illustrative example: 4 metres a day, 10 days to deliver, a buffer of 10 metres gives 4 × 10 + 10 = 50 metres. Recalculate for busy seasons. See [inventory planning](/en/blog/inventory-planning/) and [ABC analysis](/en/blog/abc-analysis/).

## From Level Marketing's experience: check stock before advertising

Level Marketing is a three-year-old marketing agency in Tashkent with 25+ specialists. Our portfolio includes 20+ furniture and interior projects and 5+ electronics and tool shops. Before planning ads we advise looking at stock first: promote an item that is running out and the enquiries arrive while the salesperson has to say it is unavailable. Across our ad accounts the average cost of a lead is about 0.39 dollars for electronics and tool shops and 4.39 for furniture and interior. Those are advertising figures, not sales. An expensive lead meeting an empty shelf wastes the budget. We can review ads and stock together in a [free audit](/en/request/).

Before a promotion, compare the expected number of orders with stock: lots of enquiries and too little product leaves a bad impression.



## A stock count routine

You can trust the table only if the shelves are counted regularly.

1. Once a month, and weekly for key items.
2. Pause movements during the count or mark them separately.
3. Compare the table with the actual count.
4. Record the cause of any gap: unrecorded sale, damage, error.
5. Enter the correction as a separate row.

## Common mistakes

- one item recorded under different names;
- issues entered late;
- no minimum stock set;
- several people filling the sheet in different ways.

As volume grows, inventory software becomes easier, but software will not fix a messy process.

## Surplus and slow-moving items

A warehouse holds not only shortages but frozen cash. Add a “last sale date” column and look separately at items with no movement for more than 60 days (an illustrative threshold).

| Code | Balance | Last sale | Action |
|---|---|---|---|
| B-07 | 120 | 75 days ago | add to a bundle |
| C-03 | 40 | 10 days ago | normal plan |
| D-11 | 200 | 130 days ago | discount or return |

Check cost price before discounting, so you know whether you are selling at a loss. A slow item can also be offered through a separate ad promotion.

## The storekeeper’s routine

Record receipts on the day goods arrive and issues at dispatch. No delivery note should be left unentered at the end of the day. A document number on every row makes gaps easy to trace. Only the person responsible edits; others view. Mark returns and damaged goods as separate types, or they blend into sales.

## A weekly stock review

Each Monday check three things: items below minimum, late deliveries and large orders about to arrive. Then send purchase orders and adjust the promotion plan.

| Check | Who | Result |
|---|---|---|
| Minimum balance | storekeeper | purchase list |
| Goods on the way | supplier contact | arrival date |
| Large order | head of sales | reserved stock |

Show goods ordered but not yet received in a separate “in transit” column, or the same purchase may be placed twice.

## Questions and answers

### How many sheets do I need?

Three: items, movements and balances.

### What if prices change?

Record the price of each batch in the receipts log and calculate cost in the way your accountant approves.

### Do I need barcodes?

Useful with a large range; in a small store a code column is enough.

### Can staff enter data from a phone?

Yes, a Google Form is handy and sends entries straight into the sheet.

## Conclusion

Item codes, a movement log, the balance formula and a minimum alert form the basis of stock control. Make a monthly count a habit.

## More on this topic

- [Inventory planning: reorder point, safety stock and lead time](/en/blog/inventory-planning/)
- [Expense sheet template: columns and formulas](/en/blog/expense-sheet-template/)
- [Customer database sheet template: columns and status](/en/blog/customer-database-sheet-template/)
