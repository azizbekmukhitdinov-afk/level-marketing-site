---
title: AI prompts for analysts: 20 templates and checking the numbers
description: AI prompts for business and marketing analysts: data cleaning, hypotheses, SQL and formulas, chart choice, insights and report summaries. 20 templates and number checks.
date: 2026-12-11
slug: ai-prompts-for-analysts
type: article
tags: prompts for analysts, business analyst prompts, SQL prompts, ChatGPT for data analysis, marketing analytics
key: analitik-uchun-promptlar
rubric: biznes
---

AI prompts for analysts are ready-made instructions that a business or marketing analyst gives a chat assistant: a data cleaning plan, a list of hypotheses, a draft of SQL or a formula, a chart choice, a worded insight. Below are 20 templates. The core rule: AI supplies drafts and ideas, while the spreadsheet or query calculates the number and you check it.

## How to build a prompt for analytics

Analytics needs more precision than text tasks, because a mistake travels into a number. The general basics are in [how to write prompts](/en/blog/how-to-write-prompts/). For analysts, add four requirements.

1. **Describe columns, not data.** Write "date, channel, spend (soums), leads (count)" and add 3–5 made-up sample rows.
2. **State the business question.** "Which channel gives the cheapest leads?" beats "analyse the table".
3. **Fix the format.** "A formula in Google Sheets syntax", "SQL for PostgreSQL".
4. **Ask for assumptions.** The line "which assumptions did you rely on?" shows what to verify.

Do not paste customer names, phone numbers, payments or salaries: [AI and data privacy](/en/blog/ai-data-privacy/). For a map of tasks see [AI for data analysis](/en/blog/ai-for-data-analysis/).

## Prompts for cleaning and preparing data

- **1. Cleaning plan.** "Columns: [list]. Sample rows: [3–5 made-up]. Make a prioritised list of problems to check before analysis (blanks, duplicates, formats, odd numbers) and give a way to find each." *Check:* run the list on the real file.
- **2. Unified names.** "The channel column has 'instagram', 'Instagram ads', 'ig'. Build a rules table that maps them to one name." *Check:* apply it to a copy and confirm the total did not change.
- **3. Dates and currency.** "The date column mixes '12.03.2026', '2026-03-12' and text. Give a formula that converts to one format (Google Sheets)." *Check:* test 5 rows to make sure day and month did not swap.
- **4. Anomaly rules.** "For an ad-spend table write 6 rules for spotting suspicious rows (zero spend, too many leads, negative numbers)." *Check:* review the flagged rows and decide which are real errors.

## Prompts for hypotheses and questions

- **5. Hypothesis list.** "Metric [name] fell by [percent]. Write 10 hypotheses about the causes and, for each, which data would confirm or reject it." *Check:* pick the 3 cheapest to test. The data chain: [end-to-end analytics](/en/blog/end-to-end-analytics/).
- **6. Segments.** "Leads belong to [industry]. Suggest 8 cuts for analysing conversion (channel, district, device, time…) and how to calculate each without personal data." *Check:* make sure each segment has at least 30 observations.
- **7. A/B test design.** "Test: [change]. Primary metric: [metric]. What do I need to know to calculate sample size, duration and a stopping rule?" *Check:* recompute with a specialist or a calculator. Practice: [A/B testing ad creatives](/en/blog/ab-testing-ad-creatives/).

## Prompts for SQL and formulas

- **8. SQL draft.** "Tables leads(id, created_at, channel, status) and spend(date, channel, amount). Write a PostgreSQL query: monthly lead count and cost per lead by channel; comment every line." *Check:* run it on a small sample and compare with a manual count; confirm the JOIN did not multiply leads.
- **9. SQL explanation.** "Explain this query line by line and name the risky parts (JOIN, filter, NULL): [query]." *Check:* compare the explanation with the result.
- **10. Formula.** "A is date, B is channel, C is spend, D is leads. Write a formula for monthly cost per lead by channel (Google Sheets, SUMIFS), guarding against division by zero." *Check:* calculate 3 rows by hand. More: [AI for Excel and Google Sheets](/en/blog/ai-for-spreadsheets/).
- **11. Bug hunt.** "This formula returns #REF!: [formula]. Causes and a corrected version." *Check:* test the fix on a copy.

## Prompts for charts and dashboards

- **12. Chart choice.** "Data: [description]. Question: [question]. Which chart type fits (line, bar, table) and why? Which types should I avoid?" *Check:* can the reader get the point in 5 seconds?
- **13. Dashboard structure.** "A one-page panel for the owner: 6 main indicators, the formula and an alert threshold for each. Industry: [industry]." *Check:* set thresholds from your own history. Examples: [marketing dashboard](/en/blog/marketing-dashboard/) and [a Looker Studio report](/en/blog/looker-studio-report-template/).
- **14. Title and caption.** "The chart shows [what]. Write a conclusion-style title up to 12 words and a 2-sentence caption." *Check:* the number in the title matches the chart.

## Prompts for insights and reports

