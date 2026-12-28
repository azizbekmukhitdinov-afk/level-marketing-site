---
title: AI schedule maker: 8 prompts for timetables and shifts
description: AI for school timetables and staff shift schedules: constraints as a table, clash checks, 8 copyable prompts and a worked example for a learning centre and a cafe.
date: 2026-12-12
slug: ai-schedule-maker
type: article
tags: schedule, timetable, shift planning, AI, learning centre
key: dars-jadvali-uchun-neyroset
rubric: biznes
---

An AI schedule maker is a chat assistant that takes your constraints on teachers, rooms and groups as a table and returns a draft timetable. It offers options but does not guarantee the absence of clashes: one teacher can end up in two places at once. So the master schedule lives in a spreadsheet, and AI supplies the draft.

## Which type of AI tool you need for a schedule

A schedule is a game of constraints. AI creates an "option" and a spreadsheet "checks" it. Do not mix those roles.

| Step | Tool type | What a human still checks |
|---|---|---|
| Collecting constraints | plain spreadsheet (Excel, Google Sheets) | every teacher, room, group and time slot entered |
| Draft schedule | chat assistant | every lesson placed, the hour count is right |
| Clash check | spreadsheet formula (COUNTIFS) | no teacher, room or group booked twice |
| Manual edits | spreadsheet | teachers' personal requests, days off |
| Sending messages | chat assistant or a message template | the right time sent to the right parent or employee |

Spreadsheet rules are in [AI for Excel and Google Sheets: formulas, cleaning, pivots](/en/blog/ai-for-spreadsheets/), and a sample table for a marketer is in [Google Sheets for marketers: 6 tools around one leads table](/en/blog/google-sheets-for-marketers/).

## AI makes a better schedule when constraints come as a table

Schedule quality depends on one thing: how precisely the constraints are stated. "The teacher is busy" is not enough; write "Dilnoza works on Monday and Wednesday after 16:00". Split constraints into two kinds:

| Kind | Meaning | Example |
|---|---|---|
| Hard (must not be broken) | one teacher, one group at a time; one room, one group; a group is not in two places | Dilnoza cannot teach two groups at 17:00 |
| Hard (requirement) | room capacity, a lab or a computer room | a group of 15 will not fit a 12-seat room |
| Soft (preferable) | children tire in the second half of the day; a hard subject in the morning | maths in the first or second lesson |
| Soft (comfort) | no gaps for a teacher, days spread evenly | 3 working days a week, not consecutive |

In the prompt write hard constraints as "do not break" and soft ones as "where possible". Then the AI tells the two apart and can say which soft rule it had to break.

## AI for schedules: 8 copyable prompts

General rules are in [How to write prompts: role, context, task and format](/en/blog/how-to-write-prompts/). Below are eight templates. Replace the square-bracket parts with your own and paste the table as text.

1. **Learning centre timetable.** "You build timetables for a learning centre. Here is the data (table): groups [name, lessons a week], teachers [days they work], rooms [capacity]. Hard rules: one teacher, room or group cannot be in two places at once. Return a table: day, time, group, teacher, room."
2. **School timetable draft.** "Build a weekly timetable for grade 5 classes: number of lessons per subject [table]. Hard: one teacher in one class at a time. Soft: harder subjects in the first half of the day, no more than 5 lessons a day."
3. **Check.** "Find the clashes in the timetable below: list the rows where one teacher, room or group is booked twice at the same time. Change nothing, list only."
4. **Fix.** "Remove the clashes you found with minimal changes: move only the necessary lessons and state which lesson you moved from which time to which."
5. **Shift schedule.** "Build a 4-week shift schedule for a [cafe/shop/call centre]. Opening hours [08:00–22:00], at least [2] staff per shift. Staff: [list and their days off]. Each gets [5] shifts a week. Output: an employee × day table."
6. **Cover.** "[Employee] cannot work on [date]. Show 3 cover options with minimal changes to the schedule and state whose weekly shift count goes up."
7. **Personal week.** "My week: [fixed commitments and times]. Add: exercise 3 times, reading 5 hours, 1 evening for family. Keep 30 minutes of rest every day. Give a table and say which requirement does not fit."
8. **Message.** "Write parents a short message about a timetable change: what changed, new time [data], who to write to if it is inconvenient. Formal but warm, no more than 4 sentences."

Some chats do not return a long table in full: ask for a large timetable day by day.

## Checking clashes: trust a formula, not the AI

AI can confidently write "no clashes", but only a formula tells you for sure whether there is double booking. Ready rule: in the sheet, columns day (C), time (D), teacher (E), room (F), group (G). Put the clash flag in column H like this:

```
=COUNTIFS($C$2:$C$200;C2;$D$2:$D$200;D2;$E$2:$E$200;E2)>1
```

The formula returns TRUE if a teacher appears in two rows on the same day and time. Make the same formula for room (F) and group (G). In some locale settings the parts are separated by a comma rather than a semicolon. Use conditional formatting to colour TRUE rows red: anyone opening the sheet sees the clash.

Also check the total: the lesson hours a group is owed must equal the number of rows in the timetable. For staff schedules, check working-time and rest rules in the current official labour law text, and do not rely on an AI saying "this complies with the law".

## From Level Marketing's experience: an empty seat is money, in the timetable and in ads

