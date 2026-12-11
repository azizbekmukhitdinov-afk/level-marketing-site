---
title: AI for business reports: a weekly owner report template
description: AI for business reports: turn a table into a weekly owner report with a ready template, 6 prompts, a worked example in soums and one rule for checking numbers.
date: 2026-12-11
slug: ai-for-reports
type: article
tags: reports, AI, weekly report, prompts, business
key: hisobot-uchun-suniy-intellekt
rubric: biznes
---

AI for reports is a chat assistant that turns finished numbers from a table into readable text. It briefly explains what changed this week and why, and suggests conclusions and next steps. But the table must calculate and verify the numbers: AI makes arithmetic mistakes.

## What AI can do in reports

AI is strong in two parts of a report: the text and the commentary. The numbers must come from the source. The split by task:

| Task | Tool type | What a human checks |
|---|---|---|
| Weekly text from a table | Chat assistant | Every number in the text matches the table |
| Suggest a reason for a change | Chat assistant | Whether the reason is real or a guess |
| Formulas and pivots | AI in a spreadsheet or chat | Result matches 2–3 rows calculated by hand |
| Choose and describe a chart | Spreadsheet or Looker Studio | Axes and dates are right |
| Summary from a call recording | Transcription + chat | Quotes and names are correct |
| Text for a client | Chat assistant | Promises, prices, tone |

For details on working with AI in spreadsheets, see [AI for Excel and Google Sheets: formulas, cleaning, pivots](/en/blog/ai-for-spreadsheets/).

## The main rule: the table calculates, AI comments

Large language models predict text; they are not calculators. When adding a long column or working out percentages they can confidently give a wrong answer. So the order is:

1. Calculate every metric (spend, leads, sales, average check, conversion) in the table with formulas.
2. Give AI only the finished results.
3. In the prompt write: "do not calculate new numbers; use only the data".
4. Compare every number in the finished text with a cell in the table.

For the typical traps in the numbers themselves, see [12 marketing reporting mistakes that lead to bad decisions](/en/blog/marketing-reporting-mistakes/).

## A weekly report template (for the owner)

An owner should read the report in 2 minutes. The structure:

- **One-sentence conclusion:** how the week went, the main change.
- **Key numbers table:** spend, leads, cost per lead, sales, revenue, difference from last week.
- **What changed and why:** 2–3 points, each with a reason or "reason unknown".
- **Problem:** the single biggest risk.
- **Next week:** 3 concrete steps, who and by when.

To pick the metrics, see [Business owner dashboard: 15 metrics on one page](/en/blog/business-owner-dashboard/) and [Sales reports: daily, weekly and monthly templates](/en/blog/sales-reports/).

## Worked example: from table to report (illustrative example)

Illustrative example: an online shop, two weeks of numbers.

| Metric | Last week | This week | Change |
|---|---|---|---|
| Ad spend | 5,500,000 soums | 6,000,000 soums | +9.1 % |
| Leads | 100 | 120 | +20 % |
| Cost per lead | 55,000 soums | 50,000 soums | −9.1 % |
| Sales | 11 | 14 | +27.3 % |
| Lead → sale | 11.0 % | 11.7 % | +0.7 pts |
| Average check | 4,000,000 soums | 4,000,000 soums | 0 |
| Revenue | 44 million soums | 56 million soums | +27.3 % |

The table itself calculates these (cost per lead = spend / leads; conversion = sales / leads). Then AI gets this prompt:

"You are a business analyst. Below is a table, the source of a weekly owner report. Write a report in 5 parts: a one-sentence conclusion, the 2 main changes, 1 risk, 3 steps for next week. Do not calculate new numbers; use only the table. If the reason is not visible in the table, write 'reason unknown, needs checking'. Table: [table]"

A good answer's conclusion reads: "spend rose 9.1 %, but cost per lead fell 9.1 %, leads grew 20 % and sales went from 11 to 14". Your check: does 120 × 11.7 % ≈ 14 hold, and is the cost per lead logical at that spend.

## 6 prompts for reports

Variables are in [brackets]. Basics: [How to write prompts: role, context, task and format](/en/blog/how-to-write-prompts/).

**1. Weekly report text.** The prompt from the example above.

**2. Compare two periods.**
"Here are the numbers for two months: [table]. Name the 3 biggest differences and, for each, say what other data is needed to tell whether the change is real or random."

**3. Comment on an ad report.**
"Using these ad numbers (spend, impressions, clicks, leads) write a 120-word explanation for the client. Plain language, no jargon. No guarantees or promises. Numbers: [table]"

