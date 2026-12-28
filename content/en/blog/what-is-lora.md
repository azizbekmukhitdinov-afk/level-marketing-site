---
title: What is LoRA: low-rank adaptation explained for business
description: What LoRA is, how it differs from full fine-tuning and RAG, how an adapter works, when a business needs it and a decision table to use before you start.
date: 2026-12-25
slug: what-is-lora
type: article
tags: LoRA, fine-tuning, adapters, AI models
key: lora-nima
rubric: biznes
cohort: biz
---

LoRA, short for Low-Rank Adaptation, is a way to tune a large model for a style or task without retraining all of it, using a small add-on “adapter”. The base model stays unchanged and the trainable part is much smaller, which saves memory and time.

## How LoRA works

A model holds a huge number of weights. LoRA freezes them and adds small matrices to selected layers, and only those are trained. The method was proposed in a [2021 research paper](https://arxiv.org/abs/2106.09685), which showed a sharp drop in the number of trainable parameters.

| Part | What happens with LoRA |
|---|---|
| Base model | Unchanged |
| Adapter | Trained, small |
| Storage | A separate file |
| Swapping | Several adapters for one model |

## LoRA versus full fine-tuning and RAG

They solve different problems. LoRA and fine-tuning change behaviour, while RAG feeds facts from documents at answer time.

| Task | Better choice |
|---|---|
| Writing in your brand voice | LoRA or a prompt with examples |
| Knowing prices and catalogue | RAG (document search) |
| Drawing your own character | LoRA |
| Fast-changing information | RAG |

If a price changes, an adapter would need retraining, but in a document base you only replace a file. To build such a base without code, read about [Dify AI](/en/blog/dify-ai-for-business/).

## Where LoRA is used

It is popular in image generators: a product, face or drawing style can be taught with a few dozen pictures. In text models it locks in answer format, industry terms and tone. It helps when a brand wants its own visual style, though you need rights to the images and consent from people shown.

## From Level Marketing's experience: organise samples first

We are a marketing agency in Tashkent, three years old, with more than 200 projects. We transcribed about 3 000 of our own ad videos and compared their results. The advice we draw: before training or tuning a model, collect your best material and write down why it worked.

An adapter trained on mixed or weak samples only cements the errors. For a small business the first step is usually not LoRA but a good prompt and a document base. A [free audit](/en/request/) can help you decide which fits.

Also record who approved the samples and when; if results worsen, you will find the cause faster.

Keep each adapter version with its date and sample list so you can roll back.

Log each experiment and show the team the best version.

## Do you need LoRA: a decision order

1. Try a plain prompt with 2–5 examples first.
2. If you need facts, add a document base (RAG).
3. If the style still slips, consider LoRA.
4. Collect at least a few dozen quality samples.
5. Keep a separate test set and compare results.

Plan cost together with how you pay for [AI through an API](/en/blog/ai-api-for-business/): training is one-off, but every request costs money.

## Risks and limits

An adapter is tied to its base model, so a model update often means preparing it again. With a small set the model memorises samples and does poorly on new cases. Check the licence: some open models restrict commercial use. Keep personal data out of the training set.

## Preparing the sample set

Results are decided more by examples than by code. Follow this order.

| Step | Action |
|---|---|
| Collect | Your best texts or images |
| Clean | Remove duplicates, errors and personal data |
| Label | A short description for each |
| Split | Keep part only for testing |

The held-out part is not used in training, so you can tell whether the adapter learned or merely memorised.

## Estimating the cost

Cost covers preparation, training and every request. Illustrative example: collecting samples takes 10 hours at 100 000 soum per staff hour, so preparation alone is 1 000 000 soum, plus the service fee. If a plain prompt does 80 per cent of the job, ask whether the remaining 20 per cent is worth it.

## How to judge quality

Score against criteria rather than “like or dislike”: style match, factual accuracy, format and error count. Send the same requests to the base model and the adapted one and compare answers blind, so the reviewer does not know which is which. Use at least 30 requests. If there is no visible difference, the adapter is not worth maintaining.

## Adapter record

Keep one document with who prepared it, the base model, the samples, test results and where it is used, so a successor does not start from zero. Confirm you own the rights to the training material.

## Questions and answers

### Do I need a developer?

Some services train at the click of a button, but technical skill helps with evaluating quality and finding errors.

### How much data is required?

It depends on the task and there is no fixed threshold. Quality matters more than quantity.

### Does LoRA make the model bigger?

The adapter is a small file and the base model stays as it was.

### Does it replace RAG?

No. LoRA changes behaviour and RAG supplies knowledge; many setups use both.

## Conclusion

LoRA is an economical way to adapt a model, but not the first step. Start with a prompt and documents, then consider an adapter for style.

## More on this topic

- [What is artificial intelligence? A plain guide for business](/en/blog/what-is-artificial-intelligence/)
- [Using AI through an API: tokens, integrations and cost control](/en/blog/ai-api-for-business/)
- [Dify AI explained: pricing, self-hosting and staff knowledge bot](/en/blog/dify-ai-for-business/)
