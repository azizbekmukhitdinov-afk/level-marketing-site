---
title: How to round numbers in Excel: functions and examples
description: How to round numbers in Excel with ROUND, ROUNDUP, ROUNDDOWN, MROUND and CEILING: syntax, price examples in soums and the mistakes to avoid.
date: 2026-12-27
slug: how-to-round-numbers-in-excel
type: article
tags: excel, rounding, formulas, pricing
key: excel-da-yaxlitlash-funksiyalari
rubric: biznes
cohort: biz3
---

To round numbers in Excel use ROUND(number, digits), which follows ordinary rounding. ROUNDUP always goes up, ROUNDDOWN always goes down, and MROUND, CEILING and FLOOR round to a step you choose. To round an amount in soums to the nearest thousand, write =ROUND(A2,-3).

## What each function does

Compare them on one value, A2 = 1,247,600.

| Formula | Result | Rule |
|---|---|---|
| =ROUND(A2,-3) | 1,248,000 | Ordinary rounding |
| =ROUNDUP(A2,-3) | 1,248,000 | Away from zero |
| =ROUNDDOWN(A2,-3) | 1,247,000 | Towards zero |
| =MROUND(A2,5000) | 1,250,000 | Nearest multiple |
| =CEILING(A2,10000) | 1,250,000 | Multiple above |
| =FLOOR(A2,10000) | 1,240,000 | Multiple below |

In Russian or Uzbek regional settings the separator is usually a semicolon.

## Reading the digits argument

A positive value keeps decimals, zero returns a whole number and a negative value rounds the integer part ([Microsoft: ROUND](https://support.microsoft.com/en-us/excel/functions/round-function)).

- `=ROUND(2.7182,2)` → 2.72
- `=ROUND(A2,0)` → whole soums
- `=ROUND(A2,-2)` → nearest hundred
- `=ROUND(A2,-6)` → nearest million: 1,000,000

[ROUNDUP](https://support.microsoft.com/en-us/excel/functions/roundup-function) and [ROUNDDOWN](https://support.microsoft.com/en-us/excel/functions/rounddown-function) share the syntax and differ only in direction.

## INT versus TRUNC

They agree on positive numbers and differ on negative ones: =INT(-2.5) gives -3, the next lower integer, while =TRUNC(-2.5) gives -2 by cutting off the fraction. This matters for refunds and debts.

## Formatting is not rounding

Hiding decimals through cell format leaves the value unchanged. Three cells of 0.4 show as "0" while their total 1.2 shows as "1", so the sheet seems to add wrongly. When the calculation needs the rounded value, put ROUND into the formula. Agree with your accountant whether to round per line or only the total, and apply one rule everywhere.

## From Level Marketing's experience: precision in ad reports

Level Marketing is a marketing agency in Tashkent with more than 200 projects behind it. In ad reporting, rounding changes conclusions, because a lead often costs less than a dollar.

In our ad accounts a lead-form lead averages 0.39 dollars for electronics and tool stores and 0.49 in medicine. Round to whole dollars and both become zero. We advise showing cost per lead with two decimals and total spend in whole dollars or thousands of soums.

Another working rule: calculate cost per lead from raw spend and raw lead count, not from rounded figures, and round last. If you want to check how your report metrics are built, [request a free audit](/en/request/).

This keeps comparisons between niches and months honest for the owner.

## Practice: a retail price with a step

An illustrative case: cost in B2, markup 35%, price must be a multiple of 500 and never rounded down.

| Cost | Formula | Price |
|---|---|---|
| 18,700 | =CEILING(B2*1.35,500) | 25,500 |
| 42,000 | =CEILING(B3*1.35,500) | 57,000 |
| 9,300 | =CEILING(B4*1.35,500) | 13,000 |

Check: 18,700 × 1.35 = 25,245, and the next multiple of 500 is 25,500. For a price ending in 900 use =CEILING(B2*1.35,1000)-100. See [margin vs markup](/en/blog/margin-vs-markup/) for how the two differ.

Packaging works the same way: you need 100 units, a box holds 24, so =ROUNDUP(100/24,0) gives 5 boxes.

## Common mistakes

- Changing the format and assuming the number is rounded.
- Giving MROUND a number and a step with different signs, which returns #NUM!.
- Totalling raw values while rows show rounded ones.
- Typing 35 where 35% is meant.
- Turning a number into text with TEXT and then calculating with it.

Currency conversion also needs rounding; see [converting prices by exchange rate](/en/blog/converting-prices-by-exchange-rate-in-excel/).

## A discount example

To get a tidy price after a discount, calculate first and round second. B2 = 189,000 with 15% off:

| Step | Formula | Result |
|---|---|---|
| Discounted price | =B2*(1-15%) | 160,650 |
| Down to thousands | =FLOOR(C2,1000) | 160,000 |
| Nearest 500 | =MROUND(C2,500) | 160,500 |
| Real discount | =1-D2/B2 | about 15.3% |

## Instalments without a missing soum

One million split three ways gives 333,333.33, and three rounded payments total 999,999. Calculate the first two with =ROUND($A$1/3,0) and the last with =$A$1-SUM(B1:B2), so the final payment absorbs the difference and the schedule matches the contract exactly.

## Questions and answers

### How does ROUND treat a half?

Away from zero: 2.5 becomes 3 and -2.5 becomes -3.

### Can I round a whole column at once?

Put the formula in the next column, fill it down and paste as values if needed.

### How do I round time to 15 minutes?

=MROUND(A2,"0:15") returns the nearest quarter hour.

### MROUND or CEILING?

The first goes to the nearest step, the second only up. If a price must not fall below cost plus markup, CEILING is safer.

## Conclusion

Use ROUND for everyday work, ROUNDUP and ROUNDDOWN for a fixed direction and the multiple functions for price steps. Round at the very end.

## More on this topic

- [How to add and extract VAT in Excel: formulas](/en/blog/how-to-add-and-extract-vat-in-excel/)
- [Converting prices by exchange rate in Excel](/en/blog/converting-prices-by-exchange-rate-in-excel/)
- [How to convert numbers to words in Excel: VBA code](/en/blog/how-to-convert-numbers-to-words-in-excel/)
