---
title: How to segment a customer database with AI: 5 steps
description: How to segment a customer database with AI without exposing personal data: CRM columns to export, ready prompts, sample segments and how to verify them.
date: 2026-12-27
slug: how-to-segment-a-customer-database-with-ai
type: article
tags: CRM, artificial intelligence, segmentation, customer database
key: crm-dagi-mijozlarni-ai-yordamida-segmentlash
rubric: sotuv
cohort: biz3
---

To segment a customer database with AI, export a table without names or phone numbers, ask the model to propose group rules based on recency, frequency, spend and interest, then turn those rules into a spreadsheet formula and apply it to the whole base. The AI suggests and explains, while the spreadsheet does the counting.

## What data you need

You need a clean table with one customer per row. A person saved twice under two numbers will distort every group, so merge duplicates first and make dates and amounts consistent.

| Column | Sample | Purpose |
|---|---|---|
| client_id | M-0042 | send results back to the CRM |
| last_order | 2026-10-14 | how long they have been silent |
| orders | 3 | new or repeat |
| total_sum | 2,400,000 soums | value |
| interest | kids course | what to offer |
| source | Instagram | where they came from |
| refusal | too expensive | how to win them back |

Do not upload names, phones, addresses or ID data at all. Uzbekistan protects personal data under a [dedicated law](https://lex.uz/uz/docs/-4396419), and passing it to outside services has conditions; see [customer database and personal data](/en/blog/customer-database-personal-data-uzbekistan/). Check comment fields too, because names often hide there.

## How to segment with AI, step by step

The process has five steps, and the first run usually fits into a working day.

1. Export customers from the last 12–18 months.
2. Delete personal columns and keep an internal ID.
3. Give the AI a sample of 100–200 rows and the goal: who you will contact and with what.
4. Read the proposed rules and simplify them.
5. Turn the rules into a formula, label the whole base and write segment names back to the CRM.

There is no need to paste the entire base into a chat. A sample is enough to find rules, and a spreadsheet counts thousands of rows more reliably. For formula help, see [AI for Excel and Google Sheets](/en/blog/ai-for-spreadsheets/).

## Prompts you can copy

Replace the text in square brackets.

**Prompt 1, rules:** "You are a CRM analyst. Business: [what we sell]. Columns: client_id, last_order, orders, total_sum, interest. Propose 4–6 segments with numeric thresholds, a name and one offer for each. No customer may fall into two segments."

**Prompt 2, refusal reasons:** "Here are comments from the refusal column. Group them into no more than 5 reasons with 3 original examples each. Mark unclear ones as undetermined and do not guess."

**Prompt 3, formula:** "Convert these segment rules into one IFS formula for Google Sheets. Date is in column B, order count in C, amount in D. If the date is empty, return check."

**Prompt 4, message:** "Write a Telegram message under 300 characters for the [name] segment. Do not invent discounts or promises; use only this offer: [text]."

## Sample output

Illustrative example: a learning centre labels 1,200 customers.

| Segment | Rule | Customers | Action |
|---|---|---|---|
| Active | paid within 90 days | 260 | next level course |
| Repeat, gone quiet | 2+ payments, 90–270 days | 140 | personal call |
| One-time | 1 payment, 90–270 days | 480 | trial lesson invite |
| Said "expensive" | did not buy because of price | 190 | instalment option |
| Lost | over 270 days | 130 | one message, then archive |

If you prefer scoring, use [RFM analysis](/en/blog/rfm-analysis/). AI is most useful where formulas fail: free-text notes, refusal reasons and interests.

## From Level Marketing's experience: segments start at the lead source

Level Marketing is a marketing agency in Tashkent, three years old, with more than 200 projects and over $700,000 of ad budgets managed in Meta accounts.

Segment quality in a CRM depends on where and how a lead arrived. Across our ad accounts the average lead-form cost in education is $1.59: $1.27 in Tashkent and $2.13 in the regions. Our advice is to add "city" and "ad name" columns from day one, otherwise the model will blend two different audiences into one group.

Our own CRM has an AI assistant that checks the quality of sales calls and reminds the team about leads nobody has called. The practical lesson: before splitting the base, make sure every lead has at least a last contact date and outcome.

If you want to see how your ads and database connect, [request a free audit](/en/request/).

## How to verify the result

Check the labels by hand before sending anything. Open 10 customers from each segment and ask a salesperson whether each one really belongs there.

- Do segment counts add up to the total?
- Is any ID in two groups?
- Is a segment of 2–3% of the base worth its own message?
- Did the AI invent a reason that is not in the data?

Re-run the labelling monthly, since people move between groups. Record replies and purchases for every message, because that difference shows whether segmentation works.

## Questions and answers

### Can I upload the whole CRM to ChatGPT?

Not with personal data. An anonymised sample is enough, and the maths belongs in a spreadsheet.

### How many segments does a small business need?

Usually 4–6. A group with no distinct offer and no owner is unnecessary.

### What if I only have Excel?

A Google Sheet with one customer per row works. The field list is in [customer database segmentation](/en/blog/customer-database-segmentation/).

## The short version

AI speeds up labelling but does not replace clean data, a clear goal and manual checks. Start with your largest silent group and make it one specific offer. If the real problem is lead flow, start with a free audit.

## More on this topic

- [Customer database segmentation: CRM fields and 6 segments](/en/blog/customer-database-segmentation/)
- [RFM analysis in Google Sheets: scoring customers 1–5](/en/blog/rfm-analysis/)
- [Customer database and personal data in Uzbekistan: a guide](/en/blog/customer-database-personal-data-uzbekistan/)
