---
title: How to Use IMPORTRANGE in Google Sheets, With Examples
description: How to use IMPORTRANGE in Google Sheets: syntax, a two-branch sales example, the access prompt and #REF! error, size limits and common fixes for slow imports.
date: 2026-12-27
slug: how-to-use-importrange-in-google-sheets
type: article
tags: Google Sheets, IMPORTRANGE, formulas, reporting
key: google-sheets-da-importrange-formulasi
rubric: biznes
cohort: biz3
---

To use IMPORTRANGE in Google Sheets, type =IMPORTRANGE("spreadsheet URL", "Sheet!A2:D100") in an empty cell. It pulls that range from another file and keeps it updated. The first time you connect two files you will see #REF!, and you need to click Allow access before any data appears.

## Syntax and separators

The function takes two arguments. The first is the URL of the source spreadsheet, or a cell that holds the URL. The second is a text string with the sheet name and range, such as "Sales!A2:D100". If you leave the sheet name out, the first sheet is used. Both values go in quotation marks, as shown in [Google's help page](https://support.google.com/docs/answer/3093340).

The argument separator depends on the spreadsheet locale (File → Settings). Some locales use a comma, others a semicolon. If Sheets reports a parse error, swap the separator first. The examples below use commas.

## Example: combining sales from two branches

Suppose the Tashkent and Samarkand branches keep separate files, each with a Sales tab:

| Date | Item | Qty | Amount, UZS |
|---|---|---|---|
| 01.12.2026 | Teapot | 12 | 1,440,000 |
| 02.12.2026 | Bowl set | 8 | 1,200,000 |
| 03.12.2026 | Cauldron | 3 | 1,350,000 |

This is an illustrative example. In the manager's summary file, put the Tashkent URL in A1 and the Samarkand URL in B1. One branch looks like this:

=IMPORTRANGE(A1, "Sales!A2:D500")

To stack both branches, wrap them in curly braces: ={IMPORTRANGE(A1,"Sales!A2:D500"); IMPORTRANGE(B1,"Sales!A2:D500")}. The semicolon inside braces places the blocks one under the other.

Remove empty rows with QUERY: =QUERY({IMPORTRANGE(A1,"Sales!A2:D500"); IMPORTRANGE(B1,"Sales!A2:D500")}, "select * where Col1 is not null", 0). Inside such an array, columns are addressed as Col1, Col2 and so on. More in [Google Sheets QUERY Function Examples for Sales Data](/en/blog/google-sheets-query-function-examples/).

## The access prompt and #REF!

The first connection between two files returns #REF!, and hovering over the cell shows an Allow access button. After one click the data starts to flow. Connect each source with a plain formula and grant access first, then merge them into an array, otherwise the whole construction may show an error.

If you do not own the source, ask its owner for view access. Note that once access is granted, every editor of the summary file can import any part of the source. If the source holds personal data about employees, move the columns you need into a separate file and connect that one.

## From Level Marketing's experience: one source for every report

Level Marketing is a marketing agency in Tashkent with more than 25 specialists and over 200 projects. Across our ad accounts the average cost of a lead differs a lot by niche: $1.59 in education, $0.49 in medicine and $4.39 in furniture and interiors. So when you merge branch or service reports into one sheet, we advise adding niche and region columns; a single blended average explains very little. In education, for instance, a lead costs $1.27 in Tashkent and $2.13 in the regions.

A practical rule: keep a manual-entry tab in the source file and only formulas in the summary. If you want to see how spend connects to leads, request a [free audit](/en/request/).

## Common errors and limits

| What you see | Cause | Fix |
|---|---|---|
| #REF! | no access, or cells below are occupied | allow access, clear the area |
| long "Loading…" | too many import requests | narrow the ranges |
| late updates | chain of imports | shorten the chain |
| size error | 10 MB cap per request | aggregate in the source first |

Google's help page lists the 10 MB cap and advice on chains as of December 2026. Calculating a total in the source file and importing only that number is much faster than moving a million rows.

## When you need IMPORTRANGE and when you do not

Two tabs in one file only need a normal reference such as =Sales!A2. IMPORTRANGE is for separate files filled in by different people. If volume grows and the report slows down, consider a database or a CRM; an intermediate step is described in [CRM template in Google Sheets: columns, formulas, routine](/en/blog/crm-template-in-google-sheets/). For a broader comparison see [Excel vs Google Sheets: which one for business](/en/blog/excel-vs-google-sheets/).

## Checking the import

After connecting, compare row counts and totals between source and summary. In the three-row example the total is UZS 3,990,000. Check one date by eye as well, because two files with different locales can swap day and month. Take the range with some headroom, such as A2:D500, so new rows arrive, but avoid whole columns, which slow the report. If someone inserts or moves a column in the source, the formula will not notice, so agree with the team that column order stays fixed.

## Questions and answers

### Does formatting come across?

No. You receive values, and you set colours and column widths in the summary file.

### What happens if the source file is deleted?

The formula stops receiving data and shows an error. If the report must be kept, copy the values to a separate tab at month end.

### Can the URL come from a cell?

Yes, and it is convenient: when the source changes you edit one cell.

### What if the source tab is renamed?

The range is plain text, so it will not update itself. Edit the name in the formula, and put names with spaces in single quotes: 'Monthly sales'!A2:D100.

## Conclusion

IMPORTRANGE needs three things: the source URL, an exact range and access granted once. After that you build reports with QUERY or SUMIFS.

## More on this topic

- [Google Sheets QUERY Function Examples for Sales Data](/en/blog/google-sheets-query-function-examples/)
- [Excel vs Google Sheets: which one for business](/en/blog/excel-vs-google-sheets/)
- [Google Sheets for marketers: 6 tools around one leads table](/en/blog/google-sheets-for-marketers/)