**4. Find anomalies.**
"Find sharp jumps and drops in the table. List only what you find and how to verify it; do not invent reasons."

**5. The owner's questions.**
"What 5 questions will the owner ask after reading my report? For each, say whether the report answers it."

**6. Next week's plan.**
"This week's conclusion: [text]. Write 3 concrete steps: who, what, by when. The steps must follow from the problems in the conclusion."

For ad numbers there is a separate article: [Analysing ad reports with AI: anomalies, CPL and decisions](/en/blog/ai-ad-report-analysis/). Which numbers belong in such a report is covered in [What an advertising report should include](/en/blog/what-an-ad-report-should-include/).

## From Level Marketing's experience: a report is a presentation, not a file

We are a marketing agency in Tashkent: 3 years of work, more than 25 specialists, 30+ brands and more than $600,000 of ad budgets managed. Reports are our daily work, so we know that a report works not when it is sent, but when it is read and a decision follows.

That is why we present the monthly report to the client in person, in their office. Our process has six steps: brief and point A, strategy (plan vs actual), content, launch, optimisation, report and point B. The report comes last but returns to the number from step one: if point A was never written down, you cannot calculate how close you got to point B. Whether you add AI to reporting or not, the rule stays the same: fix the starting number first.

Second, our specialists' bonus depends on whether the client renews. So a report must not say "impressions grew"; it must carry the result that matters to the client. AI helps with wording, but only the owner knows which number matters.

Third, the AI assistant in our own CRM checks call quality and reminds the team about leads nobody called. The principle is the same: the machine scans rows, a person decides.

If you want a specialist to look at your report with fresh eyes, [request a free audit](/en/request/).

## Charts and tables

AI does not draw a chart; the spreadsheet does. AI's job is to pick a suitable type and write the caption.

| Question | Chart | What a human checks |
|---|---|---|
| Change over time | Line | Dates and where the axis starts |
| Compare channels | Bar | One unit of measure |
| Funnel stages | Horizontal bars | Order of stages |
| Shares | Pie (fewer than 5 slices) | Total equals 100 % |

If you need a permanent panel, the step-by-step build is in [Looker Studio report for business owners: step-by-step build](/en/blog/looker-studio-report-template/).

## What not to hand to AI in reports

- **Final prices and discount decisions:** AI gives an opinion; you set the price.
- **Staff personal data and salaries:** do not upload such a table to a free chat. See [AI and data privacy: what never to paste and which plan to use](/en/blog/ai-data-privacy/).
- **Tax and legal reporting:** verify with an accountant or an official source.
- **Reasons presented as fact:** if a reason is not visible in the table, AI invents one and presents it as established.

## A 2-week start plan

**Week 1.** Tidy your weekly table: every metric in one place, with formulas. Enter 2–3 old reports and check the numbers by hand. Try the first prompt and compare the result with your own report.

**Week 2.** Write the report with AI and compare each number with the table. Use prompt No. 5 (the owner's questions) to find gaps. Lock the template onto one page and fill it in every Monday in 15 minutes.

Measure the result: did preparation time shrink, and did any number errors remain?

## Questions and answers

### What is AI good for when creating reports?

Text and commentary: a weekly conclusion from a table, an explanation for a client, a list of questions and next steps. It is not suitable for calculations or for collecting source data.

### Does AI make mistakes when generating reports?

Yes, especially in arithmetic and when guessing reasons. That is why the table calculates, AI only comments on the finished numbers, and you compare every number with its cell.

### Is there free AI for reports?

For ordinary text and a small table, the free plan of many chat assistants is enough. Large files and limits depend on the plan, and terms change: check the official site.

### Should I tell a client that AI wrote the report?

That depends on your own rule, but responsibility stays with you: the client holds you, not AI, accountable for the numbers. For a company-wide rule use [A company AI policy: a one-page template and rules](/en/blog/company-ai-policy/).

## Conclusion

AI for reports is a writer that saves time, not an accountant. Let the table calculate, AI comment and a person check. If you want to build a reporting system from scratch or refresh it, use Level Marketing's free audit.

## More on this topic

- [What an advertising report should include](/en/blog/what-an-ad-report-should-include/)
- [Sales reports: daily, weekly and monthly templates](/en/blog/sales-reports/)
- [Analysing ad reports with AI: anomalies, CPL and decisions](/en/blog/ai-ad-report-analysis/)
