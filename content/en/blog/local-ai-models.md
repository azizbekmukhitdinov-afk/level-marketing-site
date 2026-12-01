---
title: Local AI models: when a business needs them and what they cost
description: Local AI models on your own server: what open weights are, when a business needs them, what hardware they require, what they cost and what you trade in quality.
date: 2026-12-01
slug: local-ai-models
type: article
tags: AI, local models, privacy, servers, costs
key: lokal-ai-modellar
rubric: biznes
---

Most people use AI through the cloud: text travels over the internet to the provider's server and the answer comes back. For some businesses this raises a question: customer data, contracts or medical records must not leave the company. That is when they start thinking about a local model, an AI that runs on your own computer or server. Here is when a local model pays off, what hardware it needs and what you give up in quality.

## What a local model is and what "open weights" means

An AI model is a large file: a set of billions of numbers (weights). Some developers allow this file to be downloaded; these are called open-weight models. Download it, run it on your own machine, and the requests never leave.

Two important clarifications:

- **Open weights are not always "open source".** Each model has its own licence: some fully allow commercial use, others restrict it by number of users or purpose. Do not use a model in your business without reading the licence on its page.
- **The strongest commercial models usually cannot be downloaded.** They run only through the cloud or an API. Locally you work with other, often smaller, models.

