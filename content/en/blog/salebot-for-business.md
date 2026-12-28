---
title: What is Salebot: chatbot builder, plans and 3 business scenarios
description: What Salebot is, its plans as of December 2026, channels and AI assistant, and 3 scenarios for a business in Uzbekistan: lead qualification, trial reminders, old leads.
date: 2026-12-12
slug: salebot-for-business
type: article
tags: salebot, chatbot, telegram bot, sales funnel, lead qualification
key: salebot-biznes-uchun
rubric: sotuv
---

Salebot is a chatbot and automated-funnel builder for messengers: a bot, CRM, mailings, online booking and an AI assistant in one account. The official site, salebot.pro, shows a free plan and paid plans priced in roubles. Below, as of December 2026, is what is confirmed, what you must check yourself, and 3 working scenarios.

## What Salebot is and who it is for

The site ([salebot.pro](https://salebot.pro/)) calls it a chatbot builder and lists products: the AI assistant "Sale", CRM, online booking, email mailings, online courses, a website builder, a website live chat, a unified chat window, quizzes and webinars.

Channels listed on the site include MAX, Telegram, VK, Avito, Cian, Discord, TikTok and Viber; the page title also mentions WhatsApp and Instagram. Check each channel's terms (which plan, which limits) in the [documentation](https://salebot.pro/docs) before you connect it.

Note that this is a service of Russian origin. Uzbek is not in its interface language list (Russian, English, Kazakh and others are). The bot can write to customers in Uzbek because you type the text, but the dashboard will not be in Uzbek.

## Plans as of December 2026 and paying from Uzbekistan

According to the [tariffs page in the documentation](https://salebot.pro/docs/nashi-uslugi-tarify) all prices are in Russian roubles:

| | Free | Business | Infobiz |
|---|---|---|---|
| Price per month | 0 RUB | 2,999 RUB | 3,999 RUB |
| Messages per day | 50 | 10,000 | 10,000 |
| Clients | up to 100 | unlimited | unlimited |
| Channels | 1 | all | all |
| Staff | owner only | 2 included | 2 included |
| API integrations | no | yes | yes |
| Course students | up to 10 | n/a | up to 1,000 |

Extras are separate: a 10,000-message pack (1,890 RUB a month), an extra channel (649 RUB), an extra staff seat (599 RUB). Annual payment saves 15 %, and a new project gets 3 days of full access, with no mailings during the trial.

On payment: the page lists Russian payment providers and says nothing about foreign cards or cards of Uzbek banks. So we do not promise that paying from Uzbekistan works. Build the bot on the free plan and test the payment method at checkout or ask support.

We did not find on the official pages where the data is stored. The documentation has a section on processing and protecting personal data; read it before you upload customers' phone numbers.

## The AI assistant: what is confirmed

The documentation describes an AI assistant section: setup, testing, a Google Sheets link, pausing the assistant in a chat, and connecting your own AI model. The free plan is listed as including the assistant "Sale". How good its answers are and how well it handles Uzbek is not stated officially, so test it on your own 20 questions (list below).

## Scenario 1: a Telegram bot that qualifies a lead

Goal: while the person waits for a manager, they answer 4 questions. It saves manager time and shows which lead is hot.

1. Greeting and buttons: "What do you need?" (3–4 options).
2. Budget or timing: with buttons.
3. Phone number or "Message me on Telegram".
4. Closing line: "A manager will contact you within 30 minutes".

Sorting rule: if "today or tomorrow" and the budget fits, the manager's notification gets a red mark; the rest get a reminder the next day. Keep it to 4 questions: every extra one raises drop-off. How to pass the lead to a CRM: [Telegram CRM integration](/en/blog/telegram-crm-integration/).

## Scenario 2: a reminder chain before a trial lesson

For a learning centre: someone signs up and does not come, and the seat stays empty. The chain:

- right away: confirmation and address;
- 24 hours before: "See you tomorrow at 18:00. Can you make it?" with buttons "Yes" / "Reschedule";
- 2 hours before: the map and the teacher's name;
- after the lesson: "How was it?" and the next step (join a group).

The "Reschedule" button matters: people pick a new time instead of silently vanishing.

## Scenario 3: bringing old leads back

A short message to an old base to see who returns. Conditions: the person must have written to you or given consent. On Telegram a bot cannot message a user first: the user has to start the bot. So it makes sense to build the base from the bot's subscribers.

### Worked example (illustrative example)

Illustrative example: the base holds 400 old leads who started the bot. 12 % reply: 48 people. Of them 25 % are really interested: 12 warm leads. If one in four buys, that is 3 sales. At an average ticket of 1,500,000 soums that is 4,500,000 soums. The numbers show the formula; get your own reply rate from a test of 50 people. Definition: [what is a lead](/en/blog/what-is-a-lead/).

## 5 typical mistakes when building the bot

1. **A long first message.** Keep the greeting to two lines, then buttons at once.
2. **No way out to a human.** Every step needs a "Contact a manager" button.
3. **No owner for notifications.** The bot collects a lead and nobody sees it; name a responsible person and a backup.
4. **The same message for everyone.** Someone who booked a trial and someone who asked the price need different scenarios.
5. **No measurement.** For each scenario record 3 numbers: how many started, how many reached the end, how many became a sale.

## From Level Marketing's experience: a bot plus a speed rule decide reply time

Level Marketing is a marketing agency in Tashkent, 3 years old; we have managed more than $700,000 of Meta ad budgets and have more than 200 projects. The bot's job is to not lose the person after the request. But the answer still passes to a manager, so you need a speed rule.

We reply to a lead within 30 minutes and hold ourselves to that rule in our own work. Write your bot scenario around it: the bot collects the data and a human makes contact within 30 minutes.

Averages across our ad accounts (ad numbers, not sales): in education a lead-form lead costs $1.59, $1.27 in Tashkent and $2.13 in the regions; language schools are usually $2–4, and a free first step (a trial lesson) makes leads several times cheaper. The practical conclusion: a reminder chain before the trial protects the price of every lead. If a $2 lead does not show up, you pay for it twice.

| Niche | Average lead-form lead cost |
|---|---|
| Education | $1.59 |
| Clinics and medicine | $0.49 |
| B2B and production | $1.89 |

Our public case on online courses and a Telegram audience: [Online course cases: 35,000 and 25,000 Telegram subscribers from zero](/en/blog/case-online-courses-telegram-audience/). We will review your bot funnel and ads for free: [request a free audit](/en/request/).

## Salebot vs a custom bot: by criteria

Only confirmed facts and selection criteria (we do not rank competitors):

| Criterion | Salebot | Custom bot (a developer) |
|---|---|---|
| Launch | no code, can start on the free plan | needs a developer and time |
| Price | subscription in roubles, shown in the documentation | one-off build + hosting |
| Dashboard language | Russian and others, no Uzbek | you choose (Uzbek) |
| Data control | the service's servers, location not confirmed | your own server |
| CRM and AI | its own CRM and AI assistant | you write or connect them |
| Payment from Uzbekistan | not confirmed | no problem |

Compare other builders ([SendPulse](/en/blog/sendpulse-for-business/), [Chatfuel](/en/blog/chatfuel-for-business/)) by the same criteria; the general rules: [no-code Telegram bot builders vs a custom bot](/en/blog/no-code-telegram-bot-builders/).

## The 20-question test before launch

Before you open the bot or the AI assistant to customers, write 20 real questions: price, address, hours, instalments, returns, objections such as "can we trust you?", in Russian and Uzbek, in Latin and Cyrillic script. If fewer than 17 of 20 get a correct answer, fix the scenario. Add a "I do not know, passing you to a manager" rule.

## Questions and answers

### Is Salebot free?

The documentation lists a free plan: 1 channel, 50 messages a day, up to 100 clients, no API. Paid plans are in roubles: Business 2,999 RUB, Infobiz 3,999 RUB (as of December 2026). Re-check the price on the tariffs page.

### Does Salebot work in Uzbekistan?

The official pages say nothing about restrictions or permissions for Uzbekistan, and we could not confirm it. A Telegram bot is written through the customer's own Telegram account, but check payment and the other channels (WhatsApp, Instagram) in the documentation before you connect.

### Can I build a bot in Uzbek in Salebot?

You write the bot's text, so talking to customers in Uzbek is possible. The dashboard is not in Uzbek. The quality of the AI assistant in Uzbek is not officially confirmed; test it yourself.

### Salebot or a custom bot?

If the logic is simple and launch speed matters, a builder is cheaper. If you need data control, an Uzbek dashboard or complex integrations, build your own. See the criteria in the table.

## Conclusion

Salebot covers simple scenarios well: lead qualification, a reminder before a lesson, waking an old base. Prices are in roubles, and payment and data location are not confirmed for Uzbekistan, so start on the free plan. If you want to go through a bot funnel together, ask for Level Marketing's free audit.

## More on this topic

- [No-code Telegram bot builders vs a custom bot: how to choose](/en/blog/no-code-telegram-bot-builders/)
- [Telegram CRM integration: what to send, how, and how fast](/en/blog/telegram-crm-integration/)
- [SendPulse: free plan, chatbots and pricing for business (2026)](/en/blog/sendpulse-for-business/)
