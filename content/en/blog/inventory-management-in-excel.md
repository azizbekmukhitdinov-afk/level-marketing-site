---
title: Inventory management in Excel: setup, formulas, example
description: Inventory management in Excel step by step: a three-sheet structure, SUMIFS formulas for stock balance, a worked example, common errors and stock counts.
date: 2026-12-27
slug: inventory-management-in-excel
type: article
tags: inventory, excel, stock balance, retail
key: excel-da-ombor-hisobini-yuritish
rubric: biznes
cohort: biz3
---

Inventory management in Excel needs three sheets: a product list, a movement log and a stock balance report. Each receipt or issue is entered in the log as a separate row, and the balance is calculated with SUMIFS. The key rule is never to overwrite a balance by hand, because you will not be able to trace the error later.

## Workbook structure: three sheets

Every fact is stored once, and everything else is pulled in by formulas.

| Sheet | Columns | When it is filled in |
|---|---|---|
| Products | SKU, name, unit, purchase price, minimum stock | once, when a product is added |
| Movements | date, SKU, type (In/Out), quantity, document number, person responsible | at every operation |
| Stock | SKU, opening balance, in, out, balance, status | by formula |

The SKU is the single key for a product. If you write "Cement M400" once and "cement m-400" next time, the workbook treats them as two items. Choose the SKU in the log from a drop-down list: Data, then Data Validation, then List.

## Formulas for the stock balance

Balance equals opening stock plus receipts minus issues. Suppose the Movements sheet holds the SKU in column B, the type in C and quantity in D, and the Stock sheet has the SKU in A2:

- In: `=SUMIFS(Movements!D:D,Movements!B:B,A2,Movements!C:C,"In")`
- Out: `=SUMIFS(Movements!D:D,Movements!B:B,A2,Movements!C:C,"Out")`
- Balance: `=B2+C2-D2`
- Status: `=IF(E2<=VLOOKUP(A2,Products!A:E,5,FALSE),"Reorder","OK")`

Depending on your regional settings you may need semicolons instead of commas.

## A worked example

Illustrative example for a building materials shop with 120 bags of cement at the start of the month.

| Date | Type | Quantity | Balance |
|---|---|---|---|
| 1 Dec | opening | — | 120 |
| 4 Dec | Out | 45 | 75 |
| 9 Dec | In | 200 | 275 |
| 15 Dec | Out | 160 | 115 |

At an assumed purchase price of 55,000 soums a bag, the stock value mid-month is 115 × 55,000 = 6,325,000 soums. If the price changes between batches, choose average cost or FIFO and record the choice. Agree the accounting method with your accountant.

## From Level Marketing's experience: plan ads from the stock sheet

Level Marketing is a 3-year-old agency in Tashkent with more than 25 specialists, over 200 projects and more than $700,000 of ad budgets managed. We advise shop owners to open the stock sheet before switching ads on. Advertising an item that has run out means paying for a lead and then telling the customer it is unavailable.

Averages from our ad accounts help you anticipate demand: a lead-form lead costs $0.39 for electronics and tool stores and $4.39 in furniture and home goods. Cheap leads arrive fast, so stock drains quickly; in furniture, where leads are dearer, production lead time is the thing to check. These are advertising figures, not sales volumes.

For a wholesale tools example, see the [TEH case](/en/blog/case-teh-power-tools/), or [request a free audit](/en/request/) for your shop.

## Common mistakes

- Typing a number straight into the balance cell.
- Not recording returns: enter them as "In" with a note.
- Counting one item in different units, pieces and boxes.
- Several people keeping their own copies of the file.

Keep one version in the cloud and protect the formula columns.

## How to run a stock count

A stock count compares what is physically on the shelf with the balance in the sheet. Stop movements while counting, record any difference as a separate "Adjustment" operation and state the reason. It makes sense to count expensive and fast-selling items often, say weekly, and the rest monthly or quarterly.

## When Excel is no longer enough

Several outlets, a barcode scanner, a link to the till or hundreds of operations a day signal that you need dedicated software. Until then Excel is cheap and clear, and when you move you already have a product list and opening balances.

## Turning the sheet into decisions

Knowing the balance is half the job; the value lies in deciding what to order, when and how much. Add two columns to the Stock sheet: issues over the last 30 days and days of cover, which is the balance divided by average daily issues.

| Item (illustrative) | Balance | 30-day issues | Days of cover | Decision |
|---|---|---|---|---|
| Cement M400 | 115 bags | 240 | 14 | order with delivery time in mind |
| Gypsum | 300 bags | 60 | 150 | stop buying, run a promotion |
| Tile adhesive | 12 bags | 90 | 4 | order urgently |

Daily issues equal 30-day issues divided by 30. Slow stock freezes money and fast stock loses sales, so sort the table once a week and review the top and bottom three rows. For seasonal goods, compare with the same period last year as well. Reorder points and safety stock are covered in our guide to [inventory planning](/en/blog/inventory-planning/).

Before you start using the file, count all opening balances in a single day. Records that begin with estimates will disagree at the first stock count and the team will stop trusting them. Name one person responsible for entries and a stand-in for their days off.

## Questions and answers

### Can I use Google Sheets instead?

Yes, SUMIFS and VLOOKUP work there too. It is handier when several employees enter data from phones at once.

### How do I set the minimum stock level?

Multiply average daily sales by the delivery time in days and add safety stock. For example, at 8 bags a day and a 5-day delivery the threshold is at least 40 bags.

### Do I need macros?

No. Formulas and drop-down lists are enough for a small shop, and macros make errors harder to find.

## Conclusion

A good stock workbook is simple: products, movements, balances. Record every operation, let formulas calculate the balance and use counts to catch differences. Start with your 20 best sellers and expand from there.

## More on this topic

- [What is inventory accounting? Methods, formula, template](/en/blog/what-is-inventory-accounting/)
- [Stock table template: receipts, issues and balance](/en/blog/stock-table-template/)
- [Inventory planning: reorder point, safety stock and lead time](/en/blog/inventory-planning/)
