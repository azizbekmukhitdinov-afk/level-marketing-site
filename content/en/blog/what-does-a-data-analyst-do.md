---
title: What does a data analyst do: tasks, SQL example, study plan
description: What a data analyst does: cleaning data, a simple SQL and table example, how the role differs from a data scientist, a report template and a study plan.
date: 2026-12-25
slug: what-does-a-data-analyst-do
type: article
tags: data analyst, SQL, data analysis, careers
key: data-analitik-kim
rubric: biznes
cohort: biz
---

A data analyst is the specialist who collects, cleans and analyses data to answer business questions. They check with numbers things like why sales fell, which product pays better or which branch lags, and deliver the result as a table, a chart and a short conclusion. Their job is to turn data into a decision.

## What a data analyst does

Much time goes into preparing data:

- clarify the question and agree metric definitions;
- pull data from stock, sales, app or CRM;
- remove duplicates, blanks and wrong values;
- group, compare and chart;
- write conclusions and advice;
- automate recurring reports.

## Data analyst, data scientist and marketing analyst

| Specialist | Main question | Tool |
|---|---|---|
| Data analyst | what happened and why | sheets, SQL, BI |
| Data scientist | what might happen | statistics, models |
| Marketing analyst | does marketing pay back | ads and CRM |
| Developer | how the system works | code |

Roles differ between companies, so read the duties in each vacancy.

## A simple SQL example

SQL is the language for asking a database questions. An illustrative query totals sales by branch:

`SELECT filial, SUM(summa) AS savdo FROM buyurtmalar WHERE holat = 'tolangan' GROUP BY filial ORDER BY savdo DESC;`

Sample result:

| Branch | Sales, soʻm |
|---|---|
| Chilanzar | 48,000,000 |
| Yunusabad | 35,000,000 |
| Sergeli | 12,000,000 |

The chart is where questions start: is Sergeli short of stock, customers or basket size? The analyst looks with separate cuts. For spreadsheets see [AI for spreadsheets](/en/blog/ai-for-spreadsheets/).

## A day in the job: an illustrative example

In the morning the owner writes: "Sales fell last week." The analyst first settles the definition: paid orders or created ones? Then they export the data, remove duplicates and slice it by day, branch and product.

| Check | Result (illustrative) | Reading |
|---|---|---|
| Number of orders | 320 down to 250 | fewer buyers |
| Average order value | unchanged | price is not the cause |
| Branches | drop in one only | local problem |
| Stock | a popular item ran out | cause found |

The owner gets one sentence: the fall is in one branch because the best seller was out of stock. Then a proposal: set a minimum stock level and a weekly alert.

## From Level Marketing's experience: comparing numbers from lead to customer
Level Marketing is a three-year-old Tashkent marketing agency with more than 25 specialists and over $600,000 of budget through Meta accounts. Our advice to data analysts is not to trust a single average, which hides a lot. In our accounts a tools store lead cost $0.68 for Tashkent and $0.45 country-wide, while in education Tashkent was $1.27 and the regions $2.13, so the regional effect depends on the niche. These are lead costs, not sales. Check region, product and source cuts in your own data. To go through marketing numbers together, [book a free audit](/en/request/).

One more rule: label every conclusion with its source and period, so the same question never gets two different answers.

## Skills and a study plan

| Period | Learn | Practice |
|---|---|---|
| Month 1 | sheets: filters, pivots, formulas | analyse your own spending |
| Month 2 | SQL basics | 20 queries on open data |
| Month 3 | BI or charting | one dashboard |
| Month 4 | statistics and presenting | write up a case |

The timing is illustrative and depends on background and weekly hours. The key skill is asking the right question and explaining results plainly.

## A report template

Write every conclusion in four lines: question checked, one-sentence answer, evidence with figure and period, and limitation of the data. It does not bury the owner in charts and builds trust.

## Job search and pay

A portfolio with three projects (cleaning, analysis and a dashboard), each with question, method and conclusion, works well; use illustrative or open data if yours is confidential. Pay depends on experience, technical level, sector and city; compare vacancies with the same requirements.

## When a business needs an analyst

When questions multiply, reports are assembled by hand each time, numbers disagree or decisions are guesses, it is time. A small business may first need only one well-kept sheet and a weekly review. Without collected data no specialist works miracles: record order, payment and source in one place and limit access to personal data.

## What to look for in a vacancy

Employers should describe tasks concretely. Sample: "Prepare a weekly sales report; join CRM and warehouse data; maintain a dashboard; answer questions within 2 working days. Requirements: spreadsheets, basic SQL, explaining results in plain words." In the interview give a small table and ask the candidate to find bad values and state one conclusion. It shows more than a diploma.

Candidates should ask where the data lives, who enters it and who makes decisions. If answers are vague, expect much of the job to be putting things in order.

## Questions and answers

### Is mathematics needed?

Basic statistics and logic are enough to start; deeper maths matters more in data science.

### Must you program?

SQL is very useful and Python comes later.

### Will AI replace data analysts?

Tools speed up calculation and queries, but asking the question and checking results stays with people.

## Conclusion

A data analyst turns data into answers. Start with a small question: which product earns most? We can review your marketing data in a [free audit](/en/request/).

## More on this topic

- [What does a marketing analyst do: tasks, report and formulas](/en/blog/what-does-a-marketing-analyst-do/)
- [AI for Excel and Google Sheets: formulas, cleaning, pivots](/en/blog/ai-for-spreadsheets/)
- [What is a KPI? Key metrics for marketing and sales](/en/blog/what-is-kpi/)
