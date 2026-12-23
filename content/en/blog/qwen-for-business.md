---
title: Qwen AI for business: free chat, open models, limits
description: Qwen AI by Alibaba as of December 2026: chat and API prices, Uzbek and Russian quality, open models, a token cost calculation and prompts for Uzbekistan.
date: 2026-12-10
updated: 2026-12-23
slug: qwen-for-business
type: article
tags: Qwen, AI chatbot, Alibaba, AI for business, open models
key: qwen-biznes-uchun
rubric: biznes
---

Qwen AI (pronounced "chwen") is the AI chatbot and model family from China's Alibaba: a chat at chat.qwen.ai plus language models of the same name, some of them released with open weights so you can run them on your own server. Whether the chat works from Uzbekistan and how well it writes Uzbek cannot be promised, so test it yourself with the five-task check below.

## What Qwen AI is and who makes it

Qwen is the model brand of Alibaba's team. It has three faces: a chat in the browser and apps (chat.qwen.ai), a paid API through Alibaba Cloud, and open models on Hugging Face. They are different products with different prices, privacy and abilities.

As of December 2026 the chat page shows a model selector with Qwen3.7-Plus and an automatic mode. You need to sign up and accept the terms. The chat has a free mode, and the official app also sells paid levels (prices below).

Qwen3.7-Plus is a closed model: its weights are not published and it is reached through Alibaba Cloud Model Studio. The open line is separate. For example Qwen4-35B-A3B on Hugging Face is released under the Apache 2.0 licence, and its model card carries an update dated 7 December 2026.

## Does Qwen AI work in Uzbek and Russian

Qwen answers in any language, but Uzbek quality cannot be guaranteed. The Qwen4-35B-A3B model card does not name Uzbek. Russian results are usually better, but test that too: quality shifts with every model update.

A simple five-task test, with the output shown to a native Uzbek speaker:

- a 3-line Instagram post about your product
- two replies to the objection "too expensive"
- a 4-line Telegram announcement
- a client letter translated from Russian into Uzbek
- a short summary of a price table

Score each from 1 to 5. If the average is below 4, use Qwen for Russian and English work (analysis, tables, code), not for Uzbek client text. A human should read anything that goes to customers; see [AI translation for business](/en/blog/ai-translation-for-business/) for more.

## How much Qwen AI costs: chat, API and open models

