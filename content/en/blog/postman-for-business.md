---
title: Postman explained: test an API request before you pay
description: What Postman and an API are in plain words, the free plan and prices (as of December 2026), testing Telegram sendMessage and a CRM webhook, token safety.
date: 2026-12-13
slug: postman-for-business
type: article
tags: Postman, API, webhook, Telegram bot, integration
key: postman-biznes-uchun
rubric: biznes
---

Postman is a program that sends a request to an API and shows the answer: you manually test how one program "asks" another to do something. If an integrator says "we will connect your CRM and Telegram", Postman lets you check yourself that the connection really works. No coding is needed for that.

## What an API is, in plain words

An API is the set of rules by which one program talks to another. Picture a restaurant: you (the request) tell the waiter your order, he takes it to the kitchen and brings back an answer (a dish or "we do not have that"). A Telegram bot, a CRM, an ad account and a payment system all work through such a "waiter".

Every request has four parts:

- **address (URL)** — where the request goes;
- **method** — GET (fetch data) or POST (send data);
- **headers** — for example the access key;
- **body** — the data being sent.

The answer brings a status code and data. Postman helps you fill these four in as a form and read the answer.

## What Postman does

Postman is an API platform from Postman, Inc. The official site lists its parts: API Client (sending requests), collections and Collection Runner (running a set of requests in order), mock servers, monitors, Webhook Testing and more.

For an owner, marketer or no-code specialist the benefit is one thing: **isolating the "the connection is broken" problem without an integrator**. If the complaint is "the Telegram message does not arrive", Postman lets you check separately whether the Telegram server accepts the request (answer 200) or the problem is in your integration.

## Postman download: web and desktop

