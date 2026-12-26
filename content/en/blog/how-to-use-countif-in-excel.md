---
title: How to use COUNTIF in Excel to count duplicates
description: Count repeated phone numbers, customers and orders with COUNTIF: syntax, a worked example, COUNTIFS and how to count unique values.
date: 2026-12-27
slug: how-to-use-countif-in-excel
type: article
tags: excel, countif, duplicates, customer database
key: excel-countif-bilan-takrorlanishni-sanash
rubric: biznes
cohort: biz3
---

To count duplicates use `=COUNTIF(range, value)`, which returns how many times the value appears in the range. A result above 1 means the entry is repeated. For example, `=COUNTIF($B$2:$B$500,B2)` reveals identical phone numbers in a customer list. The formula updates as soon as a new row is added inside the range.

## COUNTIF syntax

It takes two arguments: where to count and what to count. The criterion can be a number, text, a comparison or a cell reference, such as `">32"`, `"apples"` or `B4`. COUNTIF handles one condition; COUNTIFS handles several. It ignores letter case. Details are on the [Microsoft support page](https://support.microsoft.com/en-us/excel/get-started/use-the-countif-function-in-microsoft-excel).

## Example: repeated phone numbers

An illustrative list of enquiries:

| Name (A) | Phone (B) | Count (C) | Status (D) |
|---|---|---|---|
| Aziz | 901112233 | 2 | Repeat |
| Malika | 935556677 | 1 | New |
| Aziz A. | 901112233 | 2 | Repeat |
| Rustam | 977778899 | 1 | New |

C2 holds `=COUNTIF($B$2:$B$5,B2)` and D2 holds `=IF(C2>1,"Repeat","New")`. The range is locked while the value changes row by row. Computers set to a Russian locale need `;` between arguments.

## Mark only the second and later copies

To treat the first entry as the original, let the range grow as you copy the formula down:

`=COUNTIF($B$2:B2,B2)`

The first appearance shows 1 and the second 2. Filter for 2 and above and review those rows. This view helps stop two managers calling the same person.

## Put phone numbers into one format first

`+998 90 111-22-33` and `901112233` are different text to the function. Strip the extra characters in a helper column: `=RIGHT(SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(B2," ",""),"-",""),"+",""),9)`. The last nine digits are enough to compare Uzbek numbers. Then run COUNTIF on the helper column. Keep that column: when new enquiries arrive, copy the formula down and carry on checking, while the original entry stays untouched.

## From Level Marketing's experience: repeat enquiries distort the picture

We are a marketing agency in Tashkent working with large volumes of lead-form enquiries: in clinics and medicine alone our ad accounts show about 132,000 leads at an average of $0.49. At that volume a person who sends a form two or three times looks like several customers.

We suggest counting two things separately: leads reported by the ad account and unique phone numbers in your list. The first tells you what advertising costs, the second how many people a manager really works with. Before deleting a repeat, look at the date. Someone coming back a month later may be a warm signal that deserves a faster answer.

We can trace where enquiries get lost in a [free audit](/en/request/).

One more suggestion: fix one day a week for this check and name the person who reviews the result, so repeats do not pile up for months.

Review the result with a manager once a month.

Keep each check with its date.

## COUNTIFS and the number of unique values

For several conditions use `=COUNTIFS($B$2:$B$500,B2,$E$2:$E$500,E2)`, which finds one phone booked twice for the same product. Recent versions count unique numbers with `=COUNTA(UNIQUE(B2:B500))`; limit the range to filled rows if there are blanks. Older versions can use `=SUMPRODUCT(1/COUNTIF(B2:B5,B2:B5))` when no cell is empty.

## Useful criteria

| Task | Formula |
|---|---|
| Deals marked “Sold” | `=COUNTIF(D:D,"Sold")` |
| Rows containing “chair” | `=COUNTIF(C:C,"*chair*")` |
| Orders above 1 million | `=COUNTIF(E:E,">1000000")` |
| Non-empty cells | `=COUNTIF(A2:A500,"<>")` |

Comparing two lists works the same way: if `=COUNTIF(Old!$B:$B,B2)` returns 0, the number is not in the old database. Highlighting and deleting repeats is covered in [how to find and remove duplicates](/en/blog/how-to-find-and-remove-duplicates-in-excel/).

## When the count looks wrong

Check for trailing spaces, numbers stored as text and a range that stops above your newest rows. A range written as a whole column avoids the last problem. If two entries look identical but count as one each, compare their length with LEN.

## What share of the list is repeated

One number shows the state of a list. Count filled rows with `=COUNTA(B2:B500)` and rows that belong to repeat groups with `=COUNTIF(C2:C500,">1")`, where column C holds the COUNTIF result. In an illustrative list of 400 enquiries with 52 such rows the share is 13%. That counts every row in a group, including the first.

## Counting with dates in mind

One number arriving twice today and a number returning after six months are different cases. With the enquiry date in column E:

`=COUNTIFS($B$2:$B$500,B2,$E$2:$E$500,">="&E2-30,$E$2:$E$500,"<="&E2)`

It shows how many enquiries that number sent in the last 30 days. Two or more means the person wrote recently and should go back to the same manager.

## Warn at the moment of entry

In Data Validation choose Custom with `=COUNTIF($B$2:$B$500,B2)=1` and set the alert style to Warning, so the manager sees the message but can still save.

## Google Sheets and large lists

The formula is identical in Google Sheets and works for highlighting: Format → Conditional formatting → Custom formula is, then `=COUNTIF($B$2:$B,B2)>1`. Thousands of COUNTIF formulas slow a big file, so limit the range, convert results to values after checking, or sort by phone and compare neighbouring rows with `=IF(B3=B2,"Repeat","")`.

## Questions before deleting a repeat

Is it really one person, given that families and company staff may share a number? Which record holds more information and which manager owns the customer? Until that is clear, mark the row rather than erase it.

## Questions and answers

### Does COUNTIF work in Google Sheets?

Yes, with the same syntax.

### Why are long numbers miscounted?

Values longer than 15 digits, such as card numbers, are not compared precisely as numbers. They are better left out of such lists.

### How do I count with letter case?

Use `=SUMPRODUCT(--EXACT(B2:B500,B2))`.

### Should I delete duplicates straight away?

Copy the file first and review the marked rows.

## Summary

Clean the data, count, and only then decide what to delete. If your customer list and ad leads do not match, ask for a [free audit](/en/request/).

## More on this topic

- [How to find and remove duplicates in Excel safely](/en/blog/how-to-find-and-remove-duplicates-in-excel/)
- [Excel SUMIFS function with sales examples](/en/blog/excel-sumifs-function-with-sales-examples/)
- [Customer database sheet template: columns and status](/en/blog/customer-database-sheet-template/)
