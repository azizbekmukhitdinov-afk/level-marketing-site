---
title: Excel prompts: 22 ready-made prompts and a formula check
description: Excel prompts for Excel and Google Sheets: 22 ready prompts for XLOOKUP, SUMIFS, data cleaning, pivots, ad reports (CPL, CPA), pay and KPI sheets, Apps Script, errors.
date: 2026-12-11
slug: excel-prompts
type: article
tags: excel prompts, google sheets, formulas, AI for spreadsheets, reporting
key: excel-uchun-promptlar
rubric: biznes
---

Excel prompts are ready-made instructions for a chat assistant (ChatGPT, Gemini, Claude and others): you describe the structure of your table and the result you want, and it writes a formula, cleaning steps or a report template. One rule matters most: AI writes the formula, and you check it by hand on 3–5 rows.

## AI for Excel: how to describe your table to the model

A chat assistant cannot see your spreadsheet unless you describe it. So every prompt needs four things: the **program** (Excel or Google Sheets), the **columns** (letter and name), a **sample row** and the **expected result**. Do not paste real customer names or phone numbers; use an invented sample.

| Prompt part | What to write | Example |
|---|---|---|
| Program | Excel or Sheets, version | Google Sheets |
| Columns | Letter, name, type | A — date, B — manager, C — amount (UZS) |
| Sample | 2–3 invented rows | 05.12.2026; Ali; 1,200,000 |
| Result | What should come out | F2 shows Ali's December total |
| Format | Formula only or steps | Formula plus a one-sentence explanation |

General prompt-writing rules: [how to write prompts](/en/blog/how-to-write-prompts/). For the wider picture of AI in spreadsheets, see [AI for Excel and Google Sheets](/en/blog/ai-for-spreadsheets/); for Microsoft's built-in assistant, see [Copilot in Excel](/en/blog/copilot-in-excel-for-business/).

## What never goes into the chat with your table

Before sending a table, remove personal data: surnames, phone numbers, card numbers, passports, payroll lists. Three invented rows are enough for a formula. If you want the whole table analysed, replace names with "Customer 1, Customer 2". Plans and settings: [AI and data privacy](/en/blog/ai-data-privacy/).

## Formula prompts (VLOOKUP, XLOOKUP, SUMIFS)

Replace the words in brackets with your own. Each prompt ends with what a human checks.

