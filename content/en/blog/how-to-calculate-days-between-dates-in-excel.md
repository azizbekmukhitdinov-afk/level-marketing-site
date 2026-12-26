---
title: How to calculate days between dates in Excel
description: Calendar days, working days, months and years between dates in Excel and Google Sheets: formulas, an example, holidays and common errors.
date: 2026-12-27
slug: how-to-calculate-days-between-dates-in-excel
type: article
tags: excel, dates, working days, formulas
key: excel-da-ikki-sana-orasidagi-kunlar
rubric: biznes
cohort: biz3
---

To calculate days between dates in Excel, subtract the earlier date from the later one: `=B2-A2`. Excel stores dates as numbers, so the result is a count of days. Use NETWORKDAYS.INTL for working days and DATEDIF for whole months or years. If you see a date instead of a number, set the cell format to General.

## Simple subtraction and counting to today

| Question | Formula | Example result |
|---|---|---|
| Days between | `=B2-A2` | 26 |
| Counting both ends | `=B2-A2+1` | 27 |
| Days left until a deadline | `=B2-TODAY()` | changes daily |
| Days elapsed | `=TODAY()-A2` | changes daily |

Here A2 is 01.12.2026 and B2 is 27.12.2026. If the first day of a rental or service also counts, add 1; the contract decides.

## How to count working days

Many sales teams in Uzbekistan work six days a week, so you need a count where only Sunday is off:

`=NETWORKDAYS.INTL(A2,B2,11)`

Code 11 means Sunday only, while 1 (or nothing) means Saturday and Sunday. List holidays separately and pass them as the fourth argument: `=NETWORKDAYS.INTL(A2,B2,11,$H$2:$H$10)`. The function counts both the start and end day. From 01.12.2026 to 27.12.2026 without holidays that gives 23 working days. The arguments are described on the [Microsoft support page](https://support.microsoft.com/en-us/excel/functions/networkdays-intl-function). With a Russian locale use semicolons.

## Months and years with DATEDIF

`=DATEDIF(A2,B2,"m")` gives whole months, `"y"` whole years and `"d"` days. Length of service: `=DATEDIF(A2,TODAY(),"y")&" y "&DATEDIF(A2,TODAY(),"ym")&" m"`. Microsoft warns that the function is kept for older files and can calculate incorrectly in some cases, and it does not recommend the `"md"` unit ([DATEDIF page](https://support.microsoft.com/en-us/excel/functions/datedif-function)).

## From Level Marketing's experience: counting days is part of the plan

We are a marketing agency in Tashkent; we produce Reels in 48 hours and work to answering a lead within 30 minutes. If such deadlines are not visible in a sheet, everyone reads the word “fast” differently.

We suggest three date columns per order — enquiry, payment, handover — with working days between them calculated by formula. It helps most where buyers think for a long time. In real estate and construction, for instance, a lead-form lead across our accounts averages $2.02, yet a good while may pass between enquiry and deal. So compare ad spend not with sales of the same month but with sales from those very enquiries.

We can go through your process in a [free audit](/en/request/).

One more habit: keep dates in one column and one format, and put words like “tomorrow” or “at the weekend” in a note column, so formulas keep working.

Review deadlines with the team once a week.

Agree who enters dates and when.

Always state the report date.

## Adding days to a date

The reverse task is just as common: `=A2+14` gives the date two weeks later, and `=WORKDAY.INTL(A2,10,11)` the tenth working day skipping Sundays. You can build a contract payment schedule this way and then let [conditional formatting](/en/blog/excel-conditional-formatting-for-due-dates/) flag dates that have arrived.

## Common errors

#VALUE! means one of the dates is text. An entry such as `27/12/26` may not be recognised, so type dates in your computer's format and check that they align to the right. DATEDIF returns #NUM! when the start date is later than the end date. `########` points to a negative date or a narrow column.

## Average time from enquiry to payment

With the enquiry date in A and payment date in B, put `=IF(B2="","",B2-A2)` in C2, copy it down and take `=AVERAGE(C2:C500)`. In an illustrative case one buyer paid after 3 days and another after 14, so the average is 8.5 days. People who did not buy are left out, so count them separately. One very long deal distorts the average; add `=MEDIAN(C2:C500)` as well.

## A monthly payment schedule

For monthly payments from 05.01.2027, put the first date in A2 and use `=EDATE(A2,1)` for the next ones. It handles different month lengths, whereas `=A2+30` slowly drifts. Show the days left beside it with `=A2-TODAY()`.

## When a date arrives as text

Dates moved from another system are often text. If `=ISNUMBER(A2)` returns FALSE, select the column, run Text to Columns and on the last step choose the Date format with day-month-year order.

## Days left in the month and target pace

With the report date in A1, `=EOMONTH(A1,0)` gives the month end and `=NETWORKDAYS.INTL(A1+1,EOMONTH(A1,0),11)` the working days left without Sundays. In an illustrative case the monthly target is 100,000,000 so‘m, 70,000,000 is sold and 6 working days remain, so 5,000,000 a day is needed. Add holidays as the fourth argument.

## Show lateness clearly

After a deadline `=B2-TODAY()` turns negative and the minus is easy to miss. Use `=IF(B2<TODAY(),"Late: "&(TODAY()-B2)&" days",B2-TODAY())` and keep a numeric column beside it for averages and sorting.

## When not to use TODAY

Refer to a cell holding the report date and an old report will show the same figures when reopened.

## Questions and answers

### How do I turn days into weeks?

`=(B2-A2)/7`, or `=INT((B2-A2)/7)` for whole weeks.

### What if times are included?

The difference has a fraction; multiply by 24 to get hours.

### Does this work in Google Sheets?

Yes, subtraction, DATEDIF and NETWORKDAYS.INTL are available.

### How do I calculate age?

`=DATEDIF(birth_date,TODAY(),"y")`.

## Summary

Subtract for calendar days and use NETWORKDAYS.INTL for working days. To keep deadlines and sales under control, ask for a [free audit](/en/request/).

## More on this topic

- [Excel conditional formatting for due dates](/en/blog/excel-conditional-formatting-for-due-dates/)
- [Excel IF function with business examples](/en/blog/excel-if-function-with-business-examples/)
- [Expense sheet template: columns and formulas](/en/blog/expense-sheet-template/)
