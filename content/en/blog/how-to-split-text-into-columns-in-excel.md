---
title: How to split text into columns in Excel: 3 ways
description: Split text into columns in Excel with the wizard, TEXTSPLIT or formulas, with a name and phone example, the Google Sheets way and fixes.
date: 2026-12-27
slug: how-to-split-text-into-columns-in-excel
type: article
tags: excel, split text, text to columns, data cleaning
key: excel-da-matnni-ustunlarga-ajratish
rubric: biznes
cohort: biz3
---

To split text into columns, select the column and choose Data → Text to Columns, pick Delimited and set the separator: comma, space or semicolon. Newer versions also have the TEXTSPLIT formula. The result overwrites cells to the right, so leave empty columns there first.

## Text to Columns, step by step

This is the fastest way for a one-off split.

1. Check there are enough empty columns to the right.
2. Select the column with the text.
3. Data → Data Tools → Text to Columns.
4. Choose Delimited and click Next.
5. Set the separator and check the preview.
6. Give the phone column the Text format and click Finish.

The last step matters: otherwise a leading zero disappears or a long number displays oddly. In Excel for the web the screen may look different.

## Example: name, phone and city in one cell

Illustrative data in A2:A4:

| Source text (A) | Name (B) | Phone (C) | City (D) |
|---|---|---|---|
| Aziza Karimova;901112233;Tashkent | Aziza Karimova | 901112233 | Tashkent |
| Bekzod Aliyev;935556677;Samarkand | Bekzod Aliyev | 935556677 | Samarkand |
| Madina Yusupova;977778899;Fergana | Madina Yusupova | 977778899 | Fergana |

Enter `=TEXTSPLIT(A2,";")` in B2 and the three values spill into B, C and D, updating when the source changes. Russian regional settings write it as `=TEXTSPLIT(A2;";")`. See the [Microsoft support page](https://support.microsoft.com/en-us/excel/functions/textsplit-function).

## Formulas for older Excel

Without TEXTSPLIT, separate first and last name at the space:

- First name: `=LEFT(A2,FIND(" ",A2)-1)`
- Last name: `=MID(A2,FIND(" ",A2)+1,100)`

A cell without a space raises an error, so `=IFERROR(LEFT(A2,FIND(" ",A2)-1),A2)` is safer. Remove extra spaces with TRIM first.

## From Level Marketing's experience: enquiries often arrive as one line

We are a marketing agency in Tashkent and use Meta lead forms in many projects. Across our ad accounts a lead-form lead for curtains and home textiles averages $1.17, and $0.81 in Tashkent. Splitting such enquiries by hand in a sheet is slow and creates typos in numbers.

We suggest asking for name, phone and district as separate form questions, so nothing needs splitting. If the source still delivers one string, keep the original column and put the result beside it. Store phone numbers as text: when a manager dials a distorted number, a lead you paid for is lost.

We can check the path from enquiry to call in a [free audit](/en/request/).

One more tip: copy the source sheet before splitting. If you pick the wrong separator, going back to the copy is far easier than rebuilding the text.

Give the new columns clear headings straight away.

Keep the original export untouched.

Note who checked the new columns.

## Splitting in Google Sheets

Select the cells, choose Data → Split text to columns and pick the character in the Separator list. The formula version is `=SPLIT(A2,";")`. More in the [Google help centre](https://support.google.com/docs/answer/6325535?hl=en).

## Common problems

Values landed on top of neighbouring data: there was no room to the right, so press Ctrl+Z. If TEXTSPLIT shows #SPILL!, the cells it needs are occupied. With mixed separators, first unify them with Ctrl+H. After splitting, check for repeats using the method for [finding duplicates](/en/blog/how-to-find-and-remove-duplicates-in-excel/).

## Splitting order lines

Not all data uses a single character. In an illustrative line “K-103 | Wardrobe | 2 pcs” the separator is a bar with spaces:

`=TEXTSPLIT(A2," | ")`

The third column keeps “2 pcs”. To get a number use `=VALUE(LEFT(D2,FIND(" ",D2)-1))`, which you can then add up.

## Taking only the last word

Newer versions offer `=TEXTAFTER(A2," ",-1)` for the last part and `=TEXTBEFORE(A2," ")` for the first. In older ones Flash Fill (Ctrl+E) is handy: type two samples, fill the rest and check.

## Which method to choose

Use Text to Columns for a one-off with a clear separator, TEXTSPLIT when the source keeps changing, LEFT, MID and FIND in old Excel and Flash Fill when the order varies. If the same kind of file arrives every week, set the steps up once in [Power Query](/en/blog/what-is-power-query-and-how-to-use-it/) and just refresh.

## Check after splitting

Look for empty cells and mismatched values. A row with a phone number in the name column usually means a separator was missing in the source.

## Put phone numbers into one shape

After splitting, the phone column is usually the messiest. This formula unifies Uzbek numbers: `="+998"&RIGHT(SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(C2," ",""),"-",""),"+",""),9)`. “90 111-22-33” becomes `+998901112233`. It is wrong for other country codes, so review those separately, then [count repeats](/en/blog/how-to-use-countif-in-excel/).

## A file that arrives every week

Prepare a template sheet: paste the text into the first column while split formulas wait beside it, wrapped as `=IF(A2="","",TEXTSPLIT(A2,";"))`. Check the first rows each time in case the field order has changed.

## Before passing the table on

Once names and phones sit in separate columns they are easy to copy. Share the file only with people who work with it and drop columns they do not need.

## Questions and answers

### Can I join columns back together?

Yes: `=A2&" "&B2` or the TEXTJOIN function.

### Can I use several separators at once?

TEXTSPLIT accepts an array such as `{",",";"}`.

### What is Flash Fill?

Type a sample in B2 and press Ctrl+E; Excel fills the rest by pattern. Always check the result.

### Do two separators in a row create an empty cell?

Yes; set the ignore_empty argument of TEXTSPLIT to TRUE.

## Summary

Use the wizard for a one-off and TEXTSPLIT for data that keeps changing. If your lead data is messy, begin with a [free audit](/en/request/).

## More on this topic

- [How to find and remove duplicates in Excel safely](/en/blog/how-to-find-and-remove-duplicates-in-excel/)
- [Clean spreadsheets with AI: a method and ready prompts](/en/blog/clean-spreadsheets-with-ai/)
- [Customer database sheet template: columns and status](/en/blog/customer-database-sheet-template/)