The Postman download page offers an app for Windows (Intel and ARM), macOS (Intel and Apple silicon) and Linux. There is also "Postman web", which runs in a browser: per the documentation most tasks can be done there, but some features exist only in the desktop app ([learning.postman.com](https://learning.postman.com/docs/getting-started/installation/installation-and-updates/)).

A simple rule: if you may install programs, take desktop; on a company PC where installation is blocked, use web. Download only from the official postman.com, never from other sites that rank for "Postman download".

The official pages say nothing separate about using it from Uzbekistan or paying from there. Start with the free plan and test your payment method yourself before upgrading.

## Price and AI as of December 2026

According to the official pricing page ([postman.com/pricing](https://www.postman.com/pricing/)):

| Plan | Price | AI credits | Who for |
|---|---|---|---|
| Free | $0 | 100 | one user, testing requests |
| Solo | $9/month (billed annually) | 400 a month | working faster with AI and automation |
| Team | $19 per user/month (billed annually) | 400 per user | teamwork, roles |
| Enterprise | custom | 800 per user (pooled) | large organisations |

The page offers a monthly/annual switch and the discount applies to annual billing — check the current amount on that page.

On AI: the page mentions "Agent Mode" (automating API workflows with AI), the Postman MCP Server and AI credits. Features change fast, so read the official page for what consumes credits on which plan. If the built-in AI is absent or limited, an external assistant such as ChatGPT, Claude or Gemini can sit next to it: ask it to explain how to build a request from an API's documentation. Just never give it tokens or customer data.

## Testing Telegram sendMessage in Postman

This is the best first exercise: no money, no risk, instant result. According to the official Telegram Bot API documentation ([core.telegram.org/bots/api](https://core.telegram.org/bots/api)) a message is sent with the `sendMessage` method.

1. Create a test bot through @BotFather and get its token ([How to create a Telegram bot: from BotFather to your first lead](/en/blog/create-a-telegram-bot/)).
2. Write "/start" to the bot from your own account — only then can the bot message you.
3. In Postman create a new request, method **POST**, address: `https://api.telegram.org/bot{{BOT_TOKEN}}/sendMessage`.
4. In Body choose JSON and enter: `{"chat_id": "{{CHAT_ID}}", "text": "Test: a new request arrived"}`.
5. Press **Send**. If the answer contains `"ok": true` and the message reaches your phone, the link works.

If you do not know the chat ID, message the bot and call the `getUpdates` method: the value is in `chat.id`. On collecting requests through a bot see [Collecting leads with a Telegram bot: a guide for business](/en/blog/telegram-bot-for-leads/).

## Testing a CRM or n8n webhook

A webhook is a rule: "when something happens, send the data to this address". For example, when an ad form is filled in, the data goes to your CRM or to an automation (n8n, Make).

Order of the test:

1. In the automation tool get the webhook address (in n8n, the Test URL of the Webhook node).
2. In Postman create a **POST** request, paste the address and put a sample lead in the body: `{"name": "Test", "phone": "+998900000000", "source": "test"}`.
3. Put the workflow in test-listening mode and send from Postman.
4. Did the data arrive? Did the next step (CRM card, Telegram message) fire?

This splits "the ad form does not work" into two questions: does the request reach the webhook, or does the break come later? More on these processes: [n8n explained: business automation, pricing and lead → CRM flow](/en/blog/n8n-for-business/), [Make AI agents explained: credits, lead routing and n8n](/en/blog/make-ai-agents-for-business/) and [Connect a Meta lead form to your CRM: 4 ways and a checklist](/en/blog/connect-meta-lead-form-to-crm/).

## Status codes: a table for a marketer

| Code | Meaning | What to do |
|---|---|---|
| 200 | success | the connection works |
| 400 | request built wrongly | check the JSON and field names |
| 401 | no access rights | the token is wrong or expired |
| 404 | address not found | wrong URL or webhook address (test and production differ) |
| 429 | too many requests | send more slowly and retry later |
| 500 | error on the server side | the problem is theirs — write to the integrator or the service |

The exact error text is often in the response body — read it too, not only the code. According to Telegram's official FAQ, do not send more than one message per second to a single chat, otherwise 429 errors begin ([core.telegram.org/bots/faq](https://core.telegram.org/bots/faq)).

## From Level Marketing's experience: a test request is like checking a number in a report

Level Marketing is a marketing agency in Tashkent; founder Aziz Mukhitdinov has worked in marketing for 6 years, the team has 25+ specialists and 30+ brands trust us. Every lead from an ad passes through a chain: form → CRM → manager's call. If one link breaks, ad budget is lost.

Hence a practical rule: when accepting an integrator's work, trust a test lead rather than the word "it works". If the test lead you sent from Postman appeared in the CRM and the manager received a notification, accept it. The rule of replying to a lead within 30 minutes depends on the speed of this chain; note how long a test request took to reach Telegram.

Another rule concerns ad numbers. Across our ad accounts the average cost per lead is $0.49 in clinics, $1.59 in education and $1.89 in B2B — these are lead-form ad numbers, not sales. If the ad account shows leads and the CRM does not, the first suspect is the webhook or the integration; find the cause with [Ads Manager leads don't match your CRM: 7 causes and a check](/en/blog/ad-leads-vs-crm-mismatch/).

Our own CRM has an AI assistant that checks the quality of sales calls and reminds the team about leads with no call. But checking a connection always starts with a test request sent by a person. If you want us to check your chain, [request a free audit](/en/request/).

## Security: what never to do with tokens

A token equals a password. Whoever knows a bot token can send messages in its name, and whoever knows a CRM key can see the customer database.

- Do not type the token by hand into the URL and body: use an **Environment** variable (`{{BOT_TOKEN}}`) and keep secret values in Postman Vault (the documentation calls them "vault secrets").
- Before sending a collection to another person, delete real token values or leave the variables empty.
- Store nothing in a public workspace; choose a private one.
- When sending an integrator a screenshot, cover keys in the URL and headers.
- If a token leaks, reissue it at once (`/revoke` in BotFather) — the old one stops working.
- For tests do not use customers' real numbers; put in an invented one.

Turn on 2FA in your Postman account and tie it to a company mailbox.

## Who needs Postman

| Situation | Needed? |
|---|---|
| Accepting an integrator's work | yes, for test requests |
| A marketer setting up Make / n8n | yes, to check webhooks and APIs |
| An SMM who only works with Instagram content | no |
| An owner who does not code but talks to a developer | yes, 30 minutes of learning is enough |

## Questions and answers

### Is Postman free?

Yes, the Free plan costs $0 and gives 100 AI credits; teamwork and advanced features are on paid plans. The contents may change, so check postman.com/pricing.

### Does Postman work online?

Yes, there is Postman web for the browser. Per the documentation some features exist only in the desktop app, so install it for full capability.

### Why Postman if I have a developer?

The developer writes the code and you check the result independently. Test requests quickly answer "what broke" and show the integrator the exact error.

### What is "Postman PAT"?

PAT is usually read as "personal access token", a personal access key. Treat it like a password: do not paste it in a chat, a screenshot or a public collection. Check in Postman's documentation which key you actually need.

## Conclusion

Postman replaces trust in an integrator's words with a check. Once you have tested Telegram sendMessage and a webhook, an API stops being mysterious. Protect tokens, work in test mode and verify the whole chain.

## More on this topic

- [n8n explained: business automation, pricing and lead → CRM flow](/en/blog/n8n-for-business/)
- [Telegram CRM integration: what to send, how, and how fast](/en/blog/telegram-crm-integration/)
- [Make AI agents explained: credits, lead routing and n8n](/en/blog/make-ai-agents-for-business/)
