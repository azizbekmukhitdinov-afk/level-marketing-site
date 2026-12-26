---
title: How to Calculate Age and Length of Service in Excel
description: Calculate age and length of service in Excel with DATEDIF and TODAY: years, months and days, adding several employment periods and fixing errors.
date: 2026-12-27
slug: how-to-calculate-age-and-length-of-service-in-excel
type: article
tags: Excel, DATEDIF, length of service, HR
key: excel-da-tugilgan-sana-boyicha-yoshni-hisoblash
rubric: biznes
cohort: biz3
---

To calculate age from a date of birth in Excel, enter =DATEDIF(B2,TODAY(),"y"), where B2 holds the birth date; the result is completed years. Length of service works the same way with the hiring date, adding the "ym" and "md" units for months and days.

The argument separator depends on your regional settings: a comma or a semicolon.

## How DATEDIF works

[DATEDIF](https://support.microsoft.com/en-us/office/datedif-function-25dba1a4-2812-480b-84dd-8b32a451b35c) returns the difference between two dates in a chosen unit: DATEDIF(start, end, unit). If the start is later than the end you get #NUM!.

| Unit | Returns |
|---|---|
| "y" | full years |
| "m" | full months |
| "d" | days |
| "ym" | months beyond full years |
| "md" | days beyond full months |
| "yd" | days beyond full years |

Microsoft warns that "md" can be inaccurate in some cases, so check it in important documents.

## Age in years, months and days

B2 is 15 March 1995 and D1 holds the calculation date, 27 December 2026.

| Value | Formula | Result |
|---|---|---|
| Years | =DATEDIF(B2,D1,"y") | 31 |
| Months | =DATEDIF(B2,D1,"ym") | 9 |
| Days | =DATEDIF(B2,D1,"md") | 12 |

In one line:

=DATEDIF(B2,D1,"y")&" years "&DATEDIF(B2,D1,"ym")&" months "&DATEDIF(B2,D1,"md")&" days"

TODAY() changes daily. If the figure belongs to an order or report date, type that date into its own cell.

## Length of service

From 1 September 2019 to 27 December 2026 is 7 years, 3 months and 26 days. If the last working day must count, add one to the end date: DATEDIF(A2,B2+1,"m").

## Adding several periods

Text results cannot be summed, so work in months.

| Start | End | Formula | Months |
|---|---|---|---|
| 10.02.2018 | 09.05.2021 | =DATEDIF(A2,B2+1,"m") | 39 |
| 01.06.2021 | 31.12.2026 | =DATEDIF(A3,B3+1,"m") | 67 |

The total is 106 months: =INT(106/12) gives 8 years and =MOD(106,12) gives 10 months. Leftover days are dropped. Official service rules are separate; rely on lex.uz and your HR procedure for documents.

## From Level Marketing's experience: tidy data in spreadsheets

Level Marketing is a marketing agency in Tashkent with more than 25 specialists. Errors in HR, advertising and lead sheets can come from wrongly formatted data, so we advise storing dates as dates, not text, and restricting input with data validation.

Give one person responsibility for the sheet and keep column names fixed: formulas depend on that structure and one moved column can break a report. Checking for blank and duplicate rows once a week is also a good habit.

We present each client's monthly report in person, and every figure should show its source and date. If your lead sheet records arrival time, a formula will show whether you reply within 30 minutes. To tidy up your sales records, [request a free audit](/en/request/).

## Common errors

- **#NUM!**: the start date is after the end date.
- **#VALUE!**: the date is stored as text; test with =ISNUMBER(B2).
- **A large number instead of age**: the cell is formatted as a date; choose General.
- **#NAME?**: the function name is mistyped.

Convert text dates with Data → Text to Columns or DATEVALUE and spot-check the result.

## Age groups and next birthday

Group: =IF(C2<25,"under 25",IF(C2<40,"25–39","40+")). Next birthday: =EDATE(B2,(DATEDIF(B2,TODAY(),"y")+1)*12), formatted as a date. Limit access to files with personal data.

## Calculating a whole list

Write the formula in the first row of the staff table and fill down. Make the calculation date an absolute reference, $D$1, or it will shift.

| A | B | C |
|---|---|---|
| Name | Birth date | Age |
| Employee 1 | 15.03.1995 | =DATEDIF(B2,$D$1,"y") |
| Employee 2 | 02.11.2001 | =DATEDIF(B3,$D$1,"y") |

Wrap it so empty rows stay empty: =IF(B2="","",DATEDIF(B2,$D$1,"y")). An Excel table (Ctrl+T) extends the formula to new rows.

## Checking the result

Test by hand a birthday today, one tomorrow and a 29 February birth date, and a hire at the end of a month. If a bonus or extra leave depends on the number, compare it with HR records. Sort the list by the result and look at the smallest and largest values: an age of 3 or 126 almost always means a mistyped year.

## Spotting anniversaries early

For HR planning you can show the date someone reaches a given age: =EDATE(B2,12*N). A five-year work anniversary is the hiring date plus 60 months. Highlight dates in the next 30 days with conditional formatting so nothing is missed. Do not type legal thresholds such as pension age from memory; check the current rule on lex.uz and note the source beside it.

## When dates come from another program

Exports from accounting systems and forms often hold dates as text: they align left and take no part in calculations. Keep a copy of the original column, convert the copy and compare several values. Check especially that day and month have not swapped: 03.05 and 05.03 are different dates and no error message appears. If the data comes from a form, switch it to a calendar picker, which is safer than fixing afterwards. Keep only the personal data you need and do not forward the file in group chats.

For trickier cases, [AI for spreadsheets](/en/blog/ai-for-spreadsheets/) can draft formulas, and [Excel prompts](/en/blog/excel-prompts/) give a starting point.

## Questions and answers

### Why is DATEDIF missing from suggestions?

It is a compatibility function; it may not appear in autocomplete but works when typed.

### Can YEARFRAC calculate age?

Yes: =INT(YEARFRAC(B2,TODAY(),1)). Compare with DATEDIF on boundary dates.

### Does it work in Google Sheets?

Yes, DATEDIF exists there too.

## Conclusion

Use DATEDIF with "y" for age, "y", "ym" and "md" for service, and add periods in months. Check the date format first.

## More on this topic

- [Excel prompts: 22 ready-made prompts and a formula check](/en/blog/excel-prompts/)
- [AI for Excel and Google Sheets: formulas, cleaning, pivots](/en/blog/ai-for-spreadsheets/)
- [Excel vs Google Sheets: which one for business](/en/blog/excel-vs-google-sheets/)
