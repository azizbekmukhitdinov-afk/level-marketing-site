---
title: What does a data scientist do: models, example and roadmap
description: What a data scientist does: predictive models, how the role differs from a data analyst, project stages, a business example, a study path and when needed.
date: 2026-12-25
slug: what-does-a-data-scientist-do
type: article
tags: data scientist, machine learning, data, careers
key: data-scientist-kim
rubric: biznes
cohort: biz
---

A data scientist is the specialist who uses statistics and programming to build models that give a prediction or recommendation from data. They work on questions such as whether a customer will leave, how much stock next month will need or what to recommend to a buyer. An analyst more often explains the past; a data scientist often estimates the future.

## What a data scientist does

The work runs as a project:

1. Turn a business problem into a modelling task.
2. Check and clean the data sources.
3. Prepare features, the measures the model receives.
4. Try several models and compare with a simple method.
5. Plug the result into the company's process.
6. Watch that model quality does not decay.

## Data scientist versus data analyst

| Aspect | Data analyst | Data scientist |
|---|---|---|
| Question | what happened | what will happen |
| Output | report, dashboard | model, forecast |
| Tools | SQL, sheets, BI | Python or R, statistics |
| Need | clean data | long quality history |

If a company lacks even decent reports, the work described in [what a data analyst does](/en/blog/what-does-a-data-analyst-do/) usually comes first.

## Example: demand forecasting

An illustrative case: a bakery wants to know how much bread to bake. The data scientist gathers two years of sales, weekdays, holidays and weather, then compares against a simple rule: the same day last week. If the model is no better, the complexity is not needed.

| Method | Average error (illustrative) | Conclusion |
|---|---|---|
| Same day last week | 12% | simple baseline |
| Model | 8% | useful if waste falls |

The value lies in the decision: estimate how much waste and shortage fall. A model the business cannot use is worthless however accurate.

## Project stages and what each leaves behind

| Stage | Question | What you have afterwards |
|---|---|---|
| Framing | which decision changes | a one-page brief |
| Data | enough and reliable | list of sources and gaps |
| Simple baseline | how does a rule perform | a number to beat |
| Model | better than baseline | test result |
| Rollout | who uses it and when | a report inside the process |
| Monitoring | is quality slipping | a monthly check |

After every stage someone asks whether to continue. If the data turns out thin, stopping or collecting data first is an honest conclusion.

## From Level Marketing's experience: getting data in order before modelling
Our three-year-old marketing agency in Tashkent has more than 25 specialists and over 30 brands trust us. Our CRM has an AI assistant that checks the quality of sales calls and reminds the team about leads with no call, which teaches one practical lesson: a model needs lead status, calls and source recorded consistently. Build that discipline before a data science project. To predict lead quality, first agree with sales what "quality" means. To check whether your ad and sales data are ready, [book a free audit](/en/request/).

Before a project, review a week of records with the sales team: you will see at once which fields stay empty. Without this habit even a strong model draws wrong conclusions.

## Knowledge and study path

| Stage | Topic | Check |
|---|---|---|
| 1 | Python, spreadsheets, SQL | read and clean data |
| 2 | statistics and probability | tell chance from difference |
| 3 | machine learning basics | model and evaluate |
| 4 | project and deployment | explain the result |

Mathematics matters more here than in analytics, and a practical project is stronger evidence than a course certificate.

## When a business needs one

When data is plentiful, the decision repeats often and errors cost money: demand planning, fraud detection, recommendations. A small business often needs only a sheet and a simple rule. Before modelling ask whether the answer will change a decision. If yes, start with a ready tool such as [sales forecasting](/en/blog/sales-forecast/) and check results by hand.

## Hiring and pay

Ask a candidate how their model affected the business and why it beats a simple method. Do not believe "99% accuracy" without test data and a comparison. Pay depends on experience, sector, project complexity and workload; compare vacancies. Check rules on personal data with a lawyer.

## Frequent mistakes

Picking an algorithm before defining the problem, ignoring data errors and building a model once and abandoning it. Customer behaviour changes and models age, so plan regular quality checks and name who reads the output and which decision it changes.

## Predicting churn: a second example

An illustrative case: members of a gym do not renew. The data scientist looks at visit counts, the last visit date and plan type and picks out an at-risk group. Model accuracy is not the finish line: the front desk has to call people on the list, and the offer and outcome must be recorded. Then called and uncalled groups are compared to see whether it helped.

There are two risks. A wrong label can mean treating a loyal member as someone leaving. And there is personal data: use only the fields you need and limit who can see them.

## What can replace a model

Not every forecast needs machine learning. If the decision is rare, the data small or the rule obvious, a spreadsheet average, a seasonal factor or an experienced manager's list is enough. A model that does not beat them does not repay its cost and complexity.

Start by asking who makes this decision now and how, what a month of mistakes costs in soum, and how much a model must reduce it to repay the time. If the answers are vague, record decisions and outcomes for a couple of months first.

## Questions and answers

### How is it different from a machine learning engineer?

A data scientist focuses more on analysis and models, an engineer on turning them into working systems.

### Is one needed if AI tools exist?

Ready tools solve simple tasks; a custom forecast on your own data may need a specialist.

### How much data is enough?

It depends on the task; run a small check with a specialist first.

## Conclusion

A data scientist builds forecasts for decisions, but not without good data. Order first, model second. We can look at your marketing data in a [free audit](/en/request/).

## More on this topic

- [What does a data analyst do: tasks, SQL example, study plan](/en/blog/what-does-a-data-analyst-do/)
- [Sales forecasting: pipeline, run-rate and seasonality](/en/blog/sales-forecast/)
- [What does a marketing analyst do: tasks, report and formulas](/en/blog/what-does-a-marketing-analyst-do/)
