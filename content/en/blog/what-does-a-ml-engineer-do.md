---
title: What does an ML engineer do: tasks, skills and roadmap
description: What does an ML engineer do: turns a machine learning model into a working service. Tasks, difference from a data scientist and a learning path.
date: 2026-12-26
slug: what-does-a-ml-engineer-do
type: article
tags: ML engineer, machine learning, artificial intelligence, IT careers
key: ml-injener-kim
rubric: biznes
cohort: biz2
---

A machine learning engineer turns a model from an experiment into a working service. They prepare data, train a model or adapt a ready one, connect it to a product and make sure quality does not decline over time. The outcome is a feature that people actually use.

## ML engineer tasks

Much of the work concerns the system around the model. Typically the engineer:

- turns a problem into something measurable, including what to predict and how accurately;
- collects and cleans training data and holds back a test set;
- chooses a model or ready API and runs experiments;
- deploys it as a service;
- monitors speed, cost and quality;
- retrains a model that has gone stale.

## ML engineer versus data scientist and data engineer

A data scientist builds models and experiments that answer a question, a data engineer gets data delivered, and an ML engineer keeps the model running reliably in the product. The duties often overlap. See [What does a data scientist do: models, example and roadmap](/en/blog/what-does-a-data-scientist-do/) and [What does a data engineer do: tasks and skills](/en/blog/what-does-a-data-engineer-do/).

| Criterion | ML engineer | Data scientist |
|---|---|---|
| Main output | Running service | Model and findings |
| Strength | Code and deployment | Statistics and experiments |
| Typical failure | Slow or costly | Wrong conclusion |

The basics are in [What is machine learning? Types and business examples](/en/blog/what-is-machine-learning/).

## Example: sorting enquiries

Picture a learning centre receiving 80 enquiries a day with managers spending equal time on each. An ML engineer proposes a model estimating which enquiry is likelier to become a student. First check the data: are source, age group, time and outcome recorded? If outcomes are not logged, you need a data habit before a model.

In testing, compare the model's advice with the manager's judgement on 100 enquiries and connect it only if a benefit shows.

## Ready API or your own model

Not every task needs training. Sorting text or drafting replies can often use a ready language model through an API ([What is an API? A plain explanation for business](/en/blog/what-is-an-api/)). A custom model makes sense with lots of data, a special problem and a ready service that is expensive or unfit. Cost both paths, including development, servers and monitoring.

## From Level Marketing's experience: measure the outcome, not the model

We are a three-year-old marketing agency in Tashkent. The AI assistant in our CRM checks the quality of sales calls and flags leads with no call. Our advice is to start an AI project from a business question rather than a model, and write the success figure in advance, such as response time or the share of sales among ranked enquiries.

Across our ad accounts an education lead costs about 1.59 dollars. Every lost lead is money, so replying within 30 minutes comes before any model. To find where your process leaks, [request a free audit](/en/request/).

Numbers matter in reporting too. We present monthly results at the client's office. Do the same for an AI project: once a month show accuracy, cost and the change in managers' time on one page.

## Learning path

1. [What is Python? Uses, sample code and how to start learning](/en/blog/what-is-python/) and programming basics.
2. Linear algebra, probability and statistics.
3. Classic algorithms and quality metrics.
4. Practice with neural networks.
5. Serving a model as an API, containers and monitoring.

Show a small working service in your portfolio, not only a notebook: a form goes in, an answer comes back and errors are logged.

## Pay and job search

We quote no salaries without a source. Pay depends on experience, demand, English and remote or office work. List the libraries and cloud tools vacancies ask for; it gives you a study plan.

## Job ad template

> We are hiring an ML engineer. Tasks: an enquiry ranking model, API integration, quality and cost monitoring. Requirements: Python, SQL, model deployment. Test task: train a model on a small dataset and explain your metric.

## Questions before starting a project

What decision will the model support? How much data is there and who labelled it? What harm does a mistake do? Who checks the output? Is personal data involved? The last matters: check consent and rules before sending customer data to an outside service ([AI and data privacy: what never to paste and which plan to use](/en/blog/ai-data-privacy/)).

## Measuring model quality

A single accuracy figure can mislead. If 90 of 100 enquiries never buy anyway, a model that says "no" to everyone is 90% right and useless. So an ML engineer counts separately how many buyers the model found and what share of its picks actually bought. The business asks whether managers saved time and whether sales changed.

After launch compare predictions with reality once a month, because a change in season, price or ads can break old patterns.

## Project stages

A usual order is to check data, get a baseline with a simple rule, test a model, run it on a small group and only then expand, deciding at each stage whether to continue. A simple rule, such as calling the newest enquiry first, often performs as well as a complex model, so use it as the comparison point.

## Questions and answers

### How much maths is needed?

The foundations are essential, as they explain why a model errs. Deep theory matters more in research.

### Does a small business need an ML engineer?

Usually not; start with a ready service and orderly data.

### Is a model trained just once?

No. Customers and markets change, so quality needs checking and retraining.

## Conclusion

An ML engineer turns a model into a useful feature and maintains it. Data and a measurable goal should come first. In a free audit we can discuss where AI might save your business money.

## More on this topic

- [What does a data scientist do: models, example and roadmap](/en/blog/what-does-a-data-scientist-do/)
- [What does a data engineer do: tasks and skills](/en/blog/what-does-a-data-engineer-do/)
- [What is machine learning? Types and business examples](/en/blog/what-is-machine-learning/)
