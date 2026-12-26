---
title: How to calculate hours worked in Excel
description: How to calculate hours worked in Excel: clock in and out, lunch breaks, night shifts, totals above 24 hours and hourly pay, with formulas.
date: 2026-12-27
slug: how-to-calculate-hours-worked-in-excel
type: article
tags: excel, hours worked, timesheet, formulas
key: excel-da-ish-vaqti-va-soatlarni-hisoblash
rubric: biznes
cohort: biz3
---

To calculate hours worked in Excel, subtract the start time from the end time: =C2-B2. Take lunch away too: =C2-B2-D2. For totals above 24 hours apply the [h]:mm format, and to calculate pay multiply the time by 24 to get decimal hours.

## Basic formulas

Type times as 09:00. An illustrative table (A1:E4):

| Employee | In | Out | Lunch | Worked |
|---|---|---|---|---|
| Aziza | 09:00 | 18:00 | 1:00 | =C2-B2-D2 → 8:00 |
| Bekzod | 08:45 | 17:15 | 0:45 | =C3-B3-D3 → 7:45 |
| Sanjar | 22:00 | 06:00 | 0:30 | =MOD(C4-B4,1)-D4 → 7:30 |

Excel stores time as a fraction of a day, so 12:00 is 0.5 and subtraction works ([Microsoft: difference between two times](https://support.microsoft.com/en-us/excel/calculate-the-difference-between-two-times-in-excel)).

## Night shifts and negative time

When a shift crosses midnight, 06:00 minus 22:00 is negative and the cell fills with hash marks. =MOD(C2-B2,1) fixes it, keeping the result between 0 and 24 hours. For shifts longer than a day, enter date and time together: 26.12.2026 22:00.

## Totals above 24 hours

In the ordinary h:mm format =SUM(E2:E31) wraps every day, so 170 hours look like 2:00. Choose Format Cells > Custom and type `[h]:mm`. The square brackets remove the limit.

## Hourly pay

Decimal hours are =E2*24, so 7:45 becomes 7.75. With the rate in F1, a day's pay is =E2*24*$F$1. Illustrative: 30,000 soums an hour for 168 hours a month is 5,040,000 soums.

Lateness: =MAX(0,B2-TIME(9,0,0)). Overtime: =MAX(0,E2-TIME(8,0,0)). Overtime and night premiums are set by law, so check the current Labour Code on [lex.uz](https://lex.uz) with your accountant rather than typing a coefficient from memory.

## From Level Marketing's experience: from timesheet to response speed

Level Marketing is a three-year-old marketing agency in Tashkent with 25+ specialists. Time formulas help more than HR. Log when an ad enquiry arrived and when it was called, and =D2-C2 shows the response time. Our standard is a reply within 30 minutes.

Delay has a price. In our ad accounts a real estate and construction lead from a Meta lead form averages 2.02 dollars, and 1.29 when the whole country is targeted. A cold enquiry wastes that spend. We advise flagging leads that arrive outside working hours and calling them first next morning.

To review how you answer enquiries, [request a free audit](/en/request/).

Two extra columns in the lead sheet, filled right after each call, are enough.

## Summaries by employee

Monthly hours: =SUMIFS(E:E,A:A,"Aziza"). Number of shifts: =COUNTIFS(A:A,"Aziza",E:E,">0"). Average shift: =AVERAGEIFS(E:E,A:A,"Aziza"). Format the results as [h]:mm. Keep the summary on its own sheet so raw entries stay untouched.

## Errors and checks

| Symptom | Cause | Fix |
|---|---|---|
| ##### | Negative time or narrow column | MOD or widen the column |
| #VALUE! | Time typed as text (9.00) | Enter as 09:00 |
| Total too small | h:mm format | [h]:mm |
| Pay 24 times too low | Forgot ×24 | =E2*24*rate |

For the formal record see [what a timesheet is](/en/blog/what-is-a-timesheet/).

## A monthly timesheet layout

Use a Records sheet with employee, date, in, out, lunch and worked: =IF(OR(C2="",D2=""),"",MOD(D2-C2,1)-E2), so open rows show no error. On a Summary sheet count days with COUNTIFS, hours with =SUMIFS(Records!F:F,Records!A:A,A2)*24 as a plain number and late arrivals by counting start times after 9:05, a threshold you replace with your own rule.

To deduct lunch automatically on long shifts use =IF(MOD(D2-C2,1)>TIME(6,0,0),TIME(1,0,0),0). If staff edit their own entries, add a manager's approval column; with many employees an attendance system is safer.

## Fewer disputes

Announce the rules in advance: lunch length, when lateness starts, how you round and who approves overtime. Show each person their rows before payday, and record corrections in a separate column with a reason instead of overwriting the original.

Before rolling it out, test with a normal shift, a night shift, a row with no end time and a total above 24 hours. Check one day on a calculator, then protect the formula columns.

Note any rule change with its start date.

When hours turn into payments, see [how to calculate salary](/en/blog/how-to-calculate-salary/).

## Questions and answers

### Can I round to 15 minutes?

=MROUND(E2,"0:15") goes to the nearest quarter. Staff should know the rule in advance.

### How do I insert the current time quickly?

Ctrl+Shift+; inserts a fixed value. NOW keeps changing and is unsuitable for a timesheet.

### How do I mark weekends?

If =WEEKDAY(A2,2) returns 6 or 7, it is a weekend.

### Do these formulas work in Google Sheets?

Yes, subtraction, MOD and duration formatting are there too.

## Conclusion

End minus start minus lunch, MOD for nights, [h]:mm for totals and ×24 for money. Verify premium rules in law.

## More on this topic

- [What is a timesheet? A filled example and the rules](/en/blog/what-is-a-timesheet/)
- [How to calculate salary in Uzbekistan: formula and example](/en/blog/how-to-calculate-salary/)
- [Personal expense tracker in Excel: table and formulas](/en/blog/personal-expense-tracker-in-excel/)
