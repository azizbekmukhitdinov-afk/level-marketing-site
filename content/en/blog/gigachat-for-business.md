---
title: GigaChat for business: Sber's AI, plans and access
description: What GigaChat is, how Sber's API plans changed in December 2026, and whether it is reachable from Uzbekistan. Russian-language prompts and a token cost example.
date: 2026-12-10
updated: 2026-12-24
slug: gigachat-for-business
type: article
tags: gigachat, sber, ai tools, russian language, business
key: gigachat-biznes-uchun
rubric: biznes
---

GigaChat is a Russian-language AI made by the bank Sber: a web chat, Telegram and VK bots, and an API for developers. For a business it helps with Russian text, document analysis and scripts. But as of December 2026 the API rules have changed sharply, and outside Russia sign-in requires a Russian IP address and a Sber ID.

## What GigaChat is and who makes it

GigaChat is Sber's own family of models: Lite, Pro, Max and the newer GigaChat 3 Ultra. Sber's materials say the chat can write text, generate images and work with code; sign-in goes through Sber ID, and you need not be a bank customer ([Sber knowledge base](https://developers.sber.ru/help/gigachat/)). The knowledge base itself warns that GigaChat can make mistakes and answers should be checked.

A side note: people searching "gigachat ai" often land on "gigachad", an internet meme. It is something else entirely; we write about Sber's product.

## GigaChat plans in December 2026: what changed

This is the most important part, because older articles are out of date. Sber's official plan pages say ([plans for individuals](https://developers.sber.ru/docs/ru/gigachat/tariffs/individual-tariffs), updated 2 December 2026):

- after 1 November 2026 new packages cannot be bought; work with GigaChat models is offered on the cloud.ru platform;
- individuals get a free freemium mode: 365,000,000 tokens in total, namely 250 million for Lite, 40 million for Pro, 25 million for Max and 50 million for GigaChat 3 Ultra, each valid for 12 months, in a single stream;
- existing packages keep working until they expire or run out; nothing is switched off early.

For legal entities ([plans for companies](https://developers.sber.ru/docs/ru/gigachat/tariffs/legal-tariffs), 4 December) the page says that since 1 November current clients have only pay-as-you-go billing, and new corporate clients cannot be connected. The old API address works until 24.12.2026; after that use api.giga.chat.

| Who you are | What is possible in December 2026 |
|---|---|
| New company | cannot connect to Sber's API directly, go through cloud.ru |
| Current corporate client | pay-as-you-go only |
| Individual | free freemium, no new packages |
| Ordinary user | the giga.chat web chat with Sber ID |

## How much does the GigaChat API cost

Under Sber's own rates (current corporate clients only), 1,000 tokens including VAT cost: Lite 0.065 ₽, Pro 0.5 ₽, Max 0.65 ₽. Asynchronous mode is half the price: 0.0325, 0.25 and 0.325 ₽. The minimum charge is 600 ₽ a month if you use the service. New clients should read prices in the cloud.ru catalogue; we do not quote them from reviews, because the figures differ between sources.

## Does GigaChat work from Uzbekistan

Do not count on it with an ordinary connection: the [official FAQ](https://giga.chat/help/articles/faq) says a Russian IP address and a Sber ID are required outside Russia. Sber ID is tied to a phone number, and no official source says whether +998 numbers are accepted. Uzbek language support is not announced either.

The rule: do not assume it "works". Open the web chat, register with your own number and send one prompt. If it fails, leave the tool out of your plan. Building a process on a VPN login is risky: one day it will close.

## From Level Marketing's experience: tying AI to advertising

We are a marketing agency in Tashkent: 3 years in business, more than 200 projects and over $700,000 of ad budgets managed in Meta accounts. Our team has 25+ specialists in targeting, SMM, video and analytics. We use AI in real work: we transcribed about 3,000 of our own ad videos and compared hook rate, hold rate and lead cost, which is where our rules on hooks and video length come from.

Our own CRM also has an AI assistant: it checks the quality of sales calls and reminds the team about leads with no call. That gave us the main lesson for choosing a tool: name the specific failure in your process first, then look for a tool.

A Russian-language tool makes sense when your customer writes in Russian. Averages across our ad accounts (lead-form ads, all periods to November 2026; ad numbers, not sales):

| Niche | Average cost per lead |
|---|---|
| Education | $1.59 |
| Clinics and medicine | $0.49 |
| Furniture and interior | $4.39 |
| Electronics stores | $0.39 |

The conclusion: lead cost falls through the offer, the language and reply speed. We reply to a lead within 30 minutes. We wrote about the language choice in [Which language should your ads use: Uzbek, Russian or both](/en/blog/ad-language-uzbek-or-russian/). To go through your ads and AI tools together, [leave a request](/en/request/) for the free audit.

## Three business tasks for GigaChat

**1. A product description in Russian.** Prompt: "You are a content manager at an online shop. From five specifications write a description: 60-80 words, three benefits, one question at the end. Do not invent specifications. Specifications: [list]." Requiring it to use only your list lowers the risk of invention.

**2. A Reels script.** Sber's materials say GigaChat writes scripts for reels and videos. Prompt: "A 30-second reels script: a question hook at second 3, an example until second 23, a link to the request form at the end. Topic: [topic]." A person, not machine translation, should adapt the result into Uzbek: [AI translation for business: Uzbek, Russian and English texts](/en/blog/ai-translation-for-business/).

**3. Condensing a long document.** Paste a 10-page Russian proposal: "Put the terms, amounts, deadlines and risky clauses in a table." Show a contract to a lawyer before signing and remove personal data first.

## Calculation: how many tokens 1,000 descriptions use

An illustrative example. A shop prepares 1,000 product descriptions at about 700 tokens each (input and output together).

- 700,000 tokens in total. At the synchronous Lite rate (0.065 ₽ per 1,000): 700 × 0.065 = 45.5 ₽; in asynchronous mode 22.75 ₽.
- The free 250 million Lite tokens would cover roughly 357,000 such descriptions.
- At an assumed 150 soums per rouble, 45.5 ₽ ≈ 6,800 soums. The real cost is not the price but the checking: a person must read every text.

This applies to Russian text; calculating for Uzbek is pointless until you have tested the model. Other costs: [What AI costs a small business: seats, API and hidden costs](/en/blog/ai-costs-for-business/).

## Who it suits and who it does not

It suits a shop whose customers write in Russian, a manager who works with Russian documents and reviews, and an SMM specialist who needs a draft Reels script. It does not suit a company whose ads are in Uzbek and which handles confidential data. For a new company the API route through Sber is closed and cloud.ru's terms need separate study, so first spend two weeks drafting in the web chat.

## Access checklist

| Step | What you check | If it fails |
|---|---|---|
| 1 | giga.chat opens from a network in Uzbekistan | another tool |
| 2 | Sber ID opens with a +998 number | another tool |
| 3 | The same Russian prompt three times gives a stable answer | drafts only |
| 4 | If needed, a cloud.ru account opens and payment goes through | give up the API |

## How not to depend on one tool

Keep any AI tool replaceable, especially one with changing plans. Store prompts in a shared document, not only in chat history, note which model produced a text, and recheck the plan page monthly. If the tool closes or becomes unavailable, the team loses a day, not the process.

## Limits and privacy

- Sber is a Russian bank, so data is processed in that jurisdiction. Do not enter customers' phone numbers, passport data or contract details: [AI and data privacy: what never to paste and which plan to use](/en/blog/ai-data-privacy/).
- Sber itself advises checking answers; confirm a price or a law against its source.
- Packages and API addresses change fast (remember the 24.12.2026 date).
- The chat is declared free forever, but terms can change; do not tie a key process to the free chat alone.

## Questions and answers

### Is GigaChat free?

Sber's knowledge base says the web chat is free and unlimited. For the API, individuals get a free freemium allowance, but new paid packages have not been sold since November 2026.

### How do you connect the GigaChat API?

Current clients use api.giga.chat; new clients connect through the cloud.ru platform. See Sber's documentation for exact steps.

### What is GigaChat 3.5?

Secondary reviews mention GigaChat 3.5 Ultra on cloud.ru. We could not confirm it on an official page, so check the catalogue.

### Does GigaChat understand Uzbek?

We found no official statement. Test it on 10 sentences and have someone who knows Uzbek judge the result.

## Conclusion

GigaChat is strong on Russian-language text, but since November 2026 new API clients have moved from Sber to cloud.ru, and access from Uzbekistan is unconfirmed. Test the web chat, run a small pilot and calculate the cost. You can go through your Russian and Uzbek ad copy at Level Marketing's free audit.

## More on this topic

- [AI tools comparison for business: which tool for which task](/en/blog/ai-tools-comparison/)
- [YandexGPT and Alice AI for business: prices, API, limits](/en/blog/yandexgpt-alisa-for-business/)
- [AI hallucinations: why AI invents facts and how to check them](/en/blog/ai-hallucinations/)
