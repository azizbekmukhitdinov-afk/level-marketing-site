---
title: AI for a Telegram bot: code, builder or AI replies
description: AI for a Telegram bot has two meanings: writing the bot's code and a bot that answers with AI. Three routes in a table, token safety, cost per dialogue and a prompt.
date: 2026-12-12
slug: ai-for-telegram-bot
type: article
tags: telegram bot, AI, artificial intelligence, automation, BotFather
key: telegram-bot-uchun-neyroset
rubric: biznes
---

AI for a Telegram bot does one of two jobs: (a) it writes the bot's code or scenario for you, or (b) it answers customers inside a finished bot. The first needs only a chat assistant. The second also needs a knowledge base, a rule for handing over to a human and a protected token. Both routes and their costs in Uzbekistan are below.

## AI for a Telegram bot: two different meanings

People who search «AI Telegram bot» mean both things, and they work very differently.

**(a) AI helps you build the bot.** You tell a chat assistant «I need a bot with a menu, a price list and a request button», and it returns code or a scenario for a builder. The bot itself is simple: buttons, ready texts, a request form. The result is predictable and errors are rare.

**(b) The bot answers with an AI model.** A customer types a free question («how much?», «is there a slot tomorrow?») and the bot composes an answer from company data. It is convenient but riskier: the model may invent a price. The reasons are covered in [AI hallucinations: why AI invents facts and how to check them](/en/blog/ai-hallucinations/).

For most small businesses the right setup is mixed: a simple button bot (a), plus AI answers (b) only for non-standard questions, always with a hand-off to a human.

## How to create a Telegram bot with AI: 3 routes

| Route | Fits | Time | Control | Main risk |
|---|---|---|---|---|
| Bot builder (no code) | Buttons, request form, simple menu | 1–2 days | Medium | Plan limits of the platform |
| No-code automation + an AI step | Request → CRM → AI reply | 2–5 days | Good | Broken connections, pay per step |
| Code (written by a chat assistant) | Custom logic, own data | 3–10 days | Full | Leaked token, unattended server |

Rule of thumb: if the bot only does «press a button → get a text → leave a request», a builder is enough. If it must talk to internal systems, use automation steps or code. Builder criteria are in [No-code Telegram bot builders vs a custom bot: how to choose](/en/blog/no-code-telegram-bot-builders/), and automation is covered in [n8n explained: business automation, pricing and lead → CRM flow](/en/blog/n8n-for-business/).

## BotFather and the token: what Telegram's docs say

The first step is the same on every route. According to Telegram's official guide, a token is a string that authenticates your bot on the Bot API. To get one, you message @BotFather, send the `/newbot` command and follow the steps. The token can be revoked at any time through BotFather, and it should be stored like a password and shared with nobody ([core.telegram.org/bots/tutorial](https://core.telegram.org/bots/tutorial)).

Three rules follow:

- never post the token in a chat, in Google Docs or in a client group;
- when you ask an assistant for code, keep the token out of the prompt: leave a `BOT_TOKEN` variable in the code and set the value on the server;
- if the token leaks, issue a new one in BotFather straight away: the old one stops working.

For testing, create a separate test bot. Telegram's documentation also advises testing on another bot account so that the live bot is untouched ([core.telegram.org/bots/features](https://core.telegram.org/bots/features)).

## AI to write the bot's code: 7 prompts

Build prompts with [How to write prompts: role, context, task and format](/en/blog/how-to-write-prompts/). A sequence that works:

1. «You are a Telegram bot developer. Language: Python, library: aiogram or python-telegram-bot. I need a `/start` command, a 4-button menu and a request form (name, phone). First show the file structure.»
2. «Now write only `main.py`. Read the token from the `BOT_TOKEN` environment variable.»
3. «When a request arrives, send a message to my personal chat (ID in an environment variable).»
4. «Add a short comment to each function, I am not a programmer.»
5. «The bot will not start. Here is the error: … Explain the cause in plain words and give the corrected part.»
6. «What happens if the user types text instead of a phone number? Add error handling.»
7. «Give me the steps to put the bot on a server: virtual server, keeping it running, a log.»

What a human checks: whether each library function exists in the current version (models like outdated names), whether the request really reaches you, and who notices if the bot stops.

## From Level Marketing's experience: from the bot to the lead flow

Level Marketing is a marketing agency in Tashkent: 25+ specialists, more than 200 projects and over $700,000 of ad budgets managed in Meta accounts. For us a bot is one piece of the lead path, so the rules below rest on ad numbers, not on how neat the scenario looks.

Rule one: a bot must not lose leads. A lead should get a reply within 30 minutes, otherwise it cools down, and it was not cheap: across our ad accounts the average lead costs $1.59 in education, $0.49 in medicine and $4.39 in furniture and interior (ad numbers, not sales). If at night a bot leaves 3 of 10 requests unanswered at $1.59 per lead, you pay for the ad and the customer leaves. So the bot's first job is a fast confirmation and answers, its second is passing the request to a salesperson.

