---
title: What is AI inference? How models answer and what it costs
description: AI inference is a trained model producing an answer from new input. How it differs from training, a cost calculation in so‘m, speed and where to run it.
date: 2026-12-25
slug: what-is-ai-inference
type: article
tags: AI inference, AI model, tokens, artificial intelligence
key: inferens-nima
rubric: biznes
cohort: biz
---

AI inference is the process in which a trained model takes new input and produces a result. You type a question to a chatbot and get a reply: that is inference. Recognising a photo, translating text or transcribing a call is inference too. Training happens rarely, while inference happens on every request.

## Inference versus training

In training a model learns patterns from large data and its parameters change. In inference the parameters stay fixed and the model answers from what it learned.

| Aspect | Training | Inference |
|---|---|---|
| When | when the model is built | on every request |
| Parameters | change | stay fixed |
| Cost | large one-off work | per request |
| Who does it | model developer | you or a provider |

So inference cost matters most in practice: it grows with use. The basics are in [how artificial intelligence works](/en/blog/how-artificial-intelligence-works/).

## How an answer is produced

A language model splits text into tokens, computes and writes the reply one token at a time, which is why it appears in pieces. A long question and long answer mean more computation, time and money.

Two speed measures matter:

- time to the first piece, how long a customer waits;
- tokens per second, how fast the reply is written.

## Where inference runs

| Option | Advantage | Drawback |
|---|---|---|
| Cloud API | quick start, no server | pay per request |
| Subscription app | no setup | less control and limits |
| Your own server | data control | hardware and a specialist needed |
| On the device | works offline | small model, low power |

Running models on your computer is covered in [local AI models](/en/blog/local-ai-models/).

## Calculating cost in so‘m

APIs usually charge by tokens. Take the real tariff from the official page of your service, since prices change. A fully illustrative tariff is used below.

Illustrative example: 200 requests a day, each with 1,000 input tokens and 500 output tokens. Illustrative tariff: 1 million input tokens cost 12,000 so‘m and 1 million output tokens 48,000 so‘m.

| Line | Calculation | Result |
|---|---|---|
| Daily input | 200 × 1,000 = 200,000 tokens | 2,400 so‘m |
| Daily output | 200 × 500 = 100,000 tokens | 4,800 so‘m |
| Daily total | 2,400 + 4,800 | 7,200 so‘m |
| 30 days | 7,200 × 30 | 216,000 so‘m |

These are not a real service’s prices. The formula works, though: (requests × input tokens × price) + (requests × output tokens × price). Integration, setup and oversight are extra.

## Lowering the cost

- Do not resend a long instruction and full history each time.
- Cap answer length.
- Try a smaller model for simple tasks.
- Store ready answers to repeated questions.
- Batch non-urgent work, cheaper on some services.
- Review token use weekly.

Do not move to a cheap model without checking quality: a wrong answer can wipe out the saving.

## From Level Marketing's experience: every request has a price

We are a three-year-old Tashkent marketing agency trusted by more than 30 brands, and over 600,000 dollars of ad budgets have passed through our Meta accounts. In advertising we count the cost of each lead and we carry that habit to AI spend. For example, across our ad accounts an education lead cost 1.59 dollars on average (lead-form ads, up to November 2026). With such a figure you can see how small the share of an AI reply is in a lead’s cost.

Our advice: first count how many questions arrive a day and how many repeat. Then put your own tariff into the formula above, and also estimate the price of a bot’s mistake. We can find where ads and sales lose money in a [free audit](/en/request/).

## Speed and the customer

A long wait breaks a conversation, so speed matters as much as quality. During testing measure at working hours and in the evening, since load differs. If replies are slow, shorten them, enable streaming or choose a lighter model. In important decisions accuracy should beat speed.

## Your own server: questions

1. How many requests a day, and how many at once?
2. Is there memory for the model weights?
3. Who looks after the server and power?
4. Who updates and secures it?
5. Is the hardware cheaper than a year of API fees?

With few requests an API is usually simpler. With large volume and sensitive data your own server is worth considering.

## Who watches the spend

Without oversight one faulty integration can become a surprise bill at month end. Check for a monthly limit or alert in the service dashboard and name a responsible person. Keep the API key on the server side only, never in public site code or chats, and revoke it at once if you suspect a leak. Each month record requests, money spent and results in one table.

An example of choosing a service: [DeepSeek for business: API prices, privacy and 3 uses](/en/blog/deepseek-for-business/). Related technologies: [Artificial intelligence technologies: 9 types with examples](/en/blog/artificial-intelligence-technologies/).

## Questions and answers

### Can inference be free?

Some services give a limited free allowance. On your own device you still pay for power and hardware.

### What affects speed?

Model size, request length, hardware and service load.

### Does the model learn from me during inference?

Answering does not change parameters. Check in the terms whether the service may use conversations for later training.

### Where should a small business start?

With a ready app or subscription, moving to an API as volume grows.

## Conclusion

Inference is every use of AI, and it costs money. Calculate with the formula, measure quality and do not pick a bigger model than needed. A [free audit](/en/request/) can review your processes.

## More on this topic

- [How artificial intelligence works: plain words and 7 rules](/en/blog/how-artificial-intelligence-works/)
- [Local AI models: when a business needs them and what they cost](/en/blog/local-ai-models/)
- [AI chatbot for a website: when it pays off and how to set it up](/en/blog/ai-chatbot-for-website/)
