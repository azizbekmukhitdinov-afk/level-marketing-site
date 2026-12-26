---
title: 2 on 2 off work schedule: calendar, hours and pay
description: 2 on 2 off work schedule: how the cycle runs, shifts and hours per month, a two-shift sample, a spreadsheet formula, pay example and Uzbek legal limits.
date: 2026-12-26
slug: 2-on-2-off-work-schedule
type: article
tags: 2 on 2 off, shifts, staff schedule, labour code
key: ish-jadvali-2-ga-2
rubric: biznes
cohort: biz2
---

A 2 on 2 off work schedule means an employee works two days in a row, then has two days off, and the cycle repeats. A 30-day month usually gives 14–16 shifts. Shifts can be up to 12 hours, so shops, cafés, security and reception desks often use it.

## What the schedule looks like

Two employees can cover one position: while one works, the other rests. Day and night shifts require four people. An eight-day sample (W for work, O for off):

| Employee | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| A (day) | W | W | O | O | W | W | O | O |
| B (day) | O | O | W | W | O | O | W | W |

The cycle does not match the week, so days off fall on different weekdays each week. That is the main feature of 2/2.

## Shifts and hours per month

The number of shifts depends on month length and when the cycle starts. A 12-hour shift with two 30-minute breaks gives 11 working hours.

| Days in month | Shifts | Hours (at 11) |
|---|---|---|
| 28 | 14 | 154 |
| 30 | 14–16 | 154–176 |
| 31 | 15–16 | 165–176 |

Compare these with the norm in the official work calendar; under aggregated accounting, hours above the norm for the whole accounting period count as overtime.

## Building it in Google Sheets

Put the first working day in A2 and dates from B1. Formula in the employee row:

> `=IF(MOD(B$1-$A2,4)<2,"W","O")`

For the second employee enter a date two days later in A3. Count monthly shifts with `=COUNTIF(B2:AF2,"W")`. Depending on settings, the separator may be a semicolon.

## Legal limits in Uzbekistan

The Labour Code's basic norm is 40 hours a week. A 12-hour shift requires aggregated working-time accounting: a period of up to 12 months and no shift over 12 hours. There must be at least 12 hours of rest between shifts, two breaks when a shift exceeds 8 hours, and night hours (22:00–06:00) paid at 1.5 times or more ([lex.uz](https://lex.uz/docs/6257288), as of December 2026). See the details in [Shift work schedule in Uzbekistan: rules for shops and cafés](/en/blog/shift-work-schedule-uzbekistan/) and check your case with an accountant or lawyer.

## From Level Marketing's experience: rotas and reply speed

We are a marketing agency in Tashkent, three years old, with more than 30 brands. We aim to answer a lead within 30 minutes, and the AI assistant in our CRM reminds the team of leads with no call.

Our advice for a business on 2/2: write down who takes over enquiries at each shift change. Hand over unanswered messages along with an owner, or a customer who wrote on a day off is forgotten. Match advertising hours to when people are actually there. To find where leads get lost, [book a free audit](/en/request/).

One more check: once a month compare how many enquiries arrived on each shift and how quickly they were answered. A slow shift may lack staff or a clear rule.

## How pay is calculated

With a fixed salary the amount often stays the same month to month and differences are balanced at the end of the accounting period. With hourly pay: **pay = hours worked × rate + night and holiday premiums**.

Illustrative example: 20,000 soums an hour, 15 shifts × 11 hours = 165 hours, so base pay is 3,300,000 soums. If 30 of these are night hours with a 50 percent premium, add 30 × 10,000 = 300,000, for 3,600,000 soums in total. Rates are examples only.

## Pros and cons

| Pros | Cons |
|---|---|
| two days off in a row | 12-hour shifts are tiring |
| open every day | harder record keeping |
| less commuting | days off drift through the week |
| two people cover a post | sickness cover needed |

Alternatives are 5/2 with eight-hour days, two short shifts or a mix. Ready forms: [Staff schedule template: shifts and weekly table](/en/blog/staff-schedule-template/).

## Common mistakes

- Putting someone on two shifts in a row to cover a sick colleague.
- Counting breaks as work time or giving none.
- No timesheet.
- Not checking the norm at the end of the period.
- Publishing the rota at the last minute.

Keep hours as described in [What is a timesheet? A filled example and the rules](/en/blog/what-is-a-timesheet/).

## Four crews for day and night

A round-the-clock site needs two 12-hour shifts and four crews: two alternating on days and two on nights, each on a 2/2 cycle. Swapping day and night crews monthly is fairer, provided the 12-hour rest is kept. Night work is restricted for some categories of staff, so ask a lawyer.

## Who should avoid 2/2

If work happens only in office hours or needs intense concentration, 12-hour shifts may raise error rates; 5/2 or shorter shifts suit better. Record customer flow by hour and ask the team before deciding.

## Questions and answers

### How many days a month do people work on 2/2?

Usually 14–16, depending on month length and the start date.

### What about holidays?

Leave follows the Code; holiday work is paid at least double or, if the employee prefers, compensated with another day off plus at least single pay.

### Is a 12-hour shift allowed?

Only with aggregated accounting and breaks.

### Do I need a reserve employee?

Plan cover for illness and leave in advance.

## Conclusion

2 on 2 off gives long shifts and free days but needs careful records. Publish the rota early and reconcile hours. To align advertising and customer flow with your team's schedule, [request a free audit](/en/request/).

## More on this topic

- [Shift work schedule in Uzbekistan: rules for shops and cafés](/en/blog/shift-work-schedule-uzbekistan/)
- [Staff schedule template: shifts and weekly table](/en/blog/staff-schedule-template/)
- [What is a timesheet? A filled example and the rules](/en/blog/what-is-a-timesheet/)
