---
title: How to use VLOOKUP in Excel: syntax and example
description: How VLOOKUP works: its four arguments, a price-by-code example, why #N/A appears, how it behaves in Google Sheets and what to use instead.
date: 2026-12-27
slug: how-to-use-vlookup-in-excel
type: article
tags: excel, vlookup, formulas, google sheets
key: excel-vlookup-funksiyasi-qanday-ishlatiladi
rubric: biznes
cohort: biz3
---

VLOOKUP finds a value in the first column of a table and returns data from another column in the same row. The formula is `=VLOOKUP(what, where, column_number, FALSE)`. You type a product code and Excel fills in the price. Always put FALSE or 0 as the last argument when you need an exact match.

## VLOOKUP syntax: the four arguments

VLOOKUP needs to know what to search for, which range to search, which column holds the answer and how exact the match must be.

| Argument | Meaning | Example |
|---|---|---|
| lookup_value | the value you search for | `E2` |
| table_array | the range, with the key in its first column | `$A$2:$C$5` |
| col_index_num | column number counted inside the range | `3` |
| range_lookup | FALSE for exact, TRUE for approximate | `FALSE` |

If you leave the last argument out, Excel treats it as TRUE. That is the classic mistake: on an unsorted price list you can get another product's price. The official description is on the [Microsoft support page](https://support.microsoft.com/en-us/excel/functions/vlookup-function).

## VLOOKUP example: price by product code

This illustrative price list sits in cells A1:C5 of a shop's sheet.

| Code (A) | Product (B) | Price, so‘m (C) |
|---|---|---|
| K-101 | Office chair | 450,000 |
| K-102 | Desk | 1,200,000 |
| K-103 | Cabinet | 890,000 |
| K-104 | Lamp | 160,000 |

Type the order code in E2, for instance K-103, and enter this in F2:

`=VLOOKUP(E2,$A$2:$C$5,3,FALSE)`

The result is 890,000. Change the column number to 2 to return the product name. With the quantity in G2, the line total is `=F2*G2`. The dollar signs lock the range, so the price list does not shift when you copy the formula down. Pressing F4 while editing a reference adds them.

## Comma or semicolon

The separator between arguments follows your computer's regional settings. English settings normally use a comma, while many computers in Uzbekistan run a Russian locale that expects `;`. If Excel rejects a formula you copied, check this first: the same example then reads `=VLOOKUP(E2;$A$2:$C$5;3;FALSE)`. A Russian interface also translates the function name.

## From Level Marketing's experience: why we join ad data by a key

We are a marketing agency in Tashkent with more than 25 specialists and over $600,000 of ad budgets managed in Meta accounts. Advertising reports need the same kind of lookup: spend by campaign name attached to the enquiry list, margin by product code attached to sales.

Without it an average misleads. Across our ad accounts a lead-form lead costs about $0.39 for electronics and tool stores and $4.39 for furniture and interiors. A single blended figure hides that gap. Our advice is to keep a niche or product code on every row and pull price and margin with a lookup instead of retyping them, because a typed number goes stale the first time the price list changes.

For a related example see the [iComfort electronics case](/en/blog/case-icomfort/). To go through your own spend and sales sheets, [ask for a free audit](/en/request/).

One more practical rule: keep the price list on its own sheet and let one person edit it. When the order sheet only reads prices by formula, two managers will not quote a customer two different amounts.

## Why VLOOKUP returns #N/A

#N/A means the value was not found. Four causes are common:

1. The code really is missing from the list.
2. There are stray spaces: `=VLOOKUP(TRIM(E2),$A$2:$C$5,3,FALSE)` helps.
3. One side holds a number and the other a number stored as text.
4. The key is not in the first column of the range.

To show a readable message instead, use `=IFNA(VLOOKUP(E2,$A$2:$C$5,3,FALSE),"Code not found")`. A column number larger than the range width gives #REF!. More fixes are in [how to fix #N/A and #REF! errors](/en/blog/how-to-fix-n-a-and-ref-errors-in-excel/).

## Limits of VLOOKUP and the alternatives

VLOOKUP only looks to the right, so it cannot return a column that sits left of the key. Insert a column inside the price list and the column number is suddenly wrong, with no warning.

| Situation | What to choose |
|---|---|
| Older Excel, simple price list | VLOOKUP |
| Answer is left of the key | INDEX with MATCH |
| Recent Excel or Google Sheets | XLOOKUP |

See [INDEX MATCH with an example](/en/blog/index-match-formula-in-excel-with-example/) for the second option and [XLOOKUP vs VLOOKUP](/en/blog/xlookup-vs-vlookup-which-to-use/) for the third.

Google Sheets uses the same argument order. To read a list on another tab, put the tab name before the range: `=VLOOKUP(E2,Prices!$A$2:$C$500,3,FALSE)`.

## How to test the formula

Run three checks before you rely on it: the first code in the list, the last one and a code that does not exist. The first two must return correct prices, the third your warning. Then make sure no code appears twice, because VLOOKUP only takes the first match. [COUNTIF](/en/blog/how-to-use-countif-in-excel/) finds repeats quickly.

## A discount scale with approximate match

Approximate search picks a discount rate from the order value. Put this illustrative scale in H1:I5:

| Order from, so‘m (H) | Discount (I) |
|---|---|
| 0 | 0% |
| 1,000,000 | 3% |
| 3,000,000 | 5% |
| 5,000,000 | 8% |

With the order value in F2 use `=VLOOKUP(F2,$H$2:$I$5,2,TRUE)`. An order of 3,450,000 so‘m gets 5% because the function takes the largest threshold that does not exceed the value. When the scale changes you edit the table and leave the formulas alone. If the first column is not sorted ascending, the result is wrong.

## Old orders after a price change

A lookup always shows the current price, so updating the list also changes the totals of past orders. Once an order is confirmed, copy the price column and paste it as values (Ctrl+Alt+V, then Values), or add a valid-from date to the price list and keep old rows.

## Questions and answers

### Can VLOOKUP search by two conditions?

Not directly. Join the two values in a helper column, for example `=A2&"|"&B2`, and make it the first column of the range.

### Is VLOOKUP case sensitive?

No. It treats “k-103” and “K-103” as the same value.

### Why does the formula break when copied down?

The range is not locked. Write it as `$A$2:$C$5`.

### When is TRUE the right choice?

For threshold scales such as a discount by order value. The first column must be sorted in ascending order.

## Summary

Three rules cover most cases: key in the first column, locked range, FALSE at the end. When the sheets multiply and linking ad spend to sales becomes hard, we can review the setup together in a [free audit](/en/request/).

## More on this topic

- [XLOOKUP vs VLOOKUP: which one to use and when](/en/blog/xlookup-vs-vlookup-which-to-use/)
- [INDEX MATCH formula in Excel with an example](/en/blog/index-match-formula-in-excel-with-example/)
- [CRM template in Google Sheets: columns, formulas, routine](/en/blog/crm-template-in-google-sheets/)
