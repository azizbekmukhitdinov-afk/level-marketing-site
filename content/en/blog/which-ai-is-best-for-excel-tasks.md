---
title: Which AI is best for Excel tasks: a practical test
description: Claude, ChatGPT and Gemini for Excel work: where each runs, plans and limits, a test task with answers in Uzbek soums and a table to help you choose.
date: 2026-12-27
slug: which-ai-is-best-for-excel-tasks
type: article
tags: artificial intelligence, Excel, ChatGPT, Claude, Gemini
key: claude-chatgpt-va-gemini-dan-qaysi-biri-excelda-kuchli
rubric: biznes
cohort: biz3
---

Which AI is best for Excel tasks depends on where your file lives: Claude for Excel and ChatGPT for Excel run inside Excel itself, while Gemini is built into Google Sheets. There is no universal winner, so test your shortlist on your own workbook with a task whose correct answer you already know.

## Where each assistant works

The main difference is how each tool reaches your file, not how clever the model sounds. As of December 2026, the official help pages describe it like this.

| Criterion | Claude for Excel | ChatGPT for Excel | Gemini |
|---|---|---|---|
| Runs in | Excel on web, Windows, Mac | Excel and Google Sheets | Google Sheets |
| Plans | Pro, Max, Team, Enterprise | all, including Free and Go, with smaller limits there | an eligible Google Workspace or Google AI plan |
| .xlsx files | directly | directly | save as a Google Sheet first |
| Stated limit | no macros, VBA or data tables | VBA and macros may not be fully supported | works best with native Sheets files |

Sources: [Claude for Excel documentation](https://claude.com/docs/office-agents/excel), [ChatGPT for Excel help page](https://help.openai.com/en/articles/20001063), [Gemini in Sheets help](https://support.google.com/docs/answer/14218565). Prices and limits change, so check the official pricing page before you pay.

Claude for Excel does not run on the one-off Excel 2016 and 2019 licences, on iPad or on Android. If your office in Tashkent has older computers, check the Excel version first.

## Formulas, analysis and models

All three can write a simple formula; the gap shows on a large workbook with several sheets. Anthropic says Claude answers with cell-level references, changes inputs while keeping formula links intact and traces the cause of errors. OpenAI says ChatGPT answers questions about multi-tab files, cleans duplicates and broken formulas and runs scenarios. Google says Gemini creates formulas, charts, pivot tables, filters and conditional formatting.

A feature list does not prove which one is more accurate on your file. Only a test does. The basic techniques are covered in [AI for Excel and Google Sheets: formulas, cleaning, pivots](/en/blog/ai-for-spreadsheets/).

## From Level Marketing's experience: check every number

Level Marketing is a marketing agency in Tashkent, three years old, with more than 25 specialists. We have managed over $700,000 of advertising budgets in Meta ad accounts, so the cost of one wrong formula is a practical matter for us.

Our process ends with a report that compares the plan with the actual result, and the monthly report is presented in person at the client's office. That suggests a simple test for any sheet an assistant has built: could you explain out loud where each number comes from? If not, walk through the formulas cell by cell before your manager sees the file.

For an advertising sheet we recommend three controls: total spend matches the ad account, lead count is reconciled with the CRM, and the cost per lead in one row is recalculated by hand. If you want a second pair of eyes on your ad numbers, [book a free audit](/en/request/).

## Example: one task for three tools

Give all three the same file and the same request, then compare the answers with figures you worked out beforehand. This is an illustrative example.

| Channel | Spend, UZS | Leads | Sales | Revenue, UZS |
|---|---|---|---|---|
| Instagram | 4,000,000 | 160 | 16 | 19,200,000 |
| Google | 3,000,000 | 60 | 12 | 18,000,000 |
| Telegram | 1,000,000 | 20 | 1 | 1,200,000 |

A sample request:

> Add formula columns for cost per lead, cost per customer and revenue per soum spent. Add a total row. Protect the formulas against division by zero. Name the channel with the lowest cost per customer and show the formulas.

Correct answers: cost per lead 25,000, 50,000 and 50,000 soums; cost per customer 250,000, 250,000 and 1,000,000 soums; revenue per soum 4.8, 6 and 1.2. Totals: 8,000,000 soums, 240 leads, 29 sales, and an average cost per lead of about 33,333 soums. Note that Instagram and Google tie on cost per customer, so an answer naming a single winner is wrong.

Score four things: are the formulas live or are numbers typed in; is the total cost per lead an average of averages; did the tool notice the tie; did it show which cells it changed.

## How to choose for your situation

Decide by working environment.

- Your company lives in Google Sheets and already pays for Workspace: start with Gemini.
- Your files are .xlsx and you want to try without paying: test ChatGPT for Excel within its limit.
- You keep a large financial model with linked formulas and have a paid plan: add Claude to the test.
- You need a macro: ask for VBA code in a normal chat and run it on a copy.

For general work differences see [ChatGPT vs Claude: which to choose for work](/en/blog/chatgpt-vs-claude/).

## What not to upload

Do not send customer names and phone numbers, payroll lists, passport data or bank details along with the sheet. Before testing, delete those columns or replace them with "Customer 1", "Customer 2". Be careful with files from outside: Anthropic's documentation warns that hidden instructions inside a file can manipulate the add-in. Always work on a copy.

## Questions and answers

### Can I use AI in Excel for free?

The ChatGPT for Excel help page lists Free and Go among the plans, with limited usage. Claude for Excel needs a paid plan.

### Does Gemini work inside Excel?

Google's help page describes Gemini inside Google Sheets. You can open an Excel file and save it as a Google Sheet.

### Can I trust an AI-written formula?

Not without checking. Recalculate two or three rows by hand and add an empty or zero row to see what happens.

### Do column names matter in the request?

Yes. Use them exactly as they appear in the file and say what one row represents, for example one channel per month.

## Conclusion

There is no overall Excel champion: the file location, your plan and the difficulty of the task decide. Run the three-row test above and you will have your own answer in half an hour. If your advertising calculations need the same discipline, start with a free audit.

## More on this topic

- [Excel prompts: 22 ready-made prompts and a formula check](/en/blog/excel-prompts/)
- [Excel vs Google Sheets: which one for business](/en/blog/excel-vs-google-sheets/)
- [ChatGPT or Gemini: which AI should your business use?](/en/blog/chatgpt-or-gemini-for-business/)
