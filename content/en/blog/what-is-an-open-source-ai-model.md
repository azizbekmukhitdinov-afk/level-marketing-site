---
title: What is an open-source AI model? Types, licences, choosing
description: What is an open-source AI model: open source vs open weights, licences of popular models, the cost of running your own server and a table to help you choose.
date: 2026-12-25
slug: what-is-an-open-source-ai-model
type: article
tags: open source ai, open weights, ai licences, ai models
key: ochiq-kodli-ai-nima
rubric: biznes
cohort: biz
---

An open-source AI model is one you may freely use, study, modify and share. In practice many "open" models release only their weights: you can download the file and run it on your own server, while the training data and process stay closed. Before using one, check what exactly is open and which licence applies.

## What counts as open-source AI?

Under the [Open Source Initiative definition](https://opensource.org/ai/open-source-ai-definition), open-source AI grants four freedoms: use, study, modify and share. That requires detailed information about the training data, the code and the parameters.

It helps to separate three levels:

| Type | What is open | What you can do |
|---|---|---|
| Closed model | Nothing, only a service or API | Send requests |
| Open-weights model | Model files and a licence | Run it yourself and fine-tune |
| Fully open AI | Weights, code and data information | Also check how it was made |

## Popular models and their licences

Each model has its own licence. Examples as of December 2026:

| Family | Licence (from the model page) | Note |
|---|---|---|
| DeepSeek-R1 | [MIT](https://huggingface.co/deepseek-ai/DeepSeek-R1) | Permissive |
| gpt-oss-20b (OpenAI) | [Apache 2.0](https://huggingface.co/openai/gpt-oss-20b) | Open weights |
| Gemma 4 | [Apache 2.0](https://huggingface.co/google/gemma-4-31B-it) | Google model |
| Llama 4 | [Llama Community License](https://www.llama.com/llama4/license/) | Has conditions |

The Llama 4 licence, for instance, asks you to display "Built with Llama" and requires a separate licence for companies with more than 700 million monthly active users. Qwen models carry different licences, so read the page of the exact model.

## Open model or closed service?

With an open model you hold the control, and also the work. With a closed service you pay a subscription and the provider handles the technical side.

| Criterion | Open model on your server | Closed service (chat, API) |
|---|---|---|
| Data | Stays with you | Sent to the provider |
| Cost | Hardware and a specialist | Subscription or per request |
| Setup | Days, needs skills | Minutes |
| Updates | Yours to do | The provider's |

## Does your own server pay off? (illustrative example)

Monthly cost formula: (hardware price ÷ 36 months) + electricity + maintenance. Say a computer costs 36,000,000 so‘m, electricity 300,000 so‘m a month and a specialist's time 2,000,000 so‘m: 1,000,000 + 300,000 + 2,000,000 = 3,300,000 so‘m. If your team's cloud subscriptions cost 1,500,000 so‘m a month, the subscription wins on money. Your own server is justified when data must not leave the company. Hardware needs are covered in our [Ollama guide](/en/blog/ollama-for-business/).

## From Level Marketing's experience: task first, model second

We are a Tashkent marketing agency, three years old, with a team of more than 25 specialists. AI is part of our daily work: the assistant in our CRM checks call quality and reminds us about leads nobody has phoned.

Our advice is to choose by how well a model does your specific job rather than by whether it is open. Quality in Uzbek and Russian text differs from model to model. Collect 20 real questions about your product, put them to two or three models and have a salesperson score the answers.

One more point: we studied about 3,000 of our own ad videos, transcribed them and compared their metrics. For work like that, data quality matters more than the model's name. To see which marketing tasks suit AI, [request a free audit](/en/request/).

## How to test an open model in a week

Do not buy hardware before testing. Start with a hosted copy of the model or a small version on an ordinary computer.

1. **Day 1.** Pick one task: product questions, post drafts or review analysis.
2. **Day 2.** Collect 20 real examples and remove customer names and phones.
3. **Days 3–4.** Run them through two open models and one closed service.
4. **Day 5.** A colleague scores the answers without knowing which model wrote them.
5. **Days 6–7.** Work out the cost and decide.

Score each answer from 0 to 5 for accuracy (no invented prices or terms), language (clean Uzbek and Russian), following instructions and speed. Then note the monthly cost. Before launch, settle where requests are stored, who updates the model and what happens if the server stops.

## Who is it for: a decision table

| Situation | Recommendation |
|---|---|
| Small shop, posts and replies | A ready chat service |
| Customer data must not leave | Open model on your own server |
| A developer wants AI inside your product | Open model or API, compare in a test |
| Nobody technical on the team | Postpone your own server |

For hardware and costs see [local AI models](/en/blog/local-ai-models/).

## Common mistakes with open models

Treating "open" as "no limits" is the first one: a licence may require naming the model or forbid certain uses. Counting only hardware is the second, since setup, updates and troubleshooting take staff time. Picking the largest model is another, when a small one may handle simple replies. Finally, do not set it up once and forget it, and remove customer names and phones from anything you use for testing.

## Questions and answers

### Is open-source AI free?
Downloading a model is usually free, but the server, electricity, setup and support cost money.

### Does an open model keep data safe?
If it runs on your server without internet, data does not leave. On third-party hosting other terms apply.

### Can a business use an open model commercially?
It depends on the licence. Apache 2.0 and MIT are broad, while custom licences can restrict use. Check with a lawyer.

## Conclusion

Open models give control and flexibility and ask for technical responsibility. Read the licence, run a small test and compare the cost with a subscription. In a free audit we can see where AI helps your leads and sales.

## More on this topic

- [Local AI models: when a business needs them and what they cost](/en/blog/local-ai-models/)
- [Ollama for business: run AI on your own PC, models and costs](/en/blog/ollama-for-business/)
- [What is an AI chatbot? How it works and where it helps](/en/blog/what-is-a-chatbot/)
