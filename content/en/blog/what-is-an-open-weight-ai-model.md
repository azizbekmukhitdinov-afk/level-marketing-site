---
title: What is an open-weight AI model? Licences and choosing
description: What is an open-weight AI model: how it differs from open source, licence examples, the hardware needed to run it and a decision table for businesses.
date: 2026-12-25
slug: what-is-an-open-weight-ai-model
type: article
tags: open-weight model, open source AI, AI, business
key: ochiq-kodli-ai-model-nima
rubric: biznes
cohort: biz
---

An open-weight AI model is one whose trained parameters, or weights, can be downloaded and run on your own server or computer. Weights are open, but the training data and code may not be fully disclosed, which is why "open-weight" is more precise than "open source". The licence decides what you may do.

## Open-weight versus open source

Both are called open, but the promises differ. Under the Open Source Initiative definition ([OSI](https://opensource.org/ai/open-source-ai-definition)), an open source AI system may be used for any purpose, studied, changed and shared, which requires parameters, code and sufficient information about training data.

| Aspect | Open-weight | Open source (OSI) | Closed model |
|---|---|---|---|
| Download weights | yes | yes | no |
| Training code | often incomplete | yes | no |
| Data information | may be limited | required | no |
| Run on own server | yes | yes | no, service only |
| Terms | per licence | free use | provider rules |

## Examples and licences

As of December 2026, well-known releases include OpenAI's [gpt-oss](https://huggingface.co/openai/gpt-oss-20b) models (Apache 2.0), some Qwen models such as [Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B) (Apache 2.0), [DeepSeek-R1](https://huggingface.co/deepseek-ai/DeepSeek-R1) (MIT) and Meta's Llama under its own terms ([Llama 4 licence](https://www.llama.com/llama4/license/) adds a condition for very large companies). Read the licence on the exact version page, since terms can differ inside one family.

## Why a business might want one

The value shows in three situations: data must not leave your company, work has to continue during internet outages, or so many similar requests arrive that a service becomes costly. The downsides are real: you maintain the hardware, updates and security are yours, and quality in Uzbek varies by model and needs testing. The cost side is covered in [local AI models](/en/blog/local-ai-models/).

## Hardware needed

Requirements depend on model size. Small ones run on an ordinary computer, larger ones need graphics memory. The gpt-oss-20b page, for instance, says the quantised model runs within 16 GB, while the 120b version targets an 80 GB GPU. [GPUs for AI](/en/blog/what-is-a-gpu-for-ai/) helps with the choice.

A simple start is to download a small model with Ollama or a similar program and ask it your own questions. Connecting it to business systems needs an [API](/en/blog/what-is-an-api/).

## From Level Marketing's experience: task first, model second

At Level Marketing our own CRM has an AI assistant that checks sales call quality and reminds the team about leads with no call. For a team of more than 25 specialists what matters is not how famous a model is but whether its output can be checked and whether staff actually use it.

Before choosing, collect 20 real examples: customer questions in Uzbek and Russian, price requests, complaints. Test every candidate on that set and record the share of correct answers. If an open model falls short, a hosted one may be cheaper, because hardware and setup cost money too. We can review your process in a [free audit](/en/request/).

Let the staff who will use it do the testing; they spot subtle errors faster. Keep the results with the date and model version.

## Decision table

| Situation | What to do |
|---|---|
| Just testing | a ready chat service |
| Sensitive data, few requests | a small open model on your own PC |
| Many requests, IT staff available | open model on a server, after costing it |
| No IT staff | a hosted service through an API |
| Strict legal duties | involve a lawyer and a security specialist |

An open model does not by itself make personal data processing lawful; see [rules for customer databases](/en/blog/customer-database-personal-data-uzbekistan/).

## Costing it in so'm (illustrative example)

An open model looks free, so add up a month. The figures are invented; use your own.

| Item | Per month, so'm |
|---|---|
| Server rent or hardware depreciation | 2,500,000 |
| Electricity and internet | 300,000 |
| Specialist time | 3,000,000 |
| Total | 5,800,000 |

If the same requests cost 1,200,000 so'm through a hosted service, your own server does not pay off financially and makes sense only for confidentiality or continuity. Recalculate if volume jumps, using official prices converted at the current rate.

## Safety checklist before launch

1. Download files from the official page or a trusted registry.
2. Do not leave the server open to the internet; restrict access.
3. Write down which data may enter the model.
4. Name who checks answers before customers see them.
5. Record the model version and licence.

## Updates and versions

An open model does not update itself. Before switching, rerun the same 20 examples and compare: a newer model may score higher in public tests yet answer your Uzbek questions worse. Keep the working version so you can roll back, and reread the licence each time.

## Questions and answers

### Is an open-weight model free?

Downloading is often free, but hardware, electricity and specialist time cost money.

### Can I use it commercially?

It depends on the licence. Apache 2.0 and MIT are permissive; read other terms carefully.

### Can I train it on my data?

Open weights allow fine-tuning. Searching your documents for answers is often an easier first step.

### Is it safe?

On your own server data stays inside, but protecting the server and checking downloaded files is your job.

## In short

An open-weight model brings control and flexibility along with responsibility. Check licence, quality and total cost. We can help you decide where to start in a [free audit](/en/request/).

## More on this topic

- [Local AI models: when a business needs them and what they cost](/en/blog/local-ai-models/)
- [Using AI through an API: tokens, integrations and cost control](/en/blog/ai-api-for-business/)
- [What AI costs a small business: seats, API and hidden costs](/en/blog/ai-costs-for-business/)