- **15. Insight formula.** "From these results write 3 insights: observation → suspected cause → decision → which number we track. Results: [table]." *Check:* the cause must be marked as a suspicion.
- **16. Weekly summary.** "From these numbers write 6 sentences for the owner: what changed, why it may have happened, what we do. Use only these numbers: [table]." *Check:* match every figure with the table. Template: [AI for business reports](/en/blog/ai-for-reports/).
- **17. Ad report.** "Campaigns: [name, spend, leads, sales]. Name the anomalies and 3 checking steps for each." *Check:* walk through the steps in the ad account. More: [analysing ad reports with AI](/en/blog/ai-ad-report-analysis/).

## Prompts for checking and control

- **18. Reverse review.** "Name 5 weak points of this analysis: small sample, seasonality, correlation versus cause, data quality." *Check:* write the weak points into the report as limitations.
- **19. Recalculation.** "Calculate cost per lead step by step from these figures and write each step: [figures]." *Check:* repeat the calculation on a calculator.
- **20. Hard questions.** "List 7 uncomfortable questions the owner could ask about this report and which numbers are needed to answer." *Check:* prepare answers with figures.

## How to check a number AI calculated

A language model can slip on the sum of a long column, on an average, or on a sign. So the working order is:

| Step | What you do |
|---|---|
| 1 | Take the number from a formula or SQL, not from the model's answer |
| 2 | Compare the grand total with the source table |
| 3 | Calculate 3–5 rows by hand |
| 4 | Check averages as weighted, not as an average of averages |
| 5 | If the result is outside the expected range, look at the data |
| 6 | State the source and assumptions in the report |

On made-up facts separately: [AI hallucinations](/en/blog/ai-hallucinations/).

## Example: the "average of averages" mistake

An illustrative example. Two campaigns: A spent 6,000,000 soums and got 150 leads; B spent 4,000,000 soums and got 80 leads. Cost per lead: A = 6,000,000 / 150 = 40,000 soums; B = 4,000,000 / 80 = 50,000 soums.

A model may write "average cost per lead" as (40,000 + 50,000) / 2 = 45,000 soums. The correct figure is total spend / total leads = 10,000,000 / 230 ≈ 43,478 soums. The gap is 1,522 soums, about 3.5 percent. It looks small, but when a decision sits near a cost-per-lead threshold, such a gap can flip the call to stop or continue a campaign. That is why a prompt like no. 19 should say "divide total spend by total leads".

## From Level Marketing's experience: check the number before you believe it

Level Marketing is a marketing agency in Tashkent, three years old: more than 200 projects, more than 25 specialists (analysts among them), and more than $700,000 of ad budgets managed in Meta ad accounts. We present the report to the client in person at their office every month, so a number cannot stay "roughly".

We transcribed about 3,000 of our own ad videos and compared hook rate, hold rate and lead cost. AI helped organise the texts, but which indicator drives a decision was settled by the table and a person. The takeaway for an analyst: a model speeds the work up but does not remove the chain of checks.

Reference ranges help you judge quickly whether a figure is plausible. Average cost per lead of lead-form ads across our ad accounts (all periods up to November 2026):

| Industry | Average cost per lead |
|---|---|
| Electronics and tools stores | $0.39 |
| Clinics and medicine | $0.49 |
| Education | $1.59 |
| B2B and production | $1.89 |
| Real estate and construction | $2.02 |

These are ad numbers, not sales. The rule is simple: if AI gives $0.05 or $30 for your industry, recheck the formula and the data columns. Our own CRM also has an AI assistant that checks the quality of sales calls and reminds the team about leads with no call; that is a signal, not an analysis.

If you want to check the numbers in your report together, [leave a request for a free audit](/en/request/).

## Questions and answers

### Which prompts are most useful for a business analyst?

The biggest time savers are SQL and formula drafts (8–11), the hypothesis list (5) and the weekly summary (16). Explanations and ideas are the least risky; the riskiest is letting AI calculate numbers itself.

### Are prompts for a systems analyst different?

Noticeably. A systems analyst works with requirements, documents and integrations, so the prompts sound more like "turn this requirement into clarifying questions", "find contradictions", "write acceptance criteria". The reverse review (no. 18) in this article suits that job too.

### Can I upload a real customer table to AI?

Without personal data (name, phone, account number) and only on a plan your company policy allows. Safer: describe the columns, get a formula or query from the model and run it yourself. Rules: [a company AI policy](/en/blog/company-ai-policy/).

### Can a marketer without SQL write a query with AI?

Simple queries, yes, provided you verify the result by hand on a small sample. The main trap is a JOIN that doubles the lead count.

## Conclusion

An analyst's prompt does not calculate for you; it helps you frame questions and write drafts. Try one scenario today: the query from no. 8 or the formula from no. 10 on your own report, and confirm the result by recalculating by hand. If you want an agency's view of your numbers, Level Marketing runs a free audit.

## More on this topic

- [AI for data analysis: cleaning, pivots and checking the maths](/en/blog/ai-for-data-analysis/)
- [AI for business reports: a weekly owner report template](/en/blog/ai-for-reports/)
- [AI prompts for business: 25 ready prompts and how to adapt them](/en/blog/ai-prompts-for-business/)
