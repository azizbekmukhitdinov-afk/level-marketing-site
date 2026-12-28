---
title: What is PuzzleBot: plans and a lead bot for a learning centre
description: What PuzzleBot is, its plans as of December 2026, whether it works from Uzbekistan, and a ready 5-question lead bot for a learning centre, with a worked example.
date: 2026-12-12
slug: puzzlebot-for-business
type: article
tags: puzzlebot, telegram bot, bot builder, lead generation, learning centre
key: puzzlebot-biznes-uchun
rubric: sotuv
---

PuzzleBot is a Russian-made builder for chatbots, mini-apps, stores and funnels in Telegram and MAX, with no programming. The official site shows a free plan and paid plans priced in roubles. Below, as of December 2026, is what is confirmed, what you must check yourself, and a 5-question bot for a learning centre.

## What PuzzleBot is and who makes it

The main site is [puzzle.bot](https://puzzle.bot/); the older address puzzlebot.top redirects to it. The footer names the company as "OOO PB" and says the product is in the Russian software register. So this is a service of Russian origin: the interface is in Russian and English, not Uzbek.

According to the home page, you can build a chatbot, a mini-app, a store, a subscription check, gamification and a funnel. A scenario built once runs in both Telegram and MAX. The bot, mini-app, channel and chat share one database: a subscriber and a buyer are one person.

The bot can write to your customers in Uzbek because you type the text. Only the admin panel will not be in Uzbek.

## PuzzleBot plans as of December 2026

The [pricing page](https://puzzle.bot/price) lists prices in roubles:

| | Free | Start | Pro |
|---|---|---|---|
| Per month | 0 RUB, with ads | 1,340 RUB (1,490 without autopay) | 3,590 RUB (3,990 without autopay) |
| Users | 50 | 1,000 | no limit shown on the page |
| Projects | 1 | 2 | not shown on the page |
| Puzzlo AI | no | yes | yes |

The page has "Month −10 %" and "Year −20 %" switches, so longer prepaid periods are cheaper. For companies it lists payment by invoice for a year with a 7 % discount, and a full refund if fewer than 3 days have passed since the first payment.

Note: the user limit is counted across all bots in the account. One bot per messenger is attached to a project; today that means Telegram and MAX.

## Does it work from Uzbekistan, and how do you pay

The site groups payment options as Russian acquiring, foreign acquiring and crypto; which cards are accepted for paying the service itself is not stated on the pricing page. We do not promise that a card from an Uzbek bank will go through. Build the bot on the free plan, test the payment at checkout, or ask support@puzzle.bot.

We also found no confirmation that Click or Payme can be connected to take money from your customers. If that is critical, read [payments in a Telegram bot](/en/blog/telegram-bot-payments/) and check the builder's documentation.

## How to create a bot in PuzzleBot: 6 steps

1. Create a bot in @BotFather and get the token (see [create a Telegram bot](/en/blog/create-a-telegram-bot/)).
2. Sign up at puzzle.bot, create a project and connect the token.
3. Describe the scenario to Puzzlo AI in text or by voice, or assemble blocks by hand in the visual builder.
4. Check every block: buttons, variables, conditions.
5. Walk through the bot yourself and with a colleague 10 times.
6. Connect it to ads or a site and review the first 20 leads by hand.

The site promises a launch in minutes. In practice most time goes into thinking through the questions, not the technology.

## A 5-question lead bot for a learning centre

The task: a person from an ad or Instagram answers 5 questions while waiting for a manager. The manager sees whom to call first. Definition of a lead: [what is a lead](/en/blog/what-is-a-lead/).

| # | Question (with buttons) | Why |
|---|---|---|
| 1 | Which course? (3–4 buttons) | The topic for the manager |
| 2 | For whom? (myself / my child / an employee) | Sets price and group type |
| 3 | When do you want to start? (this week / within a month / not sure) | Separates hot leads |
| 4 | Best time for a call? (morning / daytime / evening) | Call window |
| 5 | Phone (button "Share number") | Contact channel |

Sorting rule: whoever picked "this week" goes to the manager with a red mark and gets a call within 30 minutes; the rest get a reminder the next day. Do not ask more than five questions: every extra one raises drop-off. More on question logic: [lead form questions](/en/blog/lead-form-questions/).

### Worked example (illustrative example)

Illustrative example: in a month 400 people start the bot and 280 (70 %) answer all 5 questions. Of them 90 mark "this week". The manager reaches half: 45 conversations, 9 trial lessons. One in three trial attendees pays: 3 new students. At a course price of 1,200,000 soums that is 3,600,000 soums. The numbers show the formula; take your own shares from the first 50 people.

How to pass data to a CRM: [Telegram CRM integration](/en/blog/telegram-crm-integration/). The general lead flow: [Telegram bot for leads](/en/blog/telegram-bot-for-leads/).

## From Level Marketing's experience: a learning-centre bot fixes reply speed, not lead price

Level Marketing is a marketing agency in Tashkent, 3 years old: 25+ specialists, more than 200 projects and more than $700,000 of Meta ad budgets managed. When we talk about bots we look at speed first: our rule is to reply to a lead within 30 minutes.

Across our ad accounts (lead-form ads, all periods to November 2026) education has 25+ projects, about $146,000 of spend and about 92,000 leads. These are ad numbers, not sales.

| Education, Meta lead forms | Value |
|---|---|
| Average cost per lead | $1.59 |
| Tashkent | $1.27 |
| Regions | $2.13 |
| Language schools | usually $2–4 |

Practical rules:
- A free first step (a trial lesson, a master class) makes leads several times cheaper. The bot's third question should lead exactly to that step.
- Leads are cheaper in Tashkent and dearer in the regions: for a regional audience add a "which city" question, or the manager wastes time.
- If a lead costs $2, every unanswered lead is $2 lost. So the bot should keep collecting answers even when managers are busy.

For our work with Telegram audiences see the case [Online course cases: 35,000 and 25,000 Telegram subscribers from zero](/en/blog/case-online-courses-telegram-audience/). You can get a free audit by [leaving a request](/en/request/): we will look at the path from ad to lead together.

## AI in PuzzleBot: what is confirmed

Confirmed: Puzzlo AI is the builder's AI agent; you describe an idea in text or by voice, it assembles a finished product and can also edit existing scenarios. The integrations list shows AI models, an open API and MCP.

Not confirmed: the quality of AI answers in Uzbek. Test it on 20 of your own questions. Before sending customer data (phone, name) to an external model, read the data-processing terms.

## PuzzleBot, Salebot and a custom bot: comparison

By criteria from the official sites, December 2026:

| Criterion | PuzzleBot | Salebot | Custom bot (developer) |
|---|---|---|---|
| Channels | Telegram, MAX | list includes MAX, Telegram, VK and others | any |
| Free plan | 50 users, 1 project, with ads | up to 100 clients, 1 channel | none, developer's work |
| Price currency | roubles | roubles | soums or dollars |
| Panel language | Russian, English | Russian, English and others (no Uzbek) | your choice |

On Salebot: [What is Salebot](/en/blog/salebot-for-business/). General selection criteria: [no-code builders vs a custom bot](/en/blog/no-code-telegram-bot-builders/).

## Limits and when you need a custom bot

- On Telegram a bot cannot message a person first: the user must start the bot. Rules: [Telegram bot broadcast rules](/en/blog/telegram-bot-broadcast-rules/).
- The user limit depends on the plan: if channel subscribers flow into the bot, 50 runs out fast.
- The admin panel is hosted abroad and customers' phone numbers are stored there. Check the personal-data rules on lex.uz and get the customer's consent.
- You need a custom bot for complex calculation, deep integration with your own database or local payments in soums. Prices: [Telegram bot cost](/en/blog/telegram-bot-cost/).

## Questions and answers

### Is PuzzleBot free?

There is a free plan: 50 users, 1 project, with ads. In December 2026 paid plans start at 1,340 and 3,590 RUB a month with autopay. Check the current price at puzzle.bot/price.

### Does PuzzleBot support Uzbek?

The panel is in Russian and English. The bot's texts can be written in Uzbek. The quality of AI answers in Uzbek is not officially confirmed, so test it.

### Can I accept payments through PuzzleBot?

The site lists Russian and foreign acquiring and crypto. We found no confirmation for Uzbekistan's payment systems: ask the documentation and support.

### Will the bot replace a manager?

No. The bot collects the lead, the manager sells. On speed: [Telegram bot for leads](/en/blog/telegram-bot-for-leads/).

## Conclusion

PuzzleBot is a quick start for a small business and a learning centre: on the free plan you can test the scenario and decide later. The core of the work is 5 good questions and a fast manager reply. If you want to review the path from ad to bot together, [leave a request](/en/request/) for Level Marketing's free audit.

## More on this topic

- [No-code Telegram bot builders vs a custom bot: how to choose](/en/blog/no-code-telegram-bot-builders/)
- [What is Salebot: chatbot builder, plans and 3 business scenarios](/en/blog/salebot-for-business/)
- [Telegram CRM integration: what to send, how, and how fast](/en/blog/telegram-crm-integration/)