- **1. Lookup formula.** *"In Google Sheets, column A holds a product code and B a price ([sample row]). Write an XLOOKUP that pulls the price by code from another sheet. If the code is not found, show 'missing'."* Check: find 2–3 codes by hand. XLOOKUP works in newer versions of Excel and in Sheets ([Microsoft](https://support.microsoft.com/en-us/office/xlookup-function-b7fd680e-6d10-43e6-84f9-88eae8bf5929), [Google](https://support.google.com/docs/answer/12405947)); for older Excel ask for VLOOKUP.
- **2. VLOOKUP to XLOOKUP.** *"Here is my formula: [formula]. Rewrite it as XLOOKUP and explain the difference in 2 sentences."* Check: the result matches the old one.
- **3. Conditional sum.** *"C is the amount, B the manager, A the date. Write a SUMIFS for manager [name] in [month]. Put the date limits in separate cells."* Check: add 3–4 rows by hand.
- **4. Several conditions.** *"Use COUNTIFS to count sales by [product type] and [branch]. Columns: [description]."*
- **5. Growth percentage.** *"Revenue for this month is in B2, last month in C2. Write a growth-percentage formula. If last month is 0, leave the cell empty instead of showing an error."*

## Prompts for cleaning data

This group saves the most time: you could write the formula yourself, but tidying 500 rows with AI takes about 10 minutes.

- **6. Extra spaces and letter case.** *"Column A has names with extra spaces and mixed case. Write a formula with TRIM and PROPER, output in column B."*
- **7. One phone format.** *"Column A has phones written differently: 90 123 45 67, +998901234567, 8-90-123-45-67. Convert all to +998XXXXXXXXX. Sample on invented numbers."* Check: eyeball 10 rows and flag rows of the wrong length separately.
- **8. Find duplicates.** *"Write a formula or conditional-formatting rule that marks duplicate rows by [column]. Keep the first, mark the rest."* Check: copy the sheet before deleting anything.
- **9. Split text into columns.** *"Column A has text like 'Ali Valiev, Tashkent, 3 items'. Write a formula that splits it into name, city and quantity."*

## Pivot table prompts

- **10. How to build the pivot.** *"My table has columns: [list]. The question I want answered: [for example, which manager sold most in which month]. What goes into rows, columns and values? Show the steps and the buttons to press."*
- **11. Read the result.** *"Here is the pivot result: [numbers without names]. Write 3 conclusions and 2 things that look suspicious. Do not invent causes; rely only on the numbers."* Check: compare the conclusions with the source table.

## From Level Marketing's experience: what a number in a table really means

Level Marketing is a marketing agency in Tashkent: 3 years old, 25+ specialists, more than 200 projects and over $700,000 of ad budgets managed in Meta ad accounts. The second step of our process is strategy, that is plan versus actual, and we present the monthly report in person in the client's office.

Three pieces of advice from that practice. First, open a table with a question, not with numbers. Across our ad accounts, the average lead cost is about $1.59 in education, $0.39 in electronics and tools stores and $4.39 in furniture and interior. The same formula works in all three niches, but a "good" lead cost is different in each, so put the niche benchmark in a separate column of your report. These are ad numbers, not sales.

Second, we transcribed about 3,000 of our own ad videos and compared hook rate, hold rate and lead cost. If you build a similar table, AI can write the formula, but decide yourself what each column measures. Third, our own CRM has an AI assistant that checks the quality of sales calls and reminds the team about leads with no call. The advice is the same: let AI speed up calculation and checking, and keep the decision with a person. One more thing: before a report meeting, check the "actual" column by hand in at least three rows, because a formula error shows up when you compare with the source data.

| Niche | Average lead cost (ads) |
|---|---|
| Electronics and tools stores | $0.39 |
| Education | $1.59 |
| Furniture and interior | $4.39 |

If you want to see what your report does not show, [request a free audit](/en/request/). Reading an ad report with AI: [analysing ad reports with AI](/en/blog/ai-ad-report-analysis/).

## Prompts for an ad report: CPL and CPA

CPL is the cost of one lead, CPA the cost of one action (for example a sale). How they are calculated: [what is CPA](/en/blog/what-is-cpa/) and [cost per lead (CPL)](/en/blog/cost-per-lead-cpl-how-to-lower/).

- **12. A CPL column.** *"In the ad table, B is spend (UZS), C is number of leads, D is the campaign name. Write the CPL formula for column E; if leads are 0, show '—'."*
- **13. CPA and lead-to-sale rate.** *"I have leads (C), sales (D) and spend (B). Write formulas for the lead-to-sale rate and the cost per sale (CPA)."*
- **14. Weekly report sheet.** *"Suggest a Google Sheets structure for an ad report: sheet names, columns, where the totals sit. Spend, impressions, clicks, leads, CPL, change against last week."*
- **15. Plan versus actual.** *"Plan is in F, actual in G. Write a 'completion, %' column and a conditional-formatting rule that turns the cell red below 90%."*
- **16. Anomaly search.** *"Here is CPL by week for the month: [numbers]. Find the campaign with the sharpest change and write 3 questions to check. Do not invent a cause."*

## Pay and KPI sheet prompts

KPI formula and examples: [how to calculate KPI](/en/blog/how-to-calculate-kpi/). Do not give AI real employee names; write "Employee 1, 2".

- **17. Salary plus bonus.** *"Base salary in B, plan in C, actual sales in D. Bonus: above 100% of plan, 3% of sales; 80–100%, 1.5%; below 80%, 0. Write the bonus and total pay formulas."* Check: calculate 3 employees by hand. You set the percentages, not AI.
- **18. KPI score.** *"5 indicators, each with a weight [%], with plan and actual columns. Suggest a formula for the final KPI score (0–100) and the table layout."*

## Macros and Apps Script drafts

- **19. Script for Google Sheets.** *"Write a Google Apps Script that every Monday at 9:00 emails [email] the last 7 days' total from the 'Report' sheet. Comment every line."* Official documentation: [Apps Script](https://developers.google.com/apps-script). Check: run it first on your own copy with an empty sheet.
- **20. Excel macro.** *"Write a VBA macro: on the 'Sales' sheet, rows with an overdue date turn yellow."* Check: run macros only on a copy, and do not trust macros in files downloaded from the internet.

## Prompts for finding errors

- **21. Explain the error.** *"Formula: [formula]. The cell shows #N/A (or #VALUE!, #REF!). Give 3 likely causes and how to check each. My columns: [description]."*
- **22. Formula audit.** *"Here are the main formulas of the sheet: [formulas]. Look for logic errors, shifted ranges and hard-typed numbers. Give each finding with its cell address."*

## Task, tool type and what a human still checks

| Task | Tool type | What a human checks |
|---|---|---|
| Write a formula | Chat assistant | Recalculate 3–5 rows by hand |
| Clean data | Chat assistant | 10 rows on a copy of the sheet |
| Explain a pivot | Chat assistant | Compare the conclusion with the source |
| Ad report | Chat plus spreadsheet | Source and period of CPL |
| Pay and KPI | Chat assistant | Percentages, conditions, final sum |
| Script and macro | Chat assistant | Run on a copy only |

## Worked example: an ad report in 12 minutes instead of 40

Illustrative example, not a real result. An owner collects a weekly Meta ad export for 5 campaigns: spend UZS 4,800,000, 120 leads, 18 sales.

By hand: columns, CPL, CPA and a comparison with last week take about 40 minutes. With prompts 12–16: you build the structure once (30 minutes), then each week you paste the export, the formulas are ready, and you only check the numbers: 12 minutes.

The arithmetic: CPL = 4,800,000 ÷ 120 = **UZS 40,000**. Lead-to-sale rate = 18 ÷ 120 = **15%**. CPA = 4,800,000 ÷ 18 = **UZS 266,667**. Check these once on a calculator against the AI's answer: one wrong column spoils every decision. Over 48 weeks the saving is 48 × 28 minutes, about 22 hours a year.

## What not to give AI

- Personal data of customers and staff: name, phone, card, salary.
- Final prices and discount size: AI writes the formula, you set the percentage.
- Tax and accounting records: only an accountant confirms the figure.
- Unchecked macros: they can break a file or delete data.

AI can write a wrong formula with full confidence; the reasons are in [AI hallucinations](/en/blog/ai-hallucinations/).

## A 5-day start plan

| Day | What to do |
|---|---|
| 1 | Try prompts 1–5 on 3 invented rows |
| 2 | Clean your most-used table (6–9) |
| 3 | Write a pivot question and check the result (10–11) |
| 4 | Build an ad or sales report template (12–16) |
| 5 | Audit your formulas (22) and write a checklist |

## Questions and answers

### Which AI is best for Excel?

There is no single best one: any modern chat assistant handles formulas and explanations. When choosing, look at plan, language and data privacy: [ChatGPT or Gemini](/en/blog/chatgpt-or-gemini-for-business/). You still check the result by hand.

### Is there an AI function inside Sheets?

Google's Sheets help says Gemini features inside a spreadsheet depend on your plan. Read the current terms on the official page. Such functions suit text columns; for calculations a plain formula is more reliable.

### Can AI analyse my whole table?

Uploading a large table to a chat in full is risky and imprecise. Shorten it, remove personal data and ask a question. Leave the calculation to formulas.

### What if the formula gives a wrong result?

Send the error message, the formula and 2–3 sample rows to the chat (prompt 21). If it is still wrong, split the formula into steps and look at the intermediate result in a separate cell.

## Conclusion

The best Excel prompt is the one that describes the table precisely: program, columns, sample row, expected result. AI writes, you check 3–5 rows by hand and keep personal data out of the chat. The biggest time savings come in ad reports, KPI and pay sheets. If you would like to go through what your report numbers really say, request Level Marketing's free audit.

## More on this topic

- [AI for Excel and Google Sheets: formulas, cleaning, pivots](/en/blog/ai-for-spreadsheets/)
- [Copilot in Excel: which plan, languages and 3 business tasks](/en/blog/copilot-in-excel-for-business/)
- [Google Sheets for marketers: 6 tools around one leads table](/en/blog/google-sheets-for-marketers/)
