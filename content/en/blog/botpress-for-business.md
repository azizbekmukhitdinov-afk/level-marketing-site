---
title: Botpress for business: pricing, channels and an FAQ bot
description: What Botpress is, its pricing as of December 2026, Telegram and WhatsApp channels, a ready FAQ and lead-capture bot setup and the cost of one conversation.
date: 2026-12-11
slug: botpress-for-business
type: article
tags: botpress, AI chatbot, Telegram bot, lead capture, customer replies
key: botpress-biznes-uchun
rubric: sotuv
---

Botpress is a platform for building AI chatbots: you upload a knowledge base (prices, delivery, common questions) and the bot answers customers on your website, Telegram or WhatsApp from that data, collecting a name and phone number when needed. There is a free plan; paid plans start at $150 a month as of December 2026.

## What Botpress is and how it differs from a normal bot builder

Botpress is a cloud platform (Botpress Cloud). Unlike button-menu Telegram builders, its bot answers with AI rather than a fixed menu. A customer types "how much is delivery?" in their own words, and the bot finds the answer in your base.

The bot has two parts. The first is the knowledge base: a website link, a PDF, a text file. The second is the dialogue logic: what to answer to which question, when to ask for contacts, when to hand over to a person. The documentation mentions Botpress Studio (a visual editor) and Botpress Desk (an inbox where staff take over conversations). There is also a developer toolkit, but a business owner needs Studio.

One caveat up front: this is not set-and-forget. A first version takes 1–2 hours, but testing it on real questions and fixing wrong answers takes a few days. For the general picture see [AI chatbot for a website: when it pays off and how to set it up](/en/blog/ai-chatbot-for-website/).

## How much Botpress costs (as of December 2026)

