---
title: Absolute vs relative references in Excel: $ and F4
description: Absolute vs relative references in Excel: how they differ, the $ sign, the F4 key, mixed references, exchange rate and multiplication table examples.
date: 2026-12-27
slug: absolute-vs-relative-references-in-excel
type: article
tags: Excel, absolute reference, relative reference, formulas
key: excel-da-absolyut-va-nisbiy-katak-manzili
rubric: biznes
cohort: biz3
---

Absolute vs relative references in Excel differ in what happens when you copy a formula: a relative reference (A1) moves with it, an absolute one ($A$1) always points to the same cell. The $ sign locks a column or a row: $A1 locks the column and A$1 the row. The F4 key cycles through these forms.

## The four reference types

| Written as | Type | Copied 2 rows down and 2 columns right |
|---|---|---|
| A1 | relative | C3 |
| $A$1 | absolute | $A$1 |
| A$1 | mixed (row locked) | C$1 |
| $A1 | mixed (column locked) | $A3 |

This follows [Microsoft's help page](https://support.microsoft.com/en-us/excel/switch-between-relative-absolute-and-mixed-references). Excel reads a relative reference as "so many cells from here", so the distance is kept when copied.

## A relative reference example

In an order list each row's total is quantity times price.

| | A | B | C |
|---|---|---|---|
| 1 | Quantity | Price | Total |
| 2 | 3 | 45,000 | =A2*B2 |
| 3 | 5 | 30,000 | =A3*B3 |
| 4 | 2 | 80,000 | =A4*B4 |

Type C2 and drag down: each row uses its own cells. The results are 135,000, 150,000 and 160,000 soums.

## An absolute reference example: exchange rate

The rate sits in one cell and there are many prices. The rate is illustrative; take the current one from the Central Bank website.

| | A | B | C |
|---|---|---|---|
| 1 | Rate, soums | 12500 | |
| 2 | Item | Price, $ | Price, soums |
| 3 | Lamp | 8 | =B3*$B$1 |
| 4 | Chair | 25 | =B4*$B$1 |
| 5 | Table | 60 | =B5*$B$1 |

You get 100,000, 312,500 and 750,000 soums. With =B3*B1, dragging would turn C4 into B4*B2, and B2 holds the text "Price, $", giving an error. When the rate changes you update only B1.

## From Level Marketing's experience: a locked cell in a report

Level Marketing is a 3-year-old marketing agency in Tashkent trusted by more than 30 brands, and we present the monthly report in person at the client's office. Every report table has a constant: an exchange rate, a fee or a plan.

Our advice: do not type it into the formula; keep it in its own cell and lock it with $. If ad spend is in dollars, the soum column is built that way, so the rate changes in one place and the table updates. Lead cost uses a relative reference, dividing each row's spend by that row's leads. The report is then easy to check and an error sits in one place.

To look at your ad report together, [request a free audit](/en/request/).

## Switching with F4

Select the reference in the formula bar and press F4: A1 → $A$1 → A$1 → $A1 → A1. On a laptop you may need to hold Fn. You can also type the $ sign.

## Mixed references: a multiplication grid

Mixed references let one formula fill a whole grid. Quantities are in rows and prices in columns:

| | A | B | C | D |
|---|---|---|---|---|
| 1 | Quantity \ Price | 10,000 | 15,000 | 20,000 |
| 2 | 5 | 50,000 | 75,000 | 100,000 |
| 3 | 10 | 100,000 | 150,000 | 200,000 |
| 4 | 20 | 200,000 | 300,000 | 400,000 |

Type =$A2*B$1 in B2 and drag right and down. $A2 locks the column (quantity is always in A) and B$1 the row (price is always in row 1). D4 becomes =$A4*D$1: 20 × 20,000 = 400,000.

## A named cell as an alternative

Select B1, type "Rate" in the name box left of the formula bar and press Enter. The formula becomes =B3*Rate: easier to read and it does not shift when copied. Google Sheets has named ranges too.

## Common mistakes

- dragging a formula without locking the rate or percentage cell;
- putting $ everywhere, so every row returns the same result;
- confusing column and row, writing A$1 instead of $A1;
- typing the value into the formula (=B3*12500);
- not checking a couple of rows after copying.

To verify, open the formula in the last row and see which cells it points to.

## Example: sales bonus

The bonus percentage sits in one cell and sales in a list. With E1 = 3% (illustrative), names in A and sales in B:

| | A | B | C |
|---|---|---|---|
| 1 | Seller | Sales, soums | Bonus |
| 2 | Employee 1 | 40,000,000 | =B2*$E$1 |
| 3 | Employee 2 | 55,000,000 | =B3*$E$1 |

The bonuses are 1,200,000 and 1,650,000. If each person has their own rate, put it in column D and use =B2*D2: the reference type depends on whether one value serves all rows.

## Share of a total

Each row's share is =B2/SUM($B$2:$B$3). Without locking, the range slides when dragged and shares no longer total 100%. It is a silent error: no warning, wrong answer. Check the sum of the share column.

The same applies to lookup ranges: =VLOOKUP(A2, $F$2:$G$20, 2, 0). Without locking, lower rows may show values as not found.

## Test yourself

C1 holds =A1+$B$1. What happens when you copy it to D3? Answer: =B3+$B$1. A1 moved one column right and two rows down, while $B$1 stayed.

## Questions and answers

### Does the $ sign relate to money?

No. It only marks a lock and does not affect cell formatting.

### How is moving different from copying?

Cut and paste usually keeps references; copying adjusts relative ones.

### Can you lock a cell on another sheet?

Yes: write =Settings!$B$1.

## Conclusion

Use relative references for repeating rows, absolute for one constant value and mixed for filling a grid. For marketing calculations there is a [free audit](/en/request/).

## More on this topic

- [How to calculate growth rate in Excel: formulas](/en/blog/how-to-calculate-growth-rate-in-excel/)
- [Weighted average in Excel: formula and examples](/en/blog/weighted-average-in-excel/)
- [CAGR formula: compound annual growth rate with example](/en/blog/cagr-formula-compound-annual-growth-rate/)