Rule two: put an AI responder next to the salesperson, not instead of one. In our own CRM an AI assistant checks the quality of sales calls and reminds the team about leads with no call. The takeaway for you: the bot collects the request, a human calls, and the system reminds you when no call happened. Remove any of the three links and the bot looks nice but does not sell.

Rule three: moving channel subscribers into a bot works as a tactic. How to build the link and the first message is in [Moving Telegram channel subscribers into your bot: step by step](/en/blog/move-channel-subscribers-to-telegram-bot/).

| Bot task | Who is responsible | Check |
|---|---|---|
| First reply | Bot | Reply time, text |
| Prices and terms | Bot, only from approved text | Weekly review |
| Call | Salesperson | A mark in the CRM |

We can check whether your bot loses requests in the free audit: [leave a request](/en/request/).

## AI replies in the bot: knowledge base and hand-off

For route (b), define exactly what the bot relies on. The most reliable scheme: you provide 20–40 question-and-answer pairs and a price table, the model answers only from that text, and if there is no answer it says «I am passing this to a manager».

A sample system instruction:

```
You are the customer assistant of [company]. Answer only from the knowledge base below.
If the base has no answer or the customer complains, write: «A manager will message you within 30 minutes» and pass the question to the manager.
Never invent prices, deadlines or discounts.
Keep answers to 3 sentences. Reply in the customer's language (Uzbek or Russian).
```

Triggers for a human hand-off: words like «complaint», «refund», «payment», a phone number in the message, two «I did not understand» in a row. If customer phones and contracts could reach the model, read [AI and data privacy: what never to paste and which plan to use](/en/blog/ai-data-privacy/) first. A fuller scheme is in [A Telegram AI assistant: replying to leads 24/7](/en/blog/telegram-ai-assistant/).

## Cost per dialogue: an illustrative example

Cost depends on the number of tokens, so take the rate from the provider's official page and recalculate with your own figures. Illustrative example (not real prices):

- 600 dialogues a month, about 8 messages each;
- assume 150 soums of AI cost per dialogue: 600 × 150 = 90,000 soums;
- server or platform: 100,000 soums;
- total 190,000 soums, about 317 soums per dialogue.

If 40 of the 600 dialogues become requests and one of those becomes a sale, judge the bot by the profit from that sale, not by the token price. The biggest expense is usually not the bot but a lead left without a reply.

Mind Telegram's limit too: according to its official FAQ a bot can broadcast roughly 30 messages per second, with a paid mode for more ([core.telegram.org/bots/faq](https://core.telegram.org/bots/faq)). It matters for mass mailings.

## Table: step, tool type, what a human checks

| Step | Tool type | What a human checks |
|---|---|---|
| Scenario | Chat assistant | The menu matches the customer's path |
| Code | Chat assistant or builder | Token, requests arrive |
| Knowledge base | Spreadsheet + AI | Prices and terms are correct |
| Replies | AI model | Read 20 dialogues a week |
| Launch | Server or platform | An alert if the bot stops |

## Where AI gets it wrong

- It writes outdated or non-existent library functions: run the code and test it.
- Its Uzbek can be clumsy or mixed with Russian: test with 10 real questions.
- Instead of «I do not know» it makes something up: forbid answers outside the base.
- It «forgets» confidentiality: never feed phone numbers or payment data to the model.

Call a specialist when the bot connects to a CRM, payments or accounting software, handles hundreds of dialogues a day, or stores customer data that must be kept lawfully.

## Questions and answers

### What is an AI bot in Telegram?

It is a bot that answers a customer's free-form question through an AI model, not only with buttons. It works best with a knowledge base and a hand-off to a human.

### Is AI enough to create a Telegram bot?

For a simple button bot, yes: you ask for the code and test it. If you need a server, token protection and a CRM link, show the result to a specialist at least once.

### Is there a free AI for a Telegram bot?

Many tools have a free tier, but the terms change, so check current limits on the product's own page. In a business bot the main costs are usually the server and the AI requests.

### What about personal data if the bot collects requests?

Store only what you need, restrict access and check the rules in [AI and the law in Uzbekistan: what business owners need to know](/en/blog/ai-law-uzbekistan-business/).

## Conclusion

AI for a Telegram bot does two things: it speeds up writing the code and automates the replies. In the first case token safety and testing decide the outcome, in the second the knowledge base and the hand-off to a human. Build in that order: simple first, AI second.

Want to know whether your bot loses requests? Use Level Marketing's free audit.

## More on this topic

- [How to create a Telegram bot: from BotFather to your first lead](/en/blog/create-a-telegram-bot/)
- [No-code Telegram bot builders vs a custom bot: how to choose](/en/blog/no-code-telegram-bot-builders/)
- [A Telegram AI assistant: replying to leads 24/7](/en/blog/telegram-ai-assistant/)