A timetable is really a map of seats: every empty seat is lost income. For a learning centre this ties into advertising. Level Marketing is a marketing agency in Tashkent: we have worked for 3 years, on more than 200 projects, for more than 30 brands, and managed more than $700,000 of ad budgets in Meta accounts. In education we have more than 25 projects.

Averages across our ad accounts (lead-form ads, through November 2026): in education about $146,000 of spend, about 92,000 leads, an average cost per lead of $1.59.

| Indicator | Cost per lead |
|---|---|
| Tashkent | $1.27 |
| Regions | $2.13 |
| Language schools | usually $2–4 |

These are ad numbers, not sales. The rules that follow for whoever owns the timetable:

- **Count an empty seat in lead prices.** Illustrative example: a group has 12 seats, 9 taken, 3 free. If 1 in 6 leads enrols, filling 3 seats takes 18 leads: in Tashkent 18 × $1.27 ≈ $23, in a region 18 × $2.13 ≈ $38. An unfilled group in the timetable is exactly that sum.
- **A free first step makes a lead several times cheaper.** Keep a trial lesson or master class in the timetable as a separate "free" slot: if a client books it, the main group fills up.
- **Reply within 30 minutes.** The lead's timing must meet the timetable's: to answer a parent's "which days have seats?" at once, the schedule must be current.

Our experience with a flow of groups is in a public case: [Express School driving school case: from 40 to 300+ students a month](/en/blog/case-express-school-driving-school/). To review your ads and how fast your centre's groups fill, [leave a request for a free audit](/en/request/).

## Example 1: a learning centre, 6 groups, 3 teachers, 2 rooms (illustrative)

Illustrative example. Each group has 2 lessons a week (12 in total). Each room has 3 slots a day (17:00, 18:30, 20:00), 5 days a week.

| Calculation | Result |
|---|---|
| Capacity: 2 rooms × 5 days × 3 slots | 30 slots |
| Lessons needed: 6 groups × 2 | 12 lessons |
| Load | 12 / 30 = 40% |
| Per teacher | 12 / 3 = 4 lessons a week |

Capacity is enough, so the difficulty is in the constraints: say, two teachers are free only after 17:00. Their lessons then fall into the 17:00, 18:30 and 20:00 slots and the risk of clashes rises. Time (illustrative): a timetable and its fixes by hand take about 3 hours; an AI draft, a formula check and fixes take about 1 hour. The biggest saving comes when you rebuild after talking to the teachers.

## Example 2: a shift schedule for a cafe (illustrative)

Illustrative example: a cafe is open 7 days a week with 2 shifts a day (morning and evening), and each shift needs 2 staff. One employee works at most 5 shifts a week.

- Needed: 7 days × 2 shifts × 2 staff = 28 shifts a week.
- One employee: 5 shifts. 28 / 5 = 5.6, so at least 6 employees are needed.
- With 5 employees 25 shifts are covered and 3 shifts stay empty.

This calculation is shown by plain division, not by AI, so do it yourself before asking for a schedule: if there are not enough people, no prompt will "squeeze" a schedule out. For a small call centre, shifts are covered in [Setting up a small call center: telephony, CRM, shifts, budget](/en/blog/call-center-setup/).

## School timetables: why AI gives only a draft

A school timetable is the hardest kind: many classes, many subjects, shared teachers, a sports hall, a lab, two shifts. Large schools have special timetabling programs. AI can give a draft for a small school or a learning centre, but the school administration approves the final timetable and checks the workload against official requirements. Other teacher tasks are covered in [AI for Teachers: Lesson Plans, Tests and 7 Ready-Made Prompts](/en/blog/ai-for-teachers/) and [AI in an education centre: lessons, parents and leads](/en/blog/ai-for-education-centres/).

## Privacy

For a schedule, the names of teachers and staff are enough; phone numbers and personal data are not needed. Send codes such as "T1, T2, T3" to the chat and swap them for names in your own sheet. Do not upload lists of parents and pupils. Rules: [AI and data privacy: what never to paste and which plan to use](/en/blog/ai-data-privacy/).

## Questions and answers

### Can AI make a school timetable?

A draft, yes, for a small school or a group of classes. The final timetable must be checked for clashes and approved by the administration. For a large school a dedicated timetabling program is more convenient.

### How can AI help with a work schedule?

By distributing shifts, finding cover options and writing messages to staff. Whether you have enough staff, check yourself with simple arithmetic.

### Will AI find clashes in a timetable?

Sometimes, but not reliably: in a long table it makes mistakes. A formula like COUNTIFS is more reliable; ask the AI for ways to fix clashes.

### Which program should hold the schedule?

A spreadsheet (Excel or Google Sheets): it stays the source of truth, and AI only makes drafts and edits.

## Conclusion

AI quickly gives a draft timetable and message texts, a formula catches clashes, and the spreadsheet stays the source of truth. For a learning centre owner, filling groups matters most: Level Marketing will review your ads and enquiries in a free audit: [/en/request/](/en/request/).

## More on this topic

- [AI in an education centre: lessons, parents and leads](/en/blog/ai-for-education-centres/)
- [AI for Excel and Google Sheets: formulas, cleaning, pivots](/en/blog/ai-for-spreadsheets/)
- [Setting up a small call center: telephony, CRM, shifts, budget](/en/blog/call-center-setup/)
