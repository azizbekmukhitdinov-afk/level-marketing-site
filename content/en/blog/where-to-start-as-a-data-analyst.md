---
title: Where to start as a data analyst: 4 stages
description: Where to start as a data analyst: a learning order, a worked spreadsheet and SQL example, a portfolio project, finding a first job and common mistakes.
date: 2026-12-27
slug: where-to-start-as-a-data-analyst
type: article
tags: data analytics, SQL, careers, learning
key: data-analitik-bolishni-qayerdan-boshlash
rubric: biznes
cohort: biz3
---

Start with spreadsheets: learn to clean, filter and summarise data. Then move to SQL queries, a visualisation tool and basic statistics. At every stage build a small project that answers a real question, because employers would rather see your analysis than a list of courses.

## In what order should you learn?

Do not learn tools at random; each stage builds on the previous one.

| Stage | Topic | Check |
|---|---|---|
| 1 | Spreadsheets: formulas, filters, pivots | You draw conclusions from 1,000 rows |
| 2 | SQL: SELECT, WHERE, GROUP BY, JOIN | You join two tables to answer a question |
| 3 | Visualisation: Power BI or Data Studio | You build a one page dashboard |
| 4 | Statistics and presenting | You explain a finding simply |

Python helps later with repetitive work. About the job and more SQL: [What does a data analyst do: tasks, SQL example, study plan](/en/blog/what-does-a-data-analyst-do/).

## What to practise in spreadsheets

Use a local example. The content is illustrative: one month of shop sales.

| Date | Product | Qty | Price, soums | Channel |
|---|---|---|---|---|
| 01.12 | Teapot | 4 | 85,000 | Instagram |
| 01.12 | Bowl | 12 | 18,000 | Shop |
| 02.12 | Teapot | 2 | 85,000 | Telegram |

Questions: which channel earned most, what is the average receipt, which product is bought again? Calculate with formulas and write the finding in one sentence. Revenue is quantity times price: 4 × 85,000 = 340,000 soums in the first row and 12 × 18,000 = 216,000 soums in the second.

## How to start with SQL

Work with one table in a free environment. A query for the table above:

> SELECT channel, SUM(quantity * price) AS revenue
> FROM sales
> GROUP BY channel
> ORDER BY revenue DESC;

It adds up revenue per channel and sorts from the largest. Guess the result by hand first, then check; this habit catches wrong queries early.

## Which visualisation tool to choose

Many vacancies ask for Power BI, with learning material on [Microsoft Learn](https://learn.microsoft.com/training/powerplatform/power-bi). On the Google side, Data Studio is used. Pick one and build one dashboard for one question. What matters is not the number of charts but that a manager sees the decision at a glance. Basics: [What is data analytics: types, tools and a worked example](/en/blog/what-is-data-analytics/).

## From Level Marketing's experience: when numbers become decisions

Level Marketing is a three-year-old Tashkent agency with more than 25 specialists and over 600,000 US dollars of ad budgets managed in Meta accounts. We studied about 3,000 of our own ad videos: transcribed them and compared hook rate, hold rate and lead cost.

It is a good model exercise for a beginner: raw data (videos) to text, to measurement, to comparison, to a rule. Show the same chain in your project: ask a question, clean the data, define the metric, compare and state the limits. When two values move together, do not call one the cause. Need help reading your ad and sales numbers? [Book a free audit](/en/request/).

Also check that both groups in any comparison ran under the same conditions: period, budget and audience.

## Building a portfolio project

One finished project beats three lessons. Begin with a question: on which days are orders low and why? Take open or your own illustrative data, describe the cleaning steps, draw three or four charts and write your recommendation. Never publish company or client data without permission and remove personal details.

## Where AI helps

It explains queries, helps find errors and suggests exercises. Its SQL may be wrong, so verify results by hand on a small sample. A learning plan and prompts are on [How to learn programming with AI: plan and prompts](/en/blog/how-to-learn-programming-with-ai/). Do not upload confidential tables to open services.

## Finding the first job

Search the [National vacancy database](https://ish.mehnat.uz/) for "analyst" and "reporting" and note requirements. Reporting specialist, sales analyst or operator analyst roles can be an entry step. Offer to improve one report at your current job.

## Common mistakes

Drawing charts without checking data, using the average everywhere instead of the median, announcing percentages from tiny samples and sending a table with no conclusion. End each report with what you will do with the number.

## What data cleaning involves

Analysis usually begins with cleaning. Typical defects in a shop table and fixes (illustrative):

| Defect | Example | Fix |
|---|---|---|
| One thing written differently | "Teapot", "teapot ", "Tea pot" | Map to one list of names |
| Duplicate row | One order twice | Check by order number |
| Empty cell | Channel missing | Label "unknown", do not delete |
| Wrong type | Price stored as text | Convert to number |
| Outlier | Quantity 1,000 | Ask the source |

Record every change on a separate sheet: what it was, what you did and why. Then someone else can reproduce the result, which is the core of an analyst's honesty.

## A four week plan

1. Week 1: sorting, filters, conditional formatting and simple formulas; produce a clean list.
2. Week 2: pivot tables and charts; answer which channel sells more.
3. Week 3: SQL basics, SELECT and WHERE; solve the same question with a query.
4. Week 4: GROUP BY and JOIN; explain the result in a one page report.

If an hour a day is not enough, stretch the dates. What matters is leaving something finished each week.

## Defining a metric

Every number needs a precise definition, or two people will get two results. Who is a "customer": someone who enquired or someone who paid? From which date is a month counted: order day or delivery day? Does a cancelled order count as revenue? Write the answers in three lines at the top of the report. Then, when the number rises or falls, the argument is about the cause, not the definition. For a beginner, asking the right question is often worth more than a complex formula.

## Questions and answers

### How much maths is needed?

Percentages, ratios, average and median are enough to start; deepen statistics later.

### How long does it take?

No timeline is guaranteed. Regular practice and finished projects set the pace.

### Is English required?

SQL keywords and much documentation are in English, so reading ability helps.

## Bottom line

Go in order: spreadsheets, SQL, visualisation, explanation. Close each stage with a project and the portfolio builds itself.

## More on this topic

- [What does a data analyst do: tasks, SQL example, study plan](/en/blog/what-does-a-data-analyst-do/)
- [What is data analytics: types, tools and a worked example](/en/blog/what-is-data-analytics/)
- [How to learn programming with AI: plan and prompts](/en/blog/how-to-learn-programming-with-ai/)
