---
title: How to get a free Gemini API key and test it safely
description: How to get a free Gemini API key in Google AI Studio: the steps, a first request, free tier limits and an important warning about how your data is used.
date: 2026-12-27
slug: how-to-get-a-free-gemini-api-key
type: article
tags: Gemini, API, artificial intelligence, free tools
key: gemini-api-ni-bepul-sinab-korish
rubric: biznes
cohort: biz3
---

To get a free Gemini API key, sign in to Google AI Studio with your Google account, create a key on the API Keys page, store it in an environment variable and send a first request. The free tier limits your requests, and data sent through it may be used to improve Google's products.

## Who can use it

Uzbekistan is on [Google's list of available regions](https://aistudio.google.com/docs/available-regions). Under the [terms of service](https://aistudio.google.com/docs/terms) you must be 18 or older to use the API and may not build products aimed at minors (as of December 2026).

## Getting the key

No code is needed, and the key appears within minutes.

1. Go to aistudio.google.com and read the terms.
2. On the API Keys page press **Create API key**. New users get a default Google Cloud project.
3. A new key can take about a minute to activate, so if you get a 401 at once, wait.
4. Save the key in a password manager.
5. Set the `GEMINI_API_KEY` environment variable on your computer.

According to the [key guide](https://aistudio.google.com/docs/api-key), new AI Studio keys are restricted to the Gemini API by default. Old unrestricted keys may be rejected.

## Your first request

If you do not code, ask the model a question in the AI Studio window first. To try the API, copy the `curl` example from the [official quickstart](https://aistudio.google.com/docs/get-started), which shows the current endpoint and model name. Model names change, so do not take them from old articles.

A request has three parts: the address, the key in a header and a body with model and text. A 401 points to the key, a 429 to a limit.

## Free tier limits

Limits are counted three ways: requests per minute, input tokens per minute and requests per day. Exceeding any one returns an error. The [documentation](https://aistudio.google.com/docs/rate-limits) says limits apply per project, not per key, and the daily counter resets at midnight Pacific time.

Exact figures depend on the model and change, so read them on the limits page in AI Studio. Some models are not available on the free tier.

| Task | Is the free tier enough |
|---|---|
| Learning and trials | often yes |
| Internal drafts | possibly, if data is not sensitive |
| Customer-facing bot | risky: limits and data terms |
| Large batch processing | no, use a paid mode |

## An important data warning

In unpaid mode, prompts and replies may be used to improve Google's products and models and may be read by human reviewers. The terms say not to submit confidential or personal information. So do not send customer names, phones, contracts or financial figures through a free key.

A project with billing attached runs on different terms, so read the current [version](https://aistudio.google.com/docs/terms). On personal data see [customer database and personal data](/en/blog/customer-database-personal-data-uzbekistan/).

## A three-day trial plan

Do not waste requests. On day one pick a single task and collect 10 real examples without personal data. On day two run them with one instruction and mark each answer usable, needs editing or unusable. On day three improve the instruction once and repeat the same examples. Track the usable share, editing time, factual errors and limit errors, then decide whether to pay.

## From Level Marketing's experience: start with a safe task

Level Marketing is a marketing agency in Tashkent with three years of work, more than 30 brands and over 200 projects.

We advise using a free key first on tasks without customer data: ad copy variants, a draft FAQ, a simpler internal instruction. We transcribed and analysed about 3,000 of our own ad videos, and the lesson carries over: pick a high-volume repetitive task first and measure the result.

To tie a trial to sales, turn it into numbers: hours saved and quality of answers. To see what in your advertising and processes deserves automation, [request a free audit](/en/request/).

For instance, a learning centre could first draft answers to ten public questions about its courses: no personal data is involved and an administrator can check the result in one sitting.

## When to move to paid

Consider it at any of three signs: frequent 429 errors, a need for customer data, or a bot going commercial. Before switching, set budget alerts and calculate the price from the official page. The overall cost structure is in [what AI costs a small business](/en/blog/ai-costs-for-business/).

If a key leaks, create a new one, put it in your programs, confirm it works, disable the old one and check spend.

## Questions and answers

### Do I need a card for a free key?

The free tier does not require billing, although some projects may need verification.

### Does the app subscription include the API?

The app and the API are separate products with their own terms and billing.

### Can I share the key with my team?

Give each person their own key or route through a shared server; never paste keys into chat.

### Does it work with n8n?

Yes, connect it as a chat model, as in [a Telegram AI bot with n8n](/en/blog/how-to-build-a-telegram-ai-bot-with-n8n/).

## The short version

A free key is good for learning, not for secrets or a production bot. Start small and read limits and terms. A free audit can show which process to tackle first.

## More on this topic

- [What is an API key: how to get one and keep it safe](/en/blog/what-is-an-api-key/)
- [What AI costs a small business: seats, API and hidden costs](/en/blog/ai-costs-for-business/)
- [ChatGPT or Gemini: which AI should your business use?](/en/blog/chatgpt-or-gemini-for-business/)