The chat has a free mode, and the official app sells Lite ($4), Plus ($19) and Pro ($99) levels ([App Store](https://apps.apple.com/uz/app/id6757738627)). The API is paid separately. Alibaba Cloud's documentation lists Qwen3.7-Plus in the Singapore (International) scope at $0.40 per million input tokens and $1.60 per million output tokens for inputs up to 256K tokens. The context window is 1 million tokens.

| Route | Price (December 2026) | Best for |
|---|---|---|
| chat.qwen.ai and app | free mode; in the app Lite $4, Plus $19, Pro $99 | one user, trials |
| Alibaba Cloud API (Qwen3.7-Plus) | $0.40 input / $1.60 output per 1M tokens | developers, automation |
| Open models (Hugging Face) | Apache 2.0 licence, but the server is yours | sensitive data, technical team |

Sources: [Alibaba Cloud Model Studio](https://www.alibabacloud.com/help/en/model-studio/qwen3-7-plus), [Hugging Face Qwen](https://huggingface.co/Qwen).

### API cost: an illustrative example

A shop needs descriptions for 200 products. Each uses about 500 input tokens (product data and instructions) and 400 output tokens. Total: 100,000 input and 80,000 output tokens.

The sum: 0.1M × $0.40 = $0.04; 0.08M × $1.60 = $0.128. About $0.17 in all. This is an illustrative example; real token counts depend on text length. The main cost is not the model but your time checking the output. A full breakdown is in [what AI costs a small business](/en/blog/ai-costs-for-business/).

## Three business tasks in Uzbekistan

Do not give Qwen "everything"; give it a defined task. Copy-ready prompts follow.

### 1. A product post for Telegram

```
You are an online shop content manager. From the data below write
a 4-line announcement for a Telegram channel: name, 2 benefits,
price, and at the end "Order: [link]". Data: [paste].
Do not add facts that are not given. If data is missing, ask.
```

### 2. A digest of a long document

A 1-million-token window lets you load a long contract, catalogue or report into one conversation. Prompt: "Make a table of the 10 cheapest and 10 most expensive items in the catalogue and give the row number for each." The row number makes checking easy.

### 3. Reading Russian and English sources

Useful for quickly working through public market pages or technical documentation. Check the output with the rules in [competitor analysis with AI](/en/blog/ai-competitor-analysis/): ask for a link behind every fact.

### Bonus: customer objections

For a sales team: "Here are 10 common objections. For each write two replies: a short one (2 sentences) and a story one. Do not promise discounts." Salespeople edit the draft so the tone sounds natural. The foundation is in [handling objections](/en/blog/handling-objections/).

## From Level Marketing's experience: choosing AI by task

Level Marketing is a marketing agency in Tashkent, three years old. We have managed more than $600,000 in Meta ad budgets, and the team has 25+ specialists.

Our rule on AI is simple: pick the model for the task, not from a ranking. We transcribed about 3,000 of our own ad videos and compared hook rate, hold rate and lead cost; that analysis is where our rules on video length and the first seconds come from. When a model makes a mistake, the mistake turns into a number, so we check every conclusion against the raw data in the ad account.

What follows for you:

- Test a new model, Qwen included, on five tasks from your own work before you roll it out.
- AI writes text, but the question "what should a lead cost" is answered by your ad account. Across our ad accounts the average lead cost is about $1.59 in education and about $0.49 in clinics (Meta lead-form ads, up to November 2026). These are ad numbers, not sales.
- Our own CRM has an AI assistant that checks the quality of sales calls and reminds the team about leads with no call. AI does not replace people; it tightens control: every lead and every call is visible, and the manager relies on numbers, not feelings.

If you want AI and advertising set up together, [leave a request for a free audit](/en/request/). For the advertising basics, read [what is a lead](/en/blog/what-is-a-lead/) too.

## Privacy: what not to type into Qwen

Qwen is a service of a Chinese company, and your data is handled under its terms. The hard rule: do not paste customer lists, phone numbers, contracts, purchase prices or financial reports into the chat. For sensitive work use the checklist in [AI and data privacy](/en/blog/ai-data-privacy/), and for the legal side see [AI and the law in Uzbekistan](/en/blog/ai-law-uzbekistan-business/).

Open models can solve this: they run on your server and data does not leave it. But they need a powerful graphics card (GPU) and a technical specialist. For a small business it is usually cheaper to split the work: non-sensitive tasks in the chat, sensitive ones in a service with a clear contract and guarantees.

## Who Qwen suits and who it does not

| Situation | Decision |
|---|---|
| Analysis in Russian/English, tables, code | worth a try |
| Uzbek text for customers | only with human editing |
| Client base, contracts, prices | keep out of the chat |
| Descriptions for hundreds of products | via API with checks |
| Running on your own server | open model plus a technical team |

To compare with other tools see [AI tools comparison for business](/en/blog/ai-tools-comparison/). If you plan to work through an API, read [using AI through an API](/en/blog/ai-api-for-business/).

## Questions and answers

### Is Qwen AI free?

The chat has a free mode, and the official app sells Lite ($4), Plus ($19) and Pro ($99) levels ([App Store](https://apps.apple.com/uz/app/id6757738627)). The API is paid: for Qwen3.7-Plus $0.40 per 1M input and $1.60 per 1M output tokens (Singapore, International, December 2026).

### Does Qwen work in Uzbekistan?

The page sometimes shows a message that the current system is not supported and does not list regions. There is no guarantee for Uzbekistan: open chat.qwen.ai yourself and read the terms before entering any data.

### What is Qwen 4?

Qwen4 is a newer model family on Hugging Face, for example Qwen4-35B-A3B with an Apache 2.0 licence and a 1-million-token context. It is an open model for developers, not a separate consumer app.

### Will Qwen replace ChatGPT?

Not always. Compare on one task: the method in [ChatGPT or Gemini](/en/blog/chatgpt-or-gemini-for-business/) works for Qwen too, with the same prompt and the same scoring.

## Conclusion

Qwen is an interesting and inexpensive option, especially for Russian and English analysis, long documents and bulk work through the API. Uzbek quality and access from Uzbekistan are not guaranteed, and confidential data should stay out of the chat. If you want to see how AI can fit into your advertising, that is what Level Marketing's free audit is for.

## More on this topic

- [AI tools comparison for business: which tool for which task](/en/blog/ai-tools-comparison/)
- [Using AI through an API: tokens, integrations and cost control](/en/blog/ai-api-for-business/)
- [AI and data privacy: what never to paste and which plan to use](/en/blog/ai-data-privacy/)
