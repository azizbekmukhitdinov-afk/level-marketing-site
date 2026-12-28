---
title: OpenRouter explained: one API, many AI models, fees, setup
description: What OpenRouter is, how credits and fees work, free model limits, choosing a cheap model per task for a chatbot or n8n flow, and data policy settings.
date: 2026-12-11
slug: openrouter-for-business
type: article
tags: OpenRouter, AI API, n8n, chatbot, AI pricing
key: openrouter-biznes-uchun
rubric: biznes
---

OpenRouter is a service that gives access to hundreds of AI models (OpenAI, Anthropic, Google, DeepSeek and others) through one API key and one account. You top up credits, send a request and, when needed, change only the model name: the rest of your code stays. The model's owner sets the price and OpenRouter adds no markup on the model, but it charges a fee when you buy credits.

## What is OpenRouter and how it differs from a ChatGPT subscription

A ChatGPT or Claude subscription is a chat window for a person with a monthly payment. OpenRouter is made for programs: your chatbot, an n8n flow or an internal script sends a request to a model, and you pay for the tokens used. What a token is and how an API is billed we covered in [Using AI through an API: tokens, integrations and cost control](/en/blog/ai-api-for-business/); here we look only at what is specific to OpenRouter.

The core idea is one "door". Today you start with a cheap model; tomorrow, if quality falls short, you change only the model name in the code. You need no separate OpenAI, Anthropic and Google accounts, payments and keys.

## OpenRouter API key: connecting and the first request

After signing up you create a key (the OpenRouter API key). The service is compatible with the OpenAI library: only the address changes.

```
base_url = https://openrouter.ai/api/v1
Authorization: Bearer <OPENROUTER_API_KEY>
```

