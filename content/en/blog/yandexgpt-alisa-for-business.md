---
title: YandexGPT and Alice AI for business: prices, API, limits
description: What YandexGPT and Alice AI are, what the Yandex Cloud API costs, and whether it works from Uzbekistan. Prompts for Russian-language tasks and a cost calculation.
date: 2026-12-10
slug: yandexgpt-alisa-for-business
type: article
tags: yandexgpt, alice ai, ai tools, russian language, business
key: yandexgpt-alisa-biznes-uchun
rubric: biznes
---

YandexGPT is Yandex's family of large language models, and Alice AI is the free chat assistant built on them, open at alice.yandex.ru. For a business its strength is Russian-language text and tasks around Yandex services. As of December 2026 we found no official confirmation that everything works from Uzbekistan, so test it yourself before building a process around it.

## YandexGPT and Alice AI: two names, one family

Alice AI is the interface for an ordinary user: a chat, text and image generation, plain-language explanations of documents. Yandex's own page calls it a free AI chat ([alice.yandex.ru](https://alice.yandex.ru/)). YandexGPT is the name for the models aimed at developers and companies: they run through an API in Yandex Cloud and you pay per token ([Yandex Cloud pricing](https://yandex.cloud/ru/docs/ai-studio/pricing)).

The names change fast. Several models live under them now: YandexGPT Pro 5.1, Alice AI LLM and its light Flash version. So we do not name a "best model": pick by task.

## How much does the YandexGPT API cost

The YandexGPT API is billed in roubles per 1,000 tokens, with input and output priced separately. Yandex Cloud's price page hit a captcha when we requested it automatically, so the figures below come from secondary reviews and are approximate: Alice AI LLM about 0.5 ₽ per 1,000 input and 1.2 ₽ output tokens, the Flash version 0.1 ₽ and 0.2 ₽, YandexGPT Pro 5.1 about 0.8 ₽. Reviews also mention a starter grant for new accounts. Open the official page before you commit.

| Model (secondary sources, December 2026) | 1,000 tokens in | 1,000 tokens out |
|---|---|---|
| Alice AI LLM Flash | ≈ 0.1 ₽ | ≈ 0.2 ₽ |
| Alice AI LLM | ≈ 0.5 ₽ | ≈ 1.2 ₽ |
| YandexGPT Pro 5.1 | ≈ 0.8 ₽ | ≈ 0.8 ₽ |

Recheck prices monthly: models change and old ones are switched off.

## Does YandexGPT work in Uzbekistan

The honest answer: we could not confirm it. A Yandex ID is created with a phone number, but we found no official statement on whether +998 numbers are accepted or whether Alice AI opens without restrictions from Uzbek networks. For the API, payment matters too: Yandex Cloud may require payment in roubles or an invoice to a legal entity, and whether an Uzbek card passes depends on your bank.

The rule: spend 10 minutes. Create an account, send one request, get as far as the payment step. If you get stuck anywhere, the tool is not for you. Do not train your team on a tool that "works for an acquaintance".

## YandexGPT vs ChatGPT: which to pick

In a YandexGPT vs ChatGPT comparison the answer depends on the task. For Russian-language shops, Russian reviews and Yandex Direct ad copy, YandexGPT makes sense. We have not tested its Uzbek quality; to compare it with ChatGPT use the test in [ChatGPT or Gemini: which AI should your business use?](/en/blog/chatgpt-or-gemini-for-business/).

| Criterion | YandexGPT / Alice AI | International chats |
|---|---|---|
| Russian | strong, knows local context | good |
| Uzbek | test it yourself | test it yourself |
| Free chat | yes (Alice AI) | yes, with limits |
| Link to Yandex services | yes | no |
| Payment from Uzbekistan | check | check |

## From Level Marketing's experience: choosing AI by ad numbers

We are a marketing agency in Tashkent: 3 years in business, more than 200 projects and over $700,000 of ad budgets managed in Meta ad accounts. We test AI on our own work: we transcribed about 3,000 of our own ad videos and compared hook rate, hold rate and lead cost. The lesson is simple: AI writes the text, but only an ad test shows which text works.

Before choosing a Russian-language tool, ask which language your customer writes in. Below are averages across our ad accounts (lead-form ads, all periods to November 2026). These are ad numbers, not sales.

| Niche | Average cost per lead |
|---|---|
| Education | $1.59 |
| Clinics and medicine | $0.49 |
| B2B and production | $1.89 |
| Electronics and tool stores | $0.39 |

