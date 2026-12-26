---
title: Content plan Excel template: columns and formulas
description: Content plan Excel template: ready columns, a filled week, drop-down lists and formulas, overdue highlighting and simple rules for keeping it alive.
date: 2026-12-26
slug: content-plan-excel-template
type: article
tags: content plan, Excel, template, social media
key: excelda-kontent-reja-shabloni
rubric: smm
cohort: biz2
---

A content plan Excel template is a sheet where each row is one post: date, platform, pillar, format, topic, opening line, owner, status and result. You can build it in 20 minutes, and drop-down lists plus a few formulas show the whole month at a glance.

## Columns in the template

The more columns you add, the sooner the sheet is abandoned. These are enough to start; the basics are covered in [what is a content plan](/en/blog/what-is-a-content-plan/).

| Column | What goes in | Type |
|---|---|---|
| A. Date | publishing day | date |
| B. Platform | Instagram, Telegram, TikTok | list |
| C. Pillar | useful, product, opinion, offer | list |
| D. Format | Reel, carousel, post, Stories | list |
| E. Topic | one specific idea | text |
| F. Opening line | first words of the video | text |
| G. Owner | name | list |
| H. Status | idea, in work, ready, published | list |
| I. Result | views, saves, leads | number |

## A filled week

Illustrative example for a furniture showroom:

| Date | Platform | Pillar | Format | Topic | Status |
|---|---|---|---|---|---|
| 04.01 | Instagram | useful | Reel | wardrobe for a narrow kitchen | ready |
| 05.01 | Telegram | offer | post | book a measurement | idea |
| 06.01 | Instagram | product | carousel | three facade types | in work |
| 08.01 | Instagram | opinion | Reel | installation at a client's home | idea |

## Building it step by step

1. Type the column names in row one and freeze that row from the View menu.
2. On a separate Lists sheet, enter platforms, pillars, formats, owners and statuses.
3. Link those lists to columns B, C, D, G and H with Data Validation.
4. Convert the range into a table so new rows keep the lists and formatting.
5. Add conditional formatting for status: ready in green, overdue in red.
6. Open a new sheet each month and keep the column order.

## From Level Marketing's experience: why a result column matters

Level Marketing is a marketing agency in Tashkent with more than 25 specialists, and we present the monthly report in person at the client's office. Our process has six steps, and at the strategy stage the plan is compared with the actual figures. That is why we advise recording not only what will be published but also what it delivered. We transcribed about 3,000 of our own ad videos and compared early retention and lead cost, so a separate cell for the opening line pays off: later you can see which opening worked. We produce Reels in 48 hours, and you can likewise set a ready date two days before publishing. To check your plan together, request a [free audit](/en/request/). Sort the sheet by those two columns at month end and the next decision is clear: what to repeat and what to stop.

## Useful formulas

Column letters match the table above. On some computers arguments are separated by semicolons instead of commas.

| Question | Formula |
|---|---|
| How many posts are ready? | `=COUNTIF(H:H,"ready")` |
| How many Reels are planned? | `=COUNTIF(D:D,"Reel")` |
| Ready Instagram posts | `=COUNTIFS(B:B,"Instagram",H:H,"ready")` |
| Total leads | `=SUM(I:I)` (only if the column holds leads) |
| Highlight overdue rows | `=AND($A2<TODAY(),$H2<>"published")` |

The last formula goes into a conditional formatting rule. Do not mix views, saves and leads in one cell; give each its own column.

## Excel or Google Sheets

For one person an Excel file is fine. When several people edit at once, an online sheet is better because copies do not multiply and changes are visible. See [AI for Excel and Google Sheets](/en/blog/ai-for-spreadsheets/) for help with formulas, and do not upload customer data to outside services.

## Three rules that keep the sheet alive

One person updates the status daily. Once a week, spend 30 minutes on overdue rows and either move the date or delete the idea. Keep at least two posts in reserve. For Telegram-specific pillars, use the [Telegram channel content plan template](/en/blog/telegram-channel-content-plan-template/). Add an Ideas tab too: customer questions, objections heard by salespeople and seasonal dates go there, so empty cells are never filled from scratch.

## Adapting the template to your business

Replace the pillars on the Lists tab and add only one column you really need.

| Business | Pillars | Extra column |
|---|---|---|
| Grocery shop | new item, price, recipe | in stock |
| Learning centre | lesson clip, teacher, questions | group start date |
| Services | before and after, process, tip | client consent |
| Manufacturing | workshop, quality check, order | technical approval |

Agree who edits which cells: the editor writes topics, the videographer updates status and the manager only ticks approval.

## Questions and answers

### How far ahead should I fill it in?

Topics for a month, texts and videos one or two weeks ahead. Detailed plans further out usually change.

### Do I need a tab for each platform?

No. A platform column with a filter is enough and shows how one idea adapts to several channels.

### When should I record results?

Seven days after publishing, so that every post is measured over the same period.

## Conclusion

A good template is simple: nine columns, a few lists and a weekly check. Use it for a month and then delete whatever nobody fills in.

## More on this topic

- [What is a content plan: columns, sample and steps](/en/blog/what-is-a-content-plan/)
- [Telegram channel content plan: rubrics and a monthly table](/en/blog/telegram-channel-content-plan-template/)
- [Content plan prompts: 20 ready-to-copy templates and checks](/en/blog/content-plan-prompts/)
