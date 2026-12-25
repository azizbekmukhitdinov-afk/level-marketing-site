---
title: What is model distillation: big model to small
description: What model distillation is, teacher and student models, how it differs from fine-tuning, when it saves money, an illustrative calculation and licence rules.
date: 2026-12-25
slug: what-is-model-distillation
type: article
tags: distillation, small model, AI cost, training
key: model-distillyatsiyasi-nima
rubric: biznes
cohort: biz
---

Model distillation is training a smaller, cheaper model (the “student”) on the outputs of a large, expensive one (the “teacher”). The aim is to keep quality on a given task while improving speed and cost.

## How distillation works

Hinton and colleagues described the idea in a [2015 paper](https://arxiv.org/abs/1503.02531): the student learns not only the right answer but also the probabilities the teacher assigns to options. In practice today, teams often collect a large model’s answers and fine-tune a small one on those pairs.

| Stage | Action |
|---|---|
| 1. Task | Choose a specific job |
| 2. Samples | Question the large model |
| 3. Review | Remove wrong answers |
| 4. Training | Adapt the small model |
| 5. Test | Compare on separate questions |

## Versus fine-tuning and LoRA

Fine-tuning adapts a model to your data. LoRA does it cheaply with an adapter. Distillation means the data comes from a large model and the goal is a small one. The methods can be combined.

| Method | Data source | Result |
|---|---|---|
| Fine-tuning | Your examples | Adapted model |
| Distillation | Large model answers | Small, cheap model |
| RAG | Documents | Fact-based answer |

## Why want a small model

It answers faster, each request costs less, it is easier to run on your own server and keep data inside. The drawback: it is good on a narrow task and weak on general questions.

## Illustrative calculation: when it pays off

Suppose 200 000 requests a month, at 100 soum each on a large model and 20 on a small one (illustrative).

| Measure | Calculation | Per month |
|---|---|---|
| Large model | 200 000 × 100 | 20 000 000 soum |
| Small model | 200 000 × 20 | 4 000 000 soum |
| Difference | | 16 000 000 soum |

Subtract preparation and upkeep: a one-off 40 000 000 soum is repaid in about 2.5 months. If upkeep also costs 4 000 000 soum a month, the net saving is 12 000 000 and payback takes about 3.3 months. With few requests distillation is not worth it. Take real prices from official pages; we explain [AI through an API](/en/blog/ai-api-for-business/) separately.

## Licences and rules

Many services restrict using their model’s answers to train competing models. Before starting, read the terms of use and the open model’s licence, and keep customer data out of the training set.

## From Level Marketing's experience: measure cost first

We are a marketing agency in Tashkent, three years old, with more than 600 000 dollars of ad budget managed. The habit of counting every soum in advertising helps with AI too: first record monthly requests, the cost of each and the result.

Most small businesses have modest volume, so a good prompt and a document base are enough rather than distillation. For frequent questions, tools like [Dify AI](/en/blog/dify-ai-for-business/) let you start without code. A [free audit](/en/request/) can review repetitive marketing tasks.

One more tip: before moving to a cheaper model, write down which mistake would be expensive for you. A single reply with a wrong price can cost more than everything saved on requests. Review the outcome with the team at the end of the month and the next step will be clearer.

## When to choose it

1. Many requests of the same kind.
2. Speed matters.
3. Data must not leave the company.
4. You have a test to measure quality.
5. A technical person is available.

If a condition is missing, try the cheaper versions of ready models first.

## Common mistakes

Not checking the teacher’s answers, mixing test questions into training, counting only request price and forgetting the specialist and server. Re-evaluate after a model update.

## Example: sorting enquiries

An illustrative company sorts 1,000 customer messages a day into four categories: price, delivery, complaint and other. A large model does it now. The distillation plan looks like this.

1. Collect 5,000 messages from different days and remove personal data.
2. The large model assigns a category to each.
3. A colleague checks a random 500 and fixes errors.
4. The small model is fine-tuned on those pairs.
5. Both models are compared on 500 messages neither has seen.

| Measure (illustrative) | Large model | Small model |
|---|---|---|
| Correct category | 470 of 500 | 455 of 500 |
| Complaints found | 48 of 50 | 41 of 50 |
| Reply time | 3 seconds | 1 second |

The overall gap is only 3%, but seven more complaints slip through. The fix is to add more complaint examples or send doubtful messages to the large model. Decide by the category that is costly to the business, not by one total percentage. Language matters too: if customers in Tashkent mix Russian and Uzbek, such messages must be in both the training and test sets.

## A hybrid setup: both together

You do not have to move everything to the small model. Simple requests go to it, while low confidence or a sensitive topic goes to the large model or a person. Illustrative example: with 80% of requests on the small model (20 soum) and 20% on the large one (100 soum), the average is 36 soum. That is far cheaper than running everything on the large model and less risky.

## Questions and answers

### Does quality drop?

Usually somewhat; measure how much with your own test.

### Can it be done on a computer?

For small models sometimes, but a graphics processor is needed.

### Are open models distilled?

Some are announced as such; read the model card.

### Does it work in Uzbek?

It depends on the quality of Uzbek samples; test separately.

## Conclusion

Distillation moves a large model’s know-how into a small, economical one. It only pays off with high volume and a narrow task.

## More on this topic

- [Using AI through an API: tokens, integrations and cost control](/en/blog/ai-api-for-business/)
- [Dify AI explained: pricing, self-hosting and staff knowledge bot](/en/blog/dify-ai-for-business/)
- [What is artificial intelligence? A plain guide for business](/en/blog/what-is-artificial-intelligence/)
