---
title: Critical Path Method Explained: Steps and Example
description: The critical path method finds the longest chain of dependent tasks and therefore the project deadline. Steps, float formula and a shop opening example.
date: 2026-12-27
slug: critical-path-method-explained
type: article
tags: critical path, project management, planning, scheduling
key: kritik-yol-usuli-loyihada
rubric: biznes
cohort: biz3
---

The critical path method is a way to find the longest chain of dependent tasks in a project; its length equals the shortest possible duration of the whole project. If a task on that path slips by one day, the finish date slips by one day too. Other tasks have some spare time.

Known as CPM, the method was developed in the 1950s to plan industrial and construction work.

## Key terms of the critical path method

You need a task list, a duration for each task, the dependencies between them and the float.

- **Dependency:** one task cannot start until another is done.
- **Early start and finish (ES, EF):** the soonest a task can begin and end.
- **Late start and finish (LS, LF):** the latest dates that do not delay the project.
- **Float:** LS − ES. Zero float means the task is critical.

## How to calculate the critical path

The calculation is a forward pass followed by a backward pass.

1. List the tasks and note what comes before each one.
2. Estimate durations in days.
3. Forward pass: ES is the largest EF of the predecessors; EF = ES + duration.
4. Backward pass: LF is the smallest LS of the successors; LS = LF − duration.
5. Connect the zero-float tasks. That chain is the critical path.

## Example: opening a small shop

The durations below are illustrative.

| Code | Task | Days | After | ES–EF | Float |
|---|---|---|---|---|---|
| A | Lease agreement | 5 | — | 0–5 | 0 |
| B | Renovation | 20 | A | 5–25 | 0 |
| C | Equipment order and delivery | 15 | A | 5–20 | 5 |
| D | Equipment installation | 4 | B, C | 25–29 | 0 |
| E | Stock purchase | 10 | A | 5–15 | 14 |
| F | Shelving the stock | 3 | D, E | 29–32 | 0 |
| G | Hiring and training | 18 | A | 5–23 | 9 |

The critical path is A → B → D → F: 5 + 20 + 4 + 3 = 32 days. Equipment can arrive five days late without moving the opening; renovation cannot be late at all.

## From Level Marketing's experience: the chain before a launch

Marketing has dependencies too: no script without a clear offer, no ad without a video. Level Marketing is a three-year-old agency in Tashkent, and our founder Aziz Mukhitdinov has worked in marketing for six years. We move in six steps: brief and point A, strategy, content, launch, optimisation, then a report and point B.

Our advice for anyone opening a location: put marketing into the main schedule with dates and dependencies, not as a single line called "ads". We produce Reels in 48 hours, but that clock cannot start while there is nowhere to film. So "interior ready" has to sit before the shoot, and script approval too.

Leave a few days before the opening date to test the ads, so answers to common questions are ready too.

To have your opening campaign plan checked, [request a free audit](/en/request/).

## How to shorten the critical path

Only critical tasks shorten a project. You can run work in parallel, add people or money, or cut scope. Suppose a second shift reduces renovation to 14 days, ending on day 19. Equipment, arriving on day 20, now becomes critical, installation starts on day 20 and the project takes 27 days.

The lesson: recalculate after every change, because the critical path can move to another chain.

## Critical path, PERT and Gantt chart

CPM uses one duration per task. PERT uses optimistic, most likely and pessimistic estimates: expected time = (O + 4M + P) / 6. A Gantt chart is not a calculation method but a way to draw the schedule on a timeline. Teams often compute the path first and then show it on a Gantt chart.

When requirements change quickly, [Agile](/en/blog/what-is-agile/) is more comfortable. For renovation, construction and openings with a clear order of work, CPM is useful. For the wider stages see [project management](/en/blog/what-is-project-management/).

## Common mistakes

- Waiting for a supplier, a permit or a payment is not listed as a task.
- One person is assigned to two tasks at once, so the plan works only on paper.
- Float is treated as free time and used up early.
- The plan is drawn once and never updated with actual dates.

## How to estimate task durations

The result is only as good as the estimates. Ask the person who will do the work and clarify what the figure includes. "Equipment delivery, 15 days" may cover the invoice, payment, dispatch and transport. Holidays and waiting for materials need their own lines.

Split large tasks such as "renovation" into wiring, finishing and lighting, so you can see which part holds up installation.

## Weekly tracking

Every Monday, record the planned finish, the current forecast and the float for each critical task. If renovation now ends on day 27 instead of day 25, the opening moves to day 34. Decide that same week whether to add a crew, shelve stock in one day or move the date, and tell whoever is preparing the opening campaign.

## Questions and answers

### Can a project have more than one critical path?

Yes. If two chains have the same length, both are critical and both need monitoring.

### Can I calculate the critical path in Excel?

Yes. Keep columns for duration, ES, EF, LS and LF and use MAX and MIN formulas. That is enough for a few dozen tasks.

### What does negative float mean?

The required date is earlier than the calculated one. Cut work, add resources or move the deadline.

## Conclusion

List the tasks, mark dependencies, run both passes and review the zero-float chain every week.

## More on this topic

- [What is project management: stages, methods, example](/en/blog/what-is-project-management/)
- [What is Agile? Values, principles and use in business](/en/blog/what-is-agile/)
- [What is Kanban: board, WIP limits and a filled example](/en/blog/what-is-kanban/)
