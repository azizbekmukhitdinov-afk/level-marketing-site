---
title: How to get ChatGPT to answer in a table you can use
description: How to get ChatGPT to answer in a table: name the columns, ready prompts, CSV for Excel and Google Sheets, long lists, number checks and data safety.
date: 2026-12-27
slug: how-to-get-chatgpt-to-answer-in-a-table
type: article
tags: ChatGPT, tables, prompts, Excel
key: chatgpt-javobini-kerakli-formatda-jadval-qilib-olish
rubric: biznes
cohort: biz3
---

How to get ChatGPT to answer in a table of the shape you need: name the columns and their order, say what goes in each cell and what to do when data is missing. If the table is going to Excel or Google Sheets, ask for CSV and check the numbers separately.

## Why "make a table" is not enough

Without details the model picks the columns itself, three one time and seven the next. Cells fill with long sentences and prices mix with words. A precise instruction gives the same shape each time and makes later work easy.

## Format types

| Format | When it helps | Sample request |
|---|---|---|
| Table in the chat | Reading, pasting into a document | "Give this as a table" |
| CSV | Excel, Sheets, CRM import | "CSV only, semicolon separator" |
| TSV | Pasting straight into cells | "Separate columns with tabs" |
| JSON | Passing to a program | "Return JSON with these keys" |

If decimals use a comma, a semicolon or tab works better as the separator.

## A base prompt

```
Turn the data below into a table.
Columns in this order: [1], [2], [3], [4].
Keep each cell short, no more than 6 words.
In the price column give only a number in so‘m, no spaces.
If data is missing write "none"; do not invent it.
Add no explanation outside the table.
Data: [text]
```

## Example (illustrative)

Input: "Aziza bought 2 chairs for 400 thousand. Bekzod asked about a sofa for 3 million 200 thousand, not paid yet. Sardor bought a table."

Request: "Columns: client, item, quantity, amount (so‘m), status."

| Client | Item | Quantity | Amount | Status |
|---|---|---|---|---|
| Aziza | Chair | 2 | 400000 | bought |
| Bekzod | Sofa | none | 3200000 | unpaid |
| Sardor | Table | none | none | bought |

Where quantity was not stated the model did not guess, which is why the "do not invent" rule matters.

## Moving it into Excel and Sheets

Ask for CSV, paste it and split into columns. If Uzbek or Cyrillic letters break, save the file as UTF-8. Set phone numbers and codes with a leading zero to text format. For formulas and cleaning see [AI for Excel and Google Sheets](/en/blog/ai-for-spreadsheets/).

## Long lists

Do not send hundreds of rows at once: the model may shorten the end or write "and so on". Split into blocks of 30–50 rows with identical columns. At the end compare the row count with the source.

## Follow-up requests

- "Sort by amount, largest first."
- "Flag repeated clients, do not delete them."
- "Add a column with the source sentence for each row."
- "Keep the columns and fix only the wrong cell."

## Tables an office needs often

Define the columns once for each job and keep them inside the prompt. This set is a good start.

| Task | Columns | Extra rule |
|---|---|---|
| Incoming enquiries | date, name, product, source, stage | Do not alter phone numbers |
| Meeting results | decision, owner, deadline | Unstated deadline is "none" |
| Suppliers | name, price, unit, delivery time | Do not mix units |
| Content plan | date, topic, format, owner | One row per day |
| Client objections | objection, count, reply option | Count only from the text |

Name each template and share it, so a new colleague uses a ready one. Before adding a column, say which decision you will take from it; with no answer you do not need it.

## When the reply stops halfway

If a long table breaks off, write "continue from the last row, do not repeat the header, same columns". After joining, check the numbering, since rows may repeat or vanish. A running number or source code in the first column helps.

## From Level Marketing's experience: same columns make comparison possible

Level Marketing is a marketing agency in Tashkent, three years old, with more than 200 projects and over 25 specialists including analytics. In strategy work we compare plan with actual and report monthly, and comparison only makes sense when the columns are the same each time. For instance, across our ad accounts the average lead cost is about 1.59 dollars in education and about 2.02 dollars in real estate; such figures sit side by side only because one formula and period produced them.

Our advice: agree a report template once and give the AI exactly those columns each time. A free audit shows where your numbers get lost: [send a request](/en/request/).

Review the template monthly: drop columns nobody opens and add to the prompt whatever people keep typing by hand, so the table serves decisions rather than paperwork.

## Checking the output

Check at least three things: row count, the total and five random rows against the original. Do calculations with spreadsheet formulas, since a language model can slip on large numbers. On invented data see [AI hallucinations](/en/blog/ai-hallucinations/).

## Data safety

Do not upload passports, cards or a full phone base. Replace names with "Client 1" and the table still works. Use the account and settings your company permits.

## When a program reads the table

If the result should flow into a bot or CRM automatically, a text table is unreliable. For API use OpenAI describes [Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs): replies follow your JSON schema, but refusals and incomplete replies must still be checked by your program.

## Common mistakes

Not naming columns; asking for analysis and a table in one request; allowing comments inside cells; letting numbers be rounded; not keeping the source.

## Questions and answers

### What if the table comes out crooked?
Ask for the same number of columns in every row with no extra text, or switch to CSV.

### Can I upload a file and get a table?
Uploading depends on your plan, so check your account and compare the result with the source.

### Does this work in other tools?
Yes, exact columns and rules help with other assistants too.

## The bottom line

Name the columns, the order, the rule for empty cells and the format, and results become stable. For help with reports and leads, [book a free audit](/en/request/).

## More on this topic

- [AI for Excel and Google Sheets: formulas, cleaning, pivots](/en/blog/ai-for-spreadsheets/)
- [ChatGPT prompts: a formula and 40 copy-paste prompts](/en/blog/chatgpt-prompts/)
- [AI hallucinations: why AI invents facts and how to check them](/en/blog/ai-hallucinations/)
