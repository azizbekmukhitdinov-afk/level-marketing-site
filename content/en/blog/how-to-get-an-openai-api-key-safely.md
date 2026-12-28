---
title: How to get an OpenAI API key safely and control spend
description: How to get an OpenAI API key safely: account to project key in six steps, a hard monthly limit, auto-recharge, safe storage and what to do after a leak.
date: 2026-12-27
slug: how-to-get-an-openai-api-key-safely
type: article
tags: OpenAI, API key, security, artificial intelligence
key: chatgpt-api-kalitini-olish-va-xavfsiz-saqlash
rubric: biznes
cohort: biz3
---

To get an OpenAI API key, create an API platform account, add credit, create a project key and store it in an environment variable or password manager. A ChatGPT subscription does not pay for the API. The key is a password that spends your money, so never leave it without a limit and monitoring.

## API key versus ChatGPT subscription

The app subscription and the API are billed separately: API usage is charged against your balance. The key lets your program (a bot, sheet or n8n) send requests to a model. For the general idea see [what an API key is](/en/blog/what-is-an-api-key/).

Uzbekistan is on [OpenAI's supported countries list](https://developers.openai.com/api/docs/supported-countries) as of December 2026. Check on the payment page whether your card is accepted.

## Steps to get the key

It takes a few minutes.

1. Sign up at platform.openai.com and turn on two-factor protection.
2. Create a project, for example "Telegram bot".
3. Add credit under Billing. OpenAI's help pages list a $5 minimum purchase with $10 as the default; confirm in the payment window.
4. On the API Keys page create a project key, narrow its permissions and set an expiry date if possible.
5. Move the key straight into a password manager or server settings.
6. Test with a small request and check spend on the Usage page.

According to [OpenAI help](https://help.openai.com/en/articles/8264644-how-can-i-set-up-prepaid-billing) (as of December 2026): purchased credits expire after one year and are generally not refundable, so do not overfill. Auto-recharge may be switched on during setup; turn it off if you do not want it.

## Capping spend

Alerts alone do not stop traffic, so set a hard limit. [OpenAI's guidance](https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety) is to set a monthly limit for the organisation or project and enable hard enforcement. It can block legitimate requests, and spend may slightly exceed it because enforcement is not instant.

| Measure | Protects against |
|---|---|
| Hard monthly limit | a big bill after a leak |
| Separate key per project | one problem breaking everything |
| Narrow permissions | unwanted actions |
| Expiry date | a forgotten old key |
| IP allowlist (with a server) | use from other machines |

Illustrative example for a small firm: a $20 monthly limit, an alert at 70% and a weekly look at Usage.

## Where to keep it

A key does not belong in code or a spreadsheet cell. Use the `OPENAI_API_KEY` environment variable on servers and computers, a password manager for teams and credentials in n8n. Never embed it in a browser or mobile app, because users can read it. Send requests through your own server.

Do not share one key. OpenAI does not support sharing: invite each person as a member and give them their own. For team passwords a tool such as [Bitwarden](/en/blog/bitwarden-for-business/) works.

## Estimating cost in advance

Models count text in tokens, with input and output priced separately, so a long instruction and chat history are paid for again on every request. Monthly cost = requests × (input tokens × input price + output tokens × output price). Illustrative example: 2,000 requests with about 1,000 input and 300 output tokens make 2 million input and 600,000 output tokens. Multiply by your model's official prices and add a margin.

## From Level Marketing's experience: a key is money and customer data

Level Marketing is a marketing agency in Tashkent with three years on the market, more than 25 specialists and over 200 projects. We have managed more than $700,000 of ad budgets, so we treat payment access seriously.

We suggest one register where every access has an owner, a limit and a switch-off date. When an employee or freelancer leaves, revoke those keys the same day. If customer phone numbers reach a bot using the key, the matter is no longer just cost but personal data too.

Our CRM has an AI assistant that checks sales calls; with any AI connection a person should know what is sent to the model. To review your ads and automation chain, [request a free audit](/en/request/).

The owner of that register should read through it once a month.

## If the key leaks

Act at once.

1. Create a new key on the API Keys page, swap it into your programs and revoke the old one.
2. Look for unfamiliar spend on the Usage page.
3. Find where it was exposed (GitHub, chat, screenshot) and remove it, but revoke regardless.
4. Report suspicious activity to OpenAI support without sending the full key.
5. Record the cause and fix the rule.

## Common mistakes

Uploading the key with code to GitHub, using one key everywhere, leaving auto-recharge uncapped, handing a freelancer your personal key. Add the freelancer to a project and remove them afterwards. For tokens and costs see [using AI through an API](/en/blog/ai-api-for-business/).

## Questions and answers

### Is the key free?

Creating it is free; requests are paid from your balance.

### Will the key be shown again?

Save it right after creation; if lost, create a new one.

### Can I use the key to run ChatGPT itself?

No, the key is for programs. The ChatGPT app has its own subscription.

### Is there a free alternative?

For trials, try [a free Gemini API key](/en/blog/how-to-get-a-free-gemini-api-key/).

## The short version

A separate project, narrow rights, a hard limit and safe storage close most risks. If you are unsure which process to automate first, start with a free audit.

## More on this topic

- [What is an API key: how to get one and keep it safe](/en/blog/what-is-an-api-key/)
- [Using AI through an API: tokens, integrations and cost control](/en/blog/ai-api-for-business/)
- [What AI costs a small business: seats, API and hidden costs](/en/blog/ai-costs-for-business/)
