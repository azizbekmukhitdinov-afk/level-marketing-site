---
title: AI for data analysis: cleaning, pivots and checking the maths
description: AI for data analysis in a small company: clean a table, ask pivot questions in plain words, draw charts, check the AI's arithmetic, Excel versus chat upload, privacy.
date: 2026-12-11
slug: ai-for-data-analysis
type: article
tags: ai for data analysis, ai for analysts, excel, pivot table, checking calculations
key: analitik-uchun-suniy-intellekt
rubric: biznes
---

AI for data analysis helps you clean a table, turn a plain-language question into a pivot and draw a chart. But it makes mistakes in arithmetic: always check totals and averages yourself. And if the table holds customer data, remove it before uploading anything.

## What AI can and cannot do for an analyst

In a small company the analyst is often not a separate job but a marketer, a head of sales or the owner. For that person AI works as a second pair of hands.

| Task | How much AI helps | What a human checks |
|---|---|---|
| Cleaning a table (duplicates, empty cells, inconsistent spellings) | Very well | That nothing disappeared (row count) |
| Question → pivot table | Well | Filters and period |
| Writing formulas | Well | Test by hand on 1–2 rows |
| Choosing and drawing a chart | Moderately | Axes, units, starting point |
| Finding causes ("why did it drop") | Hypotheses only | Confirmation with other data |
| Exact calculation (total, average, percent) | May be wrong | Always recalculate |

The key point: AI is a language model, not a calculator. When it uploads a table and calculates with code, accuracy is better; in a plain text answer the number may be "invented".

## AI for data analysis in Excel: inside the sheet or upload to a chat

There are two routes, and the risks differ.

| Route | Convenience | Risk | When we pick it |
|---|---|---|---|
| AI inside Excel / Google Sheets | Data stays put, formula is visible | Plan and language limits | A recurring report, team work |
| Upload the table to a chat | Fast, chart and analysis in one place | Data goes to an outside service | One-off analysis of a cleaned table |
| Give the chat only headers and 5 sample rows, get a formula back | Safest | You apply the formula yourself | When the data is confidential |

On the assistant inside Excel, see [Copilot in Excel: which plan, languages and 3 business tasks](/en/blog/copilot-in-excel-for-business/); on formulas and pivots, [AI for Excel and Google Sheets: formulas, cleaning, pivots](/en/blog/ai-for-spreadsheets/). For Excel and CSV analysis by chat there is a dedicated service: [Julius AI: analysing Excel and CSV by chat, price and privacy](/en/blog/julius-ai-for-business/).

## Cleaning a table with AI: a ready prompt

Cleaning is where AI is most reliable. One rule: keep the original file and ask the AI for a list of changes.

**Prompt 1: cleaning**

> Below are the table headers and 10 rows. Columns: [list]. Problems: dates in different formats, phone numbers written differently, the city is sometimes "Tashkent", sometimes "Toshkent". Give me: 1) a cleaning rule for each column, 2) an Excel/Google Sheets formula, 3) a way to count how many rows were changed. Do not invent data.

Check: is the row count the same before and after? How many empty cells are in the phone column? Write both numbers side by side.

## Pivot questions in plain words

A pivot table groups data by rows and columns. The hard part is setting it up. With AI you ask the question in an ordinary sentence.

**Prompt 2: the question**

> Table: ad spend and leads by channel (columns: channel, spend in soums, leads, deals). Question: what does one lead and one deal cost per channel? Give the result as a table and write the calculation formula.

The request "write the formula" matters: once you have the formula, you apply it yourself and compare the result.

## Checking the AI's arithmetic: an illustrative example

Illustrative example. One month of advertising across three channels:

| Channel | Spend (soums) | Leads | Deals | Cost per lead | Cost per deal |
|---|---|---|---|---|---|
| Instagram | 6,000,000 | 120 | 12 | 50,000 | 500,000 |
| Telegram | 3,000,000 | 40 | 2 | 75,000 | 1,500,000 |
| Google | 4,500,000 | 90 | 9 | 50,000 | 500,000 |
| Total | 13,500,000 | 250 | 23 | 54,000 | about 587,000 |

A typical AI mistake: asked for the "average cost per lead", it adds the three costs and divides by 3: (50,000 + 75,000 + 50,000) / 3 = 58,333 soums. The right way is total spend divided by total leads: 13,500,000 / 250 = 54,000 soums. The gap is 4,333 soums, about 8%. On a large budget that becomes real money.

Four rules of checking:

