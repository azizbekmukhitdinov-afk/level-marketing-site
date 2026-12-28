---
title: What is machine learning? Types and business examples
description: Machine learning lets a computer find patterns in data on its own. See the types, how it differs from ordinary software, business examples and a first plan.
date: 2026-12-25
slug: what-is-machine-learning
type: article
tags: machine learning, artificial intelligence, data, algorithms, business
key: mashinaviy-oqitish-nima
rubric: biznes
cohort: biz
---

Machine learning is a branch of artificial intelligence in which a computer is not given every rule by a programmer but finds patterns in examples by itself. From thousands of past orders, for instance, it can forecast next week's demand or estimate which customers are unlikely to return.

## How it differs from ordinary software

In ordinary software a person writes the rule: "discount orders above 500,000 UZS". In machine learning you supply data and correct answers, and the model derives the rule.

| Feature | Ordinary program | Machine learning |
|---|---|---|
| Who sets the rule | programmer | model derives it from data |
| Output | the same and exact every time | probabilistic |
| Best when | the rule is known | many factors, unclear rule |
| Control | testing code | measuring quality continuously |

## Types of machine learning

- **Supervised:** every example has a correct answer, such as bought or did not buy.
- **Unsupervised:** no answers; the model groups similar items, such as customer segments.
- **Reinforcement:** the model acts and learns from rewards and penalties.

[Deep learning](/en/blog/what-is-deep-learning/) is a part of machine learning that uses many-layered [neural networks](/en/blog/what-is-a-neural-network/).

One more difference matters. A bug in ordinary software is found in the code and fixed once. A model's error may hide in the data: a model trained only on Tashkent customers can misjudge a buyer from the regions. Write down which regions, periods and customer types your data covers.

## Business examples

Demand forecasting in retail, fraud detection in banking, product recommendations in online shops, delivery time estimates in logistics and churn risk in marketing. Small companies mostly use it inside ready services: an advertising platform decides who sees an ad with exactly such models.

## Building a model in six steps

1. State the question: what you predict and what you will do with the answer.
2. Collect and clean data.
3. Split it into training and test parts.
4. Start with a simple model.
5. Compare it with a plain rule.
6. Launch and track quality every month.

## From Level Marketing's experience: give the ad algorithm a good signal

Level Marketing is a Tashkent agency with more than 200 projects and over $700,000 of ad budgets managed in Meta accounts. The platform's models learn from the signals we give them: who filled in a form, which video was watched to the end. We advise against setting a "cheap" goal without quality control; let the sales team rate the leads.

The numbers show why. Across our accounts, an education lead targeted at Tashkent costs $1.27 and in the regions $2.13. The algorithm will find cheap leads, but only your own data says whether they suit you. We have also compared about 3,000 of our own ad videos by retention and lead cost.

We can check your advertising signals in a [free audit](/en/request/).

## Illustrative example: spotting a customer who will leave

A learning centre has 1,000 students and 200 dropped out. The signals are attendance, late payments and homework. A plain rule says "call after two missed lessons". A model is worth it only if it beats that rule. If 60 of the 100 students flagged by the model really left, against 40 of 100 flagged by the rule, the difference matters. Decide in advance what staff will do with the list.

## Limits and risks

With little or one-sided data, a model amplifies errors. Last year's pattern may not hold today. A model cannot always explain why, so do not leave decisions with a large effect on people to it alone. Follow the [legal requirements](https://lex.uz/docs/4396419) when handling personal data.

## A checklist before you start

Before talking about models, answer these in writing:

- who will act on a prediction, and how;
- where the data lives and how many months it covers;
- whether there are many empty or wrong values;
- what a wrong prediction would cost;
- which simple rule you will compare against.

| Situation | Suggestion |
|---|---|
| Fewer than 100 examples | spreadsheet analysis and a rule |
| Data exists, question is clear | a small pilot |
| Data is scattered | tidy the CRM first |
| A ready service has the feature | try that first |

Often the biggest gain comes not from the model but from collecting data in one place: who called, what they bought and why they refused.

## A prediction must lead to action

A forecast earns nothing by itself. Attach an action to each one: a call to a customer at risk, a supplier order when demand rises, an extra check when fraud is suspected.

## Questions and answers

### How does machine learning differ from AI?

[Artificial intelligence](/en/blog/what-is-artificial-intelligence/) is the wider idea; machine learning is a method inside it.

### How much data do I need?

It depends on the task. With little data, a simple rule and spreadsheet analysis are often more reliable.

### Can I do it without coding?

Yes, in some ready services. A complex project needs a specialist.

### Where do I start learning?

Basic statistics and spreadsheets, then Python and a small practical project.

## Conclusion

Machine learning derives rules from data. Prepare a clear question and clean data first, and always compare the model with a simple rule. We can look at your marketing data in a [free audit](/en/request/).

## More on this topic

- [What is artificial intelligence? A plain guide for business](/en/blog/what-is-artificial-intelligence/)
- [AI for data analysis: cleaning, pivots and checking the maths](/en/blog/ai-for-data-analysis/)
- [What AI costs a small business: seats, API and hidden costs](/en/blog/ai-costs-for-business/)