Model names are written as "company/model". The official documentation is at [openrouter.ai/docs/quickstart](https://openrouter.ai/docs/quickstart). Do not share the key or place it in code that customers can see: the key is tied to your credits. Keep it in a server environment variable.

On working from Uzbekistan: we found no official statement about OpenRouter's availability or payment methods from Uzbekistan. Whether the site opens and a payment goes through, test yourself on a free account. We do not say "it will definitely work".

## How you pay for OpenRouter and what the fee is

According to OpenRouter's official FAQ (as of December 2026):

| Question | Answer |
|---|---|
| Fee when topping up by card | 5.5%, minimum $0.80 |
| Fee when paying with crypto | 5%, no minimum |
| How it is charged | Added on top of the credit amount |
| Unused credits | Refundable within 24 hours; the fee is not refunded |
| Credit lifetime | May expire after one year |
| Model price | Per tokens, usually per 1 million |

Example: for $10 of credits by card, $10.80 is charged. With small top-ups the $0.80 minimum fee is noticeable, so top up for a whole month at once rather than $2 at a time. Check current terms in the [OpenRouter FAQ](https://openrouter.ai/docs/faq): fees can change.

There is also a BYOK ("bring your own key") option, where you connect your own provider key. Per the same FAQ, a paid account gets up to $25,000 a month without a fee, and 5% beyond that. A small business almost never needs it.

## Why a business with a chatbot or n8n flow uses OpenRouter

Three practical reasons:

1. **Switching a model is one line.** A cheap model for customer chat, a strong one for building a report.
2. **One account and one balance.** Bookkeeping is simpler and spending is visible in one place.
3. **A fallback.** The documentation says OpenRouter can handle fallbacks automatically: if one provider is down, the request may go to another. Read the documentation for set-up details; we promise no specific parameters here.

In the flow from [n8n explained: business automation, pricing and lead → CRM flow](/en/blog/n8n-for-business/), the "AI" block connects to exactly this address. Example: a lead arrives from the website, n8n sends it through OpenRouter to a cheap model, which classifies the lead ("hot", "cold", "spam"), and the result lands in the CRM.

## A cheap model for each task: an illustrative calculation

An illustrative example (prices approximate; see the real ones on openrouter.ai/models). We have a Telegram or website chat: 3,000 conversations a month, each with about 1,500 input tokens and about 300 output tokens.

- Input: 3,000 × 1,500 = 4.5 million tokens; output: 3,000 × 300 = 0.9 million tokens.
- A cheap small model (illustratively $0.15 input, $0.60 output per 1 million): 4.5 × 0.15 + 0.9 × 0.60 ≈ $1.2.
- A strong large model (illustratively $3 input, $15 output per 1 million): 4.5 × 3 + 0.9 × 15 = $27.

The difference is about 22 times. The rule: simple classification, short answers and translation go to a small model; complex analysis and long text go to a large one. Test the first option on 50 real conversations: if it is enough, do not pay for the large one.

| Task | Model class |
|---|---|
| Lead classification, spam filter | small, cheap |
| Customer answer from an FAQ | small, medium if needed |
| Analysis of a contract or report | large, a person checks |
| Shortening a long report | medium |

Cheap options such as DeepSeek are among the models; for the privacy side of that choice read [DeepSeek for business: API prices, privacy and 3 uses](/en/blog/deepseek-for-business/).

## OpenRouter free models: openrouter/free and limits

The searches "openrouter free models" and "openrouter/free" are about free testing. Per the official FAQ: an account without purchased credits gets 50 free-model requests a day; an account that has bought at least 10 credits gets 1,000 a day. "openrouter/free" is a router that picks a free model for you.

Free models are fine for tests, but we would not use them for a customer-facing chatbot: the list changes, speed and stability are not guaranteed, and the data policy of free models may differ (see below).

## From Level Marketing's experience: how we connect AI to a process

Level Marketing is a marketing agency in Tashkent, three years old: 25+ specialists, more than 200 projects, over $700,000 of ad budgets managed in Meta accounts. We work with ad numbers every day, so we test "model and price" the way we test ads: a small experiment, a measurement, then scale.

A practical conclusion about what works. We transcribed about 3,000 of our own ad videos and compared hook rate, hold rate and cost per lead. Our advice: simple, repeated tasks (cleaning and grouping text, answering typical questions) usually suit a cheaper model, while the strong one is for the final analysis. Test this on your own questions.

Our own CRM has an AI assistant too: it checks the quality of sales calls and reminds the team about leads with no call. Two of our rules carry over to working with an API:

| Rule | Why |
|---|---|
| Reply speed matters: we answer a lead within 30 minutes | An AI bot or classifier speeds up the first reply but does not replace a person |
| A person checks the result | Even if the model errs, wrong information must not reach the customer |

That is why we advise clients to start with a small pilot and then expand: spending is visible in advance and the risk is small. If you plan to connect AI to a chatbot or lead handling, we will go through the scheme together, [leave a request for a free audit](/en/request/).

## Data policy: how to set up privacy in OpenRouter

Per the official FAQ, by default OpenRouter records only metadata (time, model, token counts), and storing the text of requests and replies is enabled only with your consent. Consent earns a 1% discount on usage. But the main point is elsewhere: models are run by providers, so there are three categories:

- **ZDR (zero data retention):** the request and response are normally not stored after processing;
- **Safety Retention:** storage is possible only to prevent abuse, not for training;
- **Retention and Training:** under the provider's policy, data may be stored and used for training.

In the privacy settings or in guardrails you can pick "ZDR only". If no provider matches your settings, the request returns an error rather than going through silently. For client phone numbers, contracts and salaries, turn on "ZDR only" or do not send such data at all. Rules: [AI and data privacy: what never to paste and which plan to use](/en/blog/ai-data-privacy/).

## Launching OpenRouter in 6 steps

- **1.** Sign up and test the free models.
- **2.** Write the task down: what goes in, what comes out, how many requests a month.
- **3.** Pick 3 models: cheap, medium, strong.
- **4.** Give each 50 real examples and score the answers by hand.
- **5.** Top up the minimum for one month and put a limit on the key.
- **6.** Turn on the privacy setting (ZDR) and look at spending once a week.

## Who needs it and who does not

- **Needs it:** a chatbot, n8n, an internal script, a team that has to try several models.
- **Does not need it:** AI used only by people through a chat window (an ordinary subscription is enough); work with secret data when you cannot check the policy.
- **Cost control:** [What AI costs a small business: seats, API and hidden costs](/en/blog/ai-costs-for-business/).

## Questions and answers

### What is OpenRouter?

A service that gives access to hundreds of AI models through one API. The model's owner sets the price; OpenRouter charges a fee on credit purchases.

### Is OpenRouter free?

There are free models: 50 requests a day without buying credits, 1,000 a day after buying at least 10 credits (official FAQ). The other models are paid.

### Does OpenRouter work from Uzbekistan?

We found no official confirmation. Open an account and test site access and payment yourself.

### Is data sent through OpenRouter stored?

By default request text is not logged, but much depends on the provider. For confidential data turn on "ZDR only".

## Conclusion

OpenRouter is a single door where a model is easy to swap and cost is easy to control. The biggest gain is giving simple tasks to a cheap model. The order: a task, 3 models, 50 real examples, a small credit, ZDR. To plan how AI joins your process, use Level Marketing's free audit.

## More on this topic

- [Using AI through an API: tokens, integrations and cost control](/en/blog/ai-api-for-business/)
- [n8n explained: business automation, pricing and lead → CRM flow](/en/blog/n8n-for-business/)
- [What AI costs a small business: seats, API and hidden costs](/en/blog/ai-costs-for-business/)