1. **Add the column yourself.** Sum the spend column and compare it with the AI's "total".
2. **Compute averages as a ratio, not an average of averages.** Total over total.
3. **Reverse check.** 54,000 × 250 = 13,500,000: does it close?
4. **Recalculate one row by hand.** Instagram: 6,000,000 / 120 = 50,000.

Next comes the question of causes: why is Telegram expensive? AI may write "wrong audience". That is a hypothesis, not a fact. Test it against real calls and sales data. More on this chain: [End-to-end analytics: linking ad, lead, deal and payment](/en/blog/end-to-end-analytics/).

## From Level Marketing's experience: what hides inside one average

Level Marketing is a marketing agency in Tashkent: 3 years of work, more than 25 specialists (targeting, SMM, video, analytics), more than 200 projects and over $700,000 of ad budgets managed in Meta. Analysis is our daily work, so we know that behind one "average" there are often things that cannot be compared.

Across our ad accounts, the average cost per lead (Meta lead-form ads, up to November 2026), calculated as total spend over total leads:

| Niche | Spend | Leads | Average cost per lead |
|---|---|---|---|
| Education | ≈ $146,000 | ≈ 92,000 | $1.59 |
| Clinics and medicine | ≈ $65,000 | ≈ 132,000 | $0.49 |
| Electronics and tool stores | ≈ $12,000 | ≈ 30,000 | $0.39 |
| Furniture and interiors | ≈ $20,000 | ≈ 4,600 | $4.39 |

These are ad numbers, not sales. Practical rules that follow:

- Do not mix niches into one average. Furniture and electronics together give a number that suits neither.
- Split by geography. In our accounts a Tashkent-only audience is more expensive than the whole country in many niches: courses $1.58 against $0.55, a tool store $0.68 against $0.45. Medicine is the exception.
- Look at the next stage, not at the cost per lead. That is why a CRM matters: the AI assistant in ours checks the quality of sales calls and reminds the team about leads with no call.

We also transcribed about 3,000 of our own ad videos and compared hook rate, hold rate and cost per lead. The same rule applied there: AI lays out the text and helps with counting, and the conclusion is drawn by a person who checked the numbers by hand. You can see our electronics work here: [iComfort case: Instagram and paid ads for an electronics store](/en/blog/case-icomfort/). If you want to see where an average hides an error in your own tables, [leave a request for a free audit](/en/request/).

## What data never to upload to AI

A table easily ends up holding phone numbers, names, payment amounts and staff salaries. Rules:

- Delete the name and phone columns or replace them with a code (customer #001).
- Never upload contracts, passports or card details.
- Before uploading, read the plan's terms on training with your data. Details: [AI and data privacy: what never to paste and which plan to use](/en/blog/ai-data-privacy/).
- The company needs a written rule: [A company AI policy: a one-page template and rules](/en/blog/company-ai-policy/).

## Free AI for data analysis: the limits

Many chat assistants and spreadsheet services have a free plan. Usual limits: uploads per day, file size, access to the advanced calculation mode. Exact limits change quickly, so check the official page. A practical route: try the free plan with a cleaned table under 5,000 rows. On a large table the chance of error also grows.

## A two-week start plan

1. **Days 1–3.** Pick one table (for example, leads). Keep the original and clean it with Prompt 1, matching the row count.
2. **Days 4–7.** Ask three questions in plain words: cost per lead, cost per deal, a channel comparison. Check each answer with the four rules.
3. **Days 8–10.** Build one chart and check the axes.
4. **Days 11–14.** Build a weekly report template: take 5–6 metrics from [Business owner dashboard: 15 metrics on one page](/en/blog/business-owner-dashboard/).

## Questions and answers

### Can AI analyse data in Excel?

Yes, it helps with cleaning, formulas and pivots. Check exact calculations by hand.

### Is there a free AI for data analysis?

Many services have a free plan, but file size and daily limits are restricted. Read the terms on the official page.

### Will AI replace the analyst?

No. It speeds up work with tables and charts, but a person asks the questions, finds the causes and decides.

### What should a business analyst learn first?

Pivot tables, computing averages as ratios and the stages in the CRM. After that AI becomes a strong assistant.

## Conclusion

AI saves time in analysis: cleaning, pivots, charts. But its arithmetic cannot be trusted: check totals and averages yourself, and hide confidential data. If you want to go through your own tables and reports together, ask Level Marketing for a free audit.

## More on this topic

- [AI for Excel and Google Sheets: formulas, cleaning, pivots](/en/blog/ai-for-spreadsheets/)
- [Julius AI: analysing Excel and CSV by chat, price and privacy](/en/blog/julius-ai-for-business/)
- [Marketing dashboard: a one-page panel for business owners](/en/blog/marketing-dashboard/)