Botpress prices per conversation, and AI usage is already included in the plan. The figures come from [botpress.com/pricing](https://botpress.com/pricing); they change, so re-check the page before paying.

| Plan | Price | What is included |
|---|---|---|
| Free | $0 | 100 conversations, 1 seat, 3 AI agents |
| Plus | $150/month | 250 conversations a month, 3 seats, unlimited agents, WhatsApp, white-label web chat |
| Team | $750/month | 1,500 conversations a month, unlimited seats, teams and roles |
| Enterprise | custom | your own volume, SLA, voice channel |

On Plus, every extra 100 conversations cost $65 ($0.65 each). The page lists Plus and Team with annual billing, so month-to-month the figure may differ; check at sign-up.

What matters for a small business: WhatsApp starts on a paid plan, and Telegram appears in the integrations list. The free plan is enough to try, but 100 conversations run out fast in real work.

## Which channels Botpress works in: Telegram, WhatsApp, Viber

Botpress documentation describes [Telegram](https://botpress.com/docs/integrations/integration-guides/telegram), WhatsApp, Viber, Messenger, Slack and web chat integrations on separate pages, and its home page also shows Instagram, SMS and email. We list only what is visible on official pages; the exact terms of each channel (for example a WhatsApp Business account) must be checked separately.

Practical takeaway for Uzbekistan: if your customers live in Telegram, that is the easiest route for a free trial. Connect WhatsApp only if your customer base is really there. For the mechanics of Telegram bots, see [How to create a Telegram bot: from BotFather to your first lead](/en/blog/create-a-telegram-bot/).

## Does Botpress answer in Uzbek

We found no promise of Uzbek support in the official documentation, so we make none. The language model inside Botpress reads and writes Uzbek, but quality depends on the model and on how hard the question is. The reliable way is to test it yourself.

A 15-minute test plan:

1. Load 10 real questions with answers in Uzbek into the base.
2. Ask the same questions in different words, in Latin and Cyrillic script, with typos.
3. Ask something that is not in the base: if the bot says "I don't know" it is good; if it invents an answer, it is bad.
4. Record the result in a table: correct / partly / wrong.

If fewer than 8 out of 10 are correct, do not let the bot talk to customers: lean on a Russian version or on handoff to a person.

## An FAQ and lead-capture bot: a step-by-step example

Goal: the bot answers questions, takes a name and phone from an interested person, and passes hard questions to a human. Illustrative example: a learning centre in Tashkent, questions about courses.

**Step 1. The base.** Prepare one file: course name, price in soums, schedule, whether a trial lesson exists, address, working hours. Delete old prices, because the bot will quote them too.

**Step 2. The instruction.** Give the bot a text like this (adapt it):

```
You are an assistant of a learning centre. Answer only from the knowledge base.
If the answer is not in the base, say: "Our manager will answer this exactly" and ask for a phone number.
State a price only from the base, never guess.
If the customer is interested in a course, ask for a name and phone and say: "A manager will contact you within 30 minutes".
Keep it short, no more than 3 sentences. Reply in the language the customer writes in.
```

**Step 3. Capturing the lead.** When the customer leaves a phone number, the data must reach Google Sheets or your CRM. Botpress has integrations and webhooks for that; if it gets complicated, connect it through [n8n](/en/blog/n8n-for-business/). To avoid duplicates, apply the rules from [Duplicate leads in your CRM](/en/blog/duplicate-leads-in-crm/).

**Step 4. Handoff to a person.** If the customer writes "need a manager", "complaint" or "payment", the bot stops and sends a message to a staff member in Telegram. That is what Botpress Desk is meant for. If you do not use Desk, set up an alert to the manager the moment a lead appears.

## What one conversation costs: the calculation

Botpress charges per conversation, so the useful number is the price of one conversation. The figures below are an illustrative example.

| Item | Value |
|---|---|
| Conversations a month | 600 |
| Plus plan | $150 (250 included) |
| 350 extra conversations | 4 packs × $65 = $260 |
| Total | $410 |
| One conversation | $410 ÷ 600 ≈ $0.68 |

Compare this figure with two things. The first is staff time: a minute of an employee on a 4,000,000 soum salary costs about 380 soums (4,000,000 ÷ 22 days ÷ 8 hours ÷ 60), so a 4-minute conversation costs roughly 1,500 soums, about $0.12 (illustrative rate of 12,800 soums per $). So on time saved alone a bot is more expensive than an employee: $0.68 against $0.12.

The second is the lost customer. A bot answers at night, at busy moments and can run 50 conversations at once. Count it like this: monthly fee ÷ profit per customer = how many extra customers a month you need. Illustrative example: profit per customer 300,000 soums (≈ $23), so $410 ÷ $23 ≈ 18 customers. If the bot does not save 18 customers a month who would otherwise be lost, the spend does not pay back.

With 30–50 conversations a month, the free plan or a plain Telegram button on your site is cheaper.

## From Level Marketing's experience: speed of the first reply

We are a marketing agency in Tashkent: 3 years in business, 25+ specialists, 30+ brands and more than 200 projects, with over $700,000 of Meta ad budgets managed. The numbers below are ad numbers, not sales: averages across our ad accounts, lead-form ads.

In education (learning centres, courses) a lead-form lead costs $1.59 on average: $1.27 in Tashkent and $2.13 in the regions. Language schools are usually $2–4. A free first step (a trial lesson, a master class) makes leads several times cheaper. The lesson for a bot: leads are expensive, so losing one costs real money. A bot gives the first answer instantly, but the deciding word still belongs to a person.

That is why in our own process we reply to a lead within 30 minutes, and the AI assistant in our CRM checks the quality of sales calls and reminds the team about leads with no call. We see a bot not as a replacement for a person but as a first reply until the person arrives: the bot closes the question, takes the phone number, the manager calls. And we learned about ad quality by studying about 3,000 of our own ad videos, which is where our rules on hooks and length come from.

Our experience with Telegram audiences: [Online course cases: 35,000 and 25,000 Telegram subscribers from zero](/en/blog/case-online-courses-telegram-audience/).

Whether you need a bot or simply better handling of ad leads, we can look at it in a free audit: [leave a request](/en/request/).

## Is your data safe in Botpress

Everything you upload to the bot goes to a third-party server. Rules:

- Upload only what may be public: prices, schedules, terms. No customer lists, contracts or internal reports.
- If a customer leaves a phone number, let the bot say: "We use your number only to call you". Check personal-data rules with your lawyer.
- Never let the bot ask for a payment card number. Send a payment link.
- A bot's answer is not a guarantee of truth. AI can invent facts; more in [AI hallucinations](/en/blog/ai-hallucinations/).

## Who Botpress suits and who it does not

| Situation | Recommendation |
|---|---|
| 20+ repeated questions a day, answers exist in the base | Botpress or similar fits |
| Many messages on WhatsApp, the manager cannot keep up | Fits, but first measure your reply speed |
| 30–50 conversations a month | A button-based Telegram bot is enough, see [bot builders](/en/blog/no-code-telegram-bot-builders/) |
| Answers change daily (prices, stock) | First set up how the base is updated |
| Uzbek quality is critical and the test failed | Menu + handoff to a person |

Alternatives: [Chatfuel](/en/blog/chatfuel-for-business/) for Instagram and WhatsApp, [Chatbase](/en/blog/chatbase-for-business/) for websites, [Intercom Fin](/en/blog/intercom-fin-for-business/) for large support teams.

## Questions and answers

### Is Botpress free?

There is a free plan: per the pricing page 100 conversations, 1 seat and 3 AI agents. For serious work and WhatsApp you need a paid plan.

### Does Botpress work with Viber?

The documentation has a separate Viber integration page. Check connection terms and regional limits in the docs and in your own account.

### How do you pay for Botpress from Uzbekistan?

We did not test the payment method. People usually pay with an international card or through a foreign legal entity. Check on the payment page whether your card is accepted; we promise nothing.

### What are Botpress v12 and GitHub?

Botpress was first known as an open-source project, and the old v12 comes from that era. For business today consider the cloud Botpress Cloud, and do not pick the old version for a new project.

## Conclusion

Botpress is a workable tool for a business with repeated questions and a need to answer leads fast, but it is not a magic button. Prepare the base, test Uzbek on 10 questions, calculate the cost of a conversation and set up handoff to a person. Before a bot, it may be more useful to see where ad leads get lost: in Level Marketing's free audit we look at that together.

## More on this topic

- [AI chatbot for a website: when it pays off and how to set it up](/en/blog/ai-chatbot-for-website/)
- [Chatfuel: pricing, WhatsApp and Instagram AI chatbot for leads](/en/blog/chatfuel-for-business/)
- [Collecting leads with a Telegram bot: a guide for business](/en/blog/telegram-bot-for-leads/)