There are dedicated programs to run them. For example, [Ollama](https://github.com/ollama/ollama) is a free MIT-licensed program that runs on macOS, Windows and Linux and exposes its own API so other systems can connect. There are alternatives; the main selection criterion is whether your team can support it.

## When a business needs a local model

A local model is a tool, not a goal. Before choosing one, fill in this table.

| Situation | Local model | Cloud / API |
|---|---|---|
| Data must not leave the company (medicine, legal, finance) | Strong candidate | Only after checking the contract and settings |
| Unstable internet or a closed network | Strong candidate | Not suitable |
| Very many similar, simple requests (classification, extraction) | Can be cheaper | Cheap at small volumes |
| Complex analysis, long documents, high-quality writing | Usually weaker | Strong candidate |
| Polished text in Uzbek | Many models are weak | Usually better |
| No IT specialist | Risky | Easy |

Decision rule: if the main reason is privacy and the task is simple (search, classification, short summaries), a local model makes sense. If the task is complex and quality comes first, a cloud model's business plan or API is often the better choice. How APIs work is covered in [using AI through an API](/en/blog/ai-api-for-business/).

Do not forget the law either: processing of personal data in Uzbekistan is governed by the [Law on Personal Data](https://lex.uz/docs/4396419). A local model keeps data inside, but the rules on consent, access and storage still apply. More in [AI and the law in Uzbekistan](/en/blog/ai-law-uzbekistan-business/).

## What hardware you need: the memory rule

The main requirement of a local model is memory (GPU memory, or unified memory on Apple computers). A rough rule: the more parameters a model has, the more weights must fit into memory.

- In 16-bit format one parameter takes about 2 bytes.
- In a compressed (quantised) 4-bit format, about 0.5 bytes.
- On top of that you need 10–30% headroom for running it.

| Model size | 4-bit, approx. | 16-bit, approx. | What kind of computer |
|---|---|---|---|
| 3–4 billion parameters | 2–3 GB | 6–8 GB | An ordinary laptop |
| 7–8 billion | 5–6 GB | 15–18 GB | A computer with 16 GB of memory |
| 13–14 billion | 8–10 GB | 28–32 GB | 32 GB of memory or a mid-range GPU |
| 30–32 billion | 18–22 GB | 60–70 GB | 64 GB of memory or a powerful GPU |
| 70 billion | 40–45 GB | 140–150 GB | Server class |

These figures are approximate: the exact number depends on the format, context length and software. Speed matters too: if the model fits in memory but answers slowly, staff will not use it. Before buying anything, test a small model on a computer you already have.

## What you give up in quality

When working with a local model, set expectations correctly:

- **Language.** Small models make grammar mistakes in Uzbek, do better in Russian and best in English. Test this separately for any customer-facing text.
- **Complex reasoning.** Multi-step analysis or fully understanding a long contract: large cloud models are usually stronger.
- **Facts.** Any model can invent facts, and small models do it more often. Ground the answers in your own documents.
- **Updates.** A cloud service updates itself; updating a local model is your job.

A practical approach: collect 20–30 real examples from your own tasks (anonymised) and give the same set to a local and a cloud model. This is more useful than general leaderboards. For comparing cloud models, see [ChatGPT or Gemini](/en/blog/chatgpt-or-gemini-for-business/).

## Costs: a worked example

Illustrative example: a company with 40 employees. The task is Q&A over internal documents and classifying customer requests. The data is confidential.

| Option | Upfront cost | Monthly cost | Note |
|---|---|---|---|
| Cloud business plan, 40 seats × $25 | 0 | $1,000 | High quality, data goes to the provider |
| Local server, mid-size model | $5,000 | $150 (power, upkeep) + IT time | Data stays inside, lower quality |
| Hybrid: local + API where needed | $5,000 | $150 + $200 API | Confidential work local, complex work in the cloud |

In this illustrative example the local server matches the cloud subscription after about 6 months. But one cost is missing: the IT specialist's time. At 20 hours a month and $15 an hour, that adds $300, stretching payback to 8–9 months. The takeaway: a local model does not become cheap in a month or two; it pays off when privacy requirements are strict and volume is high.

## Security: local does not automatically mean safe

- **Access.** Who connects to the server and which documents they see: restrict it by role.
- **Logs.** Record who asked what, but remember the log itself is confidential.
- **Source.** Download models only from the developer's official page or a trusted catalogue.
- **Updates.** Keep the software and operating system up to date.
- **Backups.** Keep a copy of the settings and the internal knowledge base.

## Rollout steps

- **Step 1.** Pick one task and one metric, for example "sort requests into 5 categories with accuracy above 90%".
- **Step 2.** Try a 7–8 billion parameter model on a computer you already own.
- **Step 3.** Compare it with a cloud model on 30 real examples.
- **Step 4.** If the result is good enough, plan the server purchase and security rules.
- **Step 5.** Run it for a month and measure accuracy and whether staff actually use it.

If the model must act on its own rather than just answer (write to the CRM, send messages), it is already an agent; see [AI agents for business](/en/blog/ai-agent-for-business/). To experiment with Google's models, see [Google AI Studio](/en/blog/google-ai-studio-for-business/).

## How the model "knows" your documents

A local model does not know your prices, procedures and contracts by itself. Retraining it is expensive and complex, so businesses usually use another method: documents are split into chunks, and when a question comes in, the system finds the 3–5 most relevant chunks and passes them to the model together with the question. The model writes its answer based on those texts.

This approach has three advantages. First, when a document changes, you update the knowledge base, not the model. Second, the source is shown under the answer, so an employee can check it. Third, even a small model answers far more accurately about your own documents.

Quality, however, depends on how tidy the documents are. If there are two different outdated procedures on one topic, the model will quote both. Clean the base before launch: remove outdated files and give each document a date and an owner.

## Questions and answers

### Is a local model free?

The model file is often free to download, but the computer, electricity and IT time cost money. Also check that the licence allows commercial use.

### Will it run on an ordinary office computer?

A small model (3–8 billion parameters, 4-bit) runs on a computer with 16 GB of memory, but more slowly. That is enough for one employee's experiments; a whole team needs a dedicated server.

### Does a local model understand Uzbek?

Many open models understand Uzbek but make mistakes when writing it. A person should always check customer-facing text, or use a stronger model for that task.

### Which is safer: a local model or a cloud business plan?

With a local model data never leaves, but you organise the protection yourself. With a cloud business plan the provider protects it, but the data is sent to them. The choice depends on the type of data and your team's capabilities.

## Conclusion

A local AI model is useful for confidential data, closed networks and large volumes of simple requests. For complex tasks and quality writing, cloud models are usually stronger, so many businesses are best served by a hybrid approach. If you want to see how AI and advertising can work together for you, book a free audit with Level Marketing.

## More on this topic

- [AI and the law in Uzbekistan: what business owners need to know](/en/blog/ai-law-uzbekistan-business/)
- [AI agents for business: what they are and how they work](/en/blog/ai-agent-for-business/)
- [Customer database and personal data in Uzbekistan: a guide](/en/blog/customer-database-personal-data-uzbekistan/)