A practical rule: AI makes writing cheaper, but lead cost falls through the right language, the right offer and fast replies. We reply to a lead within 30 minutes and present a monthly report in person in the client's office. We covered the language choice in [Which language should your ads use: Uzbek, Russian or both](/en/blog/ad-language-uzbek-or-russian/). To sort out the language and tool for your own ads, ask for the free audit: [leave a request](/en/request/).

## A 10-minute test: should you adopt it

Before paying, run four steps, each with a yes or no answer.

| Step | What you check | If no |
|---|---|---|
| 1 | Can you open a Yandex ID with a +998 number | another tool |
| 2 | Does the Alice AI chat open from an Uzbek network | forget the API too |
| 3 | Send one Russian prompt three times: is the result stable | risky even for drafts |
| 4 | Does the payment form accept your card | use only the free chat |

If all four pass, hand your team the tasks in the next section.

## Three concrete tasks for YandexGPT

**1. A customer reply in Russian.** Prompt: "You are a manager at a furniture shop in Tashkent. A customer wrote in Russian asking whether you deliver to Chirchiq and how much it costs. Reply in Russian in 3 sentences, politely; do not invent a price, say a manager will confirm it." The last phrase matters: the model must not make up a price.

**2. Review analysis.** Paste 30 reviews and ask: "Group the complaints into 5 themes, give the number of reviews for each and one recommendation." Remove names and phone numbers first. Add: "What should the owner do this week for each theme?" and you get a plan, not a list.

**3. Yandex Direct ad copy.** Put limits in the prompt ("headline up to 56 characters, text up to 81"): models often break them, so count by hand. We covered the platform in [Yandex Direct in Uzbekistan: when it helps and how to start](/en/blog/yandex-direct-in-uzbekistan/).

## Cost calculation: what 1,000 replies cost

An illustrative example. A shop has AI draft replies to 1,000 customer questions a month. Each request uses 600 input tokens (question and instruction) and 300 output tokens.

- At Alice AI LLM rates (≈ 0.5 and 1.2 ₽ per 1,000 tokens): input 600 × 0.0005 = 0.30 ₽, output 300 × 0.0012 = 0.36 ₽, about 0.66 ₽ per reply.
- 1,000 replies ≈ 660 ₽. At an assumed 150 soums per rouble that is about 99,000 soums.
- With the Flash version it comes to roughly 5 times less.

That is the API price only. A developer's time, setup and quality control are extra. For the whole picture see [What AI costs a small business: seats, API and hidden costs](/en/blog/ai-costs-for-business/).

## Who it suits and who it does not

It suits a shop whose customers write in Russian, a manager analysing Russian-language reviews and a marketer who uses Yandex Direct. It is not essential for a business whose ads are only in Uzbek or which handles confidential data. For a small team the cheapest route is two weeks in the free chat first, and only then thinking about the API.

## Limits and data safety

- Servers and laws are in another jurisdiction: do not enter customers' phone numbers, passport data or contract details. More in [AI and data privacy: what never to paste and which plan to use](/en/blog/ai-data-privacy/).
- A model can invent a fact; a person always checks the price, the deadline and the law.
- Alice AI's interface and plans change fast: check the official page.
- Only your own test tells you the Uzbek quality.

## Questions and answers

### What is YandexGPT 5.1 Pro?

A paid model in the YandexGPT family, connected through the Yandex Cloud API and billed per token. Check the official page for the latest model names.

### Is YandexGPT free online?

The Alice AI chat at alice.yandex.ru is presented as free. The API is paid; reviews mention a starter grant for new accounts, but check the terms on the site.

### How do you connect the YandexGPT API?

You need a Yandex Cloud account, a payment method and an API key. Do not send the key in a shared chat or leave it in plain code.

### Are Alice AI and YandexGPT the same thing?

Nearly: Alice AI is the chat for users, YandexGPT is the models and API for companies. Both sit in Yandex's ecosystem, but plans and rules differ.

### Can I write in Uzbek?

You can try, but we do not guarantee the quality. Translate 10 of your ad texts and have someone who knows Uzbek check them.

## Conclusion

YandexGPT and Alice AI are a logical addition for Russian-language tasks, but access from Uzbekistan and payment depend on your own test. First the 10-minute check, then a small pilot, then the cost calculation. If you want to go through your ad copy and language together, ask Level Marketing for the free audit.

## More on this topic

- [AI tools comparison for business: which tool for which task](/en/blog/ai-tools-comparison/)
- [GigaChat for business: Sber's AI, plans and access](/en/blog/gigachat-for-business/)
- [Using AI through an API: tokens, integrations and cost control](/en/blog/ai-api-for-business/)
