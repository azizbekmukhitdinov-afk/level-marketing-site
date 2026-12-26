---
title: XLOOKUP vs VLOOKUP: which one to use and when
description: XLOOKUP vs VLOOKUP compared: syntax, a table of differences, a branch lookup example, last-order search and which Excel versions support it.
date: 2026-12-27
slug: xlookup-vs-vlookup-which-to-use
type: article
tags: excel, xlookup, vlookup, formulas
key: excel-xlookup-funksiyasi-vlookup-dan-farqi
rubric: biznes
cohort: biz3
---

Use XLOOKUP if everyone opening the file has a recent Excel or Google Sheets; use VLOOKUP for older versions. XLOOKUP searches one column and returns from any other, looks left as well as right, needs no column number, matches exactly by default and shows your own text when nothing is found. Excel 2016 and 2019 do not have it.

## XLOOKUP syntax

Only three arguments are required: what to search for, where to search and what to return.

`=XLOOKUP(lookup_value, lookup_array, return_array, [if_not_found], [match_mode], [search_mode])`

The fourth argument is the text shown when there is no match. Match mode 0 is exact (the default), -1 is exact or next smaller, 1 is exact or next larger and 2 allows `*` and `?` wildcards. Search mode -1 starts from the last row. See the [Microsoft support page](https://support.microsoft.com/en-us/excel/functions/xlookup-function).

## XLOOKUP vs VLOOKUP: the differences

The core difference is that XLOOKUP takes two separate ranges, while VLOOKUP takes one block plus a column number.

| Feature | VLOOKUP | XLOOKUP |
|---|---|---|
| Direction | right only | left and right |
| Default match | approximate | exact |
| Nothing found | #N/A | your own text |
| Inserted column | number can break | ranges move with it |
| Last record | no | search mode -1 |
| Older Excel | works | missing in 2016 and 2019 |

## Example: return a code that sits to the left

An illustrative table is in A1:C4 and you need the branch code by manager name.

| Code (A) | Branch (B) | Manager (C) |
|---|---|---|
| T-01 | Chilanzar | Dilnoza |
| T-02 | Yunusabad | Sardor |
| S-01 | Samarkand | Madina |

Type “Sardor” in E2. The code is left of the names, so VLOOKUP cannot do this:

`=XLOOKUP(E2,C2:C4,A2:A4,"Manager not found")`

The answer is T-02. You can also return two columns at once: `=XLOOKUP(E2,C2:C4,A2:B4)` fills both code and branch. Computers with a Russian locale, common in Uzbekistan, use `;` instead of the comma.

## How to find a customer's latest order

When orders are entered in date order, search mode -1 returns the newest one. With the phone number in column A and the amount in B:

`=XLOOKUP(E2,A2:A500,B2:B500,"No orders",0,-1)`

VLOOKUP would return the first, oldest order here. For repeat sales that matters: the manager should talk about the last purchase, not one from last year.

## From Level Marketing's experience: the latest status and a fast reply

We are a marketing agency in Tashkent, and we work to a rule of replying to a lead within 30 minutes. That needs the latest status of a contact at a glance: last call, last offer, last payment.

In a spreadsheet the reverse search above does it. Once enquiries pile up, a sheet is no longer enough: in our own CRM an AI assistant checks the quality of sales calls and reminds the team about leads that have not been called. Our advice is to agree on status names in one column before writing any formula. If “call back”, “called back” and “callback” are typed at random, no function will give you a clean picture.

To check your own path from enquiry to sale, [request a free audit](/en/request/).

One more practical tip: give managers a separate lookup panel. They type a phone number into one cell, formulas beside it show the latest status, date and owner, and nobody touches the main table.

A simple test: ask a manager how many seconds it takes to find a customer's latest status.

## Which one should you choose

Choose XLOOKUP for files that live in current Excel or Google Sheets. If the workbook travels to old computers, keep VLOOKUP or use [INDEX with MATCH](/en/blog/index-match-formula-in-excel-with-example/). Google Sheets supports XLOOKUP too; the order of arguments is similar although the labels in the tooltip differ.

There is no need to rewrite every working formula. Start with sheets where people often insert columns and several colleagues edit. The older method is covered in the [VLOOKUP guide](/en/blog/how-to-use-vlookup-in-excel/).

## Common mistakes

The lookup and return ranges must be the same height: pairing `C2:C4` with `A2:A10` gives #VALUE!. Lock them as `$C$2:$C$4` before copying the formula down. If codes are numbers in one place and text in another, XLOOKUP will not find them either, so bring the column to one format.

## Approximate match for discount and bonus scales

Match mode -1 suits threshold tables. With limits of 0, 1,000,000 and 3,000,000 in column H and rates in column I:

`=XLOOKUP(F2,H2:H4,I2:I4,0,-1)`

For 2,400,000 there is no exact value, so the function takes the next smaller limit, the million row. Unlike VLOOKUP it does not strictly require a sorted scale, although an ordered table is still easier to read.

## Searching by part of a name

If you only remember part of a customer's name, use mode 2 with asterisks:

`=XLOOKUP("*"&E2&"*",B2:B500,A2:A500,"Not found",2)`

Typing “Yunus” in E2 returns the first entry containing that fragment. There may be several, so check the result by eye.

## Converting an old formula

`=VLOOKUP(E2,A2:C100,3,FALSE)` becomes `=XLOOKUP(E2,A2:A100,C2:C100,"None")`. The block turns into two columns, the column number disappears and FALSE is no longer needed. Compare old and new results on ten random rows; differences usually point to duplicate codes or stray spaces.

## Opening the file in an older Excel

If a partner or branch has Excel 2016 or 2019, XLOOKUP will not recalculate there. Before sending a file, ask which version the recipient has, whether they will only read or also edit and whether plain values are enough. For reading only, send a copy with values pasted over the formulas. For editing, build the template on INDEX with MATCH.

## Questions and answers

### Does XLOOKUP work in Excel 2019?

No. Microsoft states it is not available in Excel 2016 and 2019. It works in Microsoft 365, Excel 2021, 2024 and the web version.

### Can it search by two conditions?

Yes, by multiplying the tests: `=XLOOKUP(1,(A2:A9=E2)*(B2:B9=F2),C2:C9)`.

### How do I show an empty cell instead of an error?

Put `""` in the fourth argument. While testing, a visible message is safer.

### Does it replace HLOOKUP?

Yes, if you pass rows rather than columns as the ranges.

## Summary

XLOOKUP is shorter and safer, but every program opening the file has to understand it. If your enquiry and sales records need order, start with a [free audit](/en/request/).

## More on this topic

- [How to use VLOOKUP in Excel: syntax and example](/en/blog/how-to-use-vlookup-in-excel/)
- [INDEX MATCH formula in Excel with an example](/en/blog/index-match-formula-in-excel-with-example/)
- [Customer database sheet template: columns and status](/en/blog/customer-database-sheet-template/)
