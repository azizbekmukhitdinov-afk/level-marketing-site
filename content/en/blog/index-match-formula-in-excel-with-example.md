---
title: INDEX MATCH formula in Excel with an example
description: How INDEX MATCH works: a step-by-step example, looking left, finding a row and column intersection, differences from VLOOKUP and common errors.
date: 2026-12-27
slug: index-match-formula-in-excel-with-example
type: article
tags: excel, index match, formulas, lookup
key: excel-da-index-match-formulasi
rubric: biznes
cohort: biz3
---

INDEX MATCH combines two functions: MATCH finds the position of the value you search for, and INDEX returns the data at that position. The formula is `=INDEX(answer_column, MATCH(value, key_column, 0))`. It looks both left and right and works in older versions of Excel.

## What MATCH and INDEX do on their own

MATCH returns a position, not an address. `=MATCH("Yunusabad",A2:A5,0)` gives 2 if that name is second in the list. The third argument 0 means an exact match; leave it out and the function assumes 1, which requires a sorted list.

INDEX takes the item with a given number from a range: `=INDEX(C2:C5,2)` returns the second cell. Together they form a lookup. MATCH is described on the [Microsoft support page](https://support.microsoft.com/en-us/excel/functions/match-function).

## INDEX MATCH example

In this illustrative table the key (product name) sits in the middle and the code to its left.

| Code (A) | Product (B) | Price, so‘m (C) | Stock (D) |
|---|---|---|---|
| M-01 | Sofa | 4,800,000 | 6 |
| M-02 | Wardrobe | 3,100,000 | 0 |
| M-03 | Bed | 3,900,000 | 4 |
| M-04 | Mattress | 1,700,000 | 15 |

Type “Bed” in F2. This finds the code:

`=INDEX(A2:A5,MATCH(F2,B2:B5,0))`

The answer is M-03. For the price change only the first range: `=INDEX(C2:C5,MATCH(F2,B2:B5,0))` returns 3,900,000. Computers with a Russian locale need `;` instead of commas.

## Two-way lookup by row and column

INDEX can pick a cell from a whole table using a row and a column number. With the product in F2 and the measure name in G2 (“Price” or “Stock”):

`=INDEX(A2:D5,MATCH(F2,B2:B5,0),MATCH(G2,A1:D1,0))`

This assumes the headers hold the short words “Price” and “Stock”. One formula can then fetch any figure for the report.

## INDEX MATCH versus VLOOKUP

| Feature | VLOOKUP | INDEX MATCH |
|---|---|---|
| Return a column to the left | no | yes |
| Inserting a column | number breaks | formula holds |
| Ease of writing | easier | longer |
| Two-way lookup | awkward | simple |

In newer versions [XLOOKUP](/en/blog/xlookup-vs-vlookup-which-to-use/) does the same in one function, and for a plain case [VLOOKUP](/en/blog/how-to-use-vlookup-in-excel/) is enough.

## From Level Marketing's experience: pulling one figure out of a breakdown

We are a marketing agency in Tashkent with more than 20 furniture and home goods projects in our portfolio. A business like that has dozens of models on its price list, and the ad report needs to look at each separately.

Across our ad accounts a lead-form lead in furniture and interiors averages $4.39, while an enquiry by direct message costs about $1.2. To see which product is cheaper in which format, a table with products in rows and formats in columns plus a two-way INDEX MATCH works well. We advise against retyping figures into the report sheet: let everything arrive by formula from the source sheet.

For a look at your tables and ad report, [request a free audit](/en/request/).

Another tip: in a report sheet take the key from a single cell. Change the product and every figure updates together, so no stale number stays behind.

Think about who will read the sheet and give columns clear headings.

Leave the date of a formula change in a note.

## Common errors

#N/A means MATCH did not find the value: stray spaces, a different spelling or a number versus text mismatch. The INDEX and MATCH ranges must start on the same row: pairing `A2:A5` with `B1:B5` shifts the result by one row, which is easy to miss. Lock ranges with `$` before copying. For a readable message use `=IFERROR(...,"Not found")`, but do not hide errors while testing. See [how to fix formula errors](/en/blog/how-to-fix-n-a-and-ref-errors-in-excel/).

## Find who holds the largest value

INDEX MATCH is not limited to names. To see which product has the most stock:

`=INDEX(B2:B5,MATCH(MAX(D2:D5),D2:D5,0))`

The largest stock is 15, so the answer is “Mattress”. Use MIN to find the sold-out item, here “Wardrobe”. The same pattern finds the top manager or the campaign with the cheapest lead. If the maximum repeats, only the first is shown.

## Build the formula without mistakes

Do not type it all at once. Put `=MATCH(F2,B2:B5,0)` in its own cell and check it returns 3, test `=INDEX(A2:A5,3)` elsewhere, then replace the 3 with the first formula and lock the ranges with F4. If something is off, select the MATCH part in the formula bar and press F9 to see its value, then press Esc.

## Looking up another sheet

Prefix the range with the sheet name: `=INDEX(Stock!C2:C500,MATCH(B2,Stock!B2:B500,0))`. Names with spaces go in single quotes.

## XMATCH as a newer option

Microsoft's MATCH page points to XMATCH, which searches in any direction and returns exact matches by default, as in `=INDEX(C2:C5,XMATCH(F2,B2:B5))`. It is absent from older versions too, so keep the classic pair for files that travel.

## When a helper column is better

If a two-condition array formula looks hard, add a helper column that joins both values on the source sheet. A plain MATCH is then enough and colleagues can follow it.

## Questions and answers

### Can it search by two conditions?

Yes: `=INDEX(C2:C5,MATCH(1,(B2:B5=F2)*(D2:D5>0),0))`. Older versions need Ctrl+Shift+Enter.

### Does it work in Google Sheets?

Yes, both INDEX and MATCH are there.

### What is the easiest way to learn it?

Test MATCH in its own cell first, then place it inside INDEX.

### What if several rows match?

The first is returned. Use a filter or the FILTER function in newer versions to see all.

## Summary

Read the formula in two steps: “which position?” and “what is there?”. If you want to automate your reports, we can talk it through in a [free audit](/en/request/).

## More on this topic

- [How to use VLOOKUP in Excel: syntax and example](/en/blog/how-to-use-vlookup-in-excel/)
- [XLOOKUP vs VLOOKUP: which one to use and when](/en/blog/xlookup-vs-vlookup-which-to-use/)
- [What is Power Query and how to use it in Excel](/en/blog/what-is-power-query-and-how-to-use-it/)
