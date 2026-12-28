---
title: Chatbase for business: AI chatbot for your site, pricing, setup
description: What Chatbase is, plans as of December 2026, what to upload, how message credits work, wrong-answer control and how it compares with Botpress and Intercom Fin.
date: 2026-12-11
slug: chatbase-for-business
type: article
tags: chatbase, AI chatbot, website chatbot, customer replies, knowledge base
key: chatbase-biznes-uchun
rubric: sotuv
---

Chatbase is an AI chatbot service trained on your website and files: you upload prices, delivery terms and common questions, and the bot answers customers in a window on your site from that data. There is no free plan; after a 7-day trial the cheapest plan is $40 a month ($32 billed yearly) as of December 2026.

## What Chatbase is and who it is for

Chatbase is a cloud service where you create an "AI agent" to talk to customers. You give it a website link, a PDF or text, the service reads them, and the bot is ready. You put it on your site as one widget or connect it to channels such as WhatsApp, Instagram and Messenger (as shown on its pricing page).

It suits a shop, a service company or a learning centre whose site gets many repeated questions (price, timing, returns) and whose manager spends hours a day on them. It does not suit a business whose site gets 20–30 visitors a day: a good FAQ page and a button are enough there.

For the general logic and when a bot pays off, see [AI chatbot for a website: when it pays off and how to set it up](/en/blog/ai-chatbot-for-website/).

## Chatbase pricing (as of December 2026)

Prices come from [chatbase.co/pricing](https://www.chatbase.co/pricing). The page shows 20% off for yearly billing: below, the monthly price first, then in brackets the monthly price when billed yearly.

| Plan | Price | Credits a month | Main difference |
|---|---|---|---|
| Hobby | $40 ($32) | 700 | 1 agent, 2 seats, 5 AI actions |
| Basic | $150 ($120) | 4,000 | unlimited seats, voice, outbound campaigns, helpdesk inbox |
| Business | $500 ($400) | 15,000 | more actions and concurrent calls |
| Enterprise | custom | custom | SLA, dedicated manager |

Every plan has 40 MB of training content and 1 agent. Add-ons: 1,000 credits for $40, an extra agent $25 a month, extra storage $25 per 10 MB a month. Important: removing the "Powered by Chatbase" label is a separate add-on at $99 a month. So Basic without Chatbase branding can come to $249.

The trial is 7 days. So instead of searching for "chatbase free", use those 7 days for a serious test.

## How credits are spent

Chatbase counts not messages but "credits". According to the page, each request to the AI model costs a number of credits depending on the model you choose. If Actions are enabled, one answer can take several requests. Example: the bot needs free slots from a calendar, which is one request, then writes the reply to the customer, which is a second one, so twice the credits.

Credits renew at the start of each calendar month regardless of when you subscribed. Credits you buy as add-ons do not expire, per the page.

Illustrative example. An online store receives 1,200 questions a month. The bot answers about prices and delivery and sometimes checks an order status (an action), so a question takes 2 requests on average. Suppose one model request costs 1 credit (take the exact value from the table in your dashboard):

| Item | Value |
|---|---|
| Questions | 1,200 |
| Requests (×2) | 2,400 credits |
| Plan | Basic: 4,000 credits, $150 |
| One credit | $150 ÷ 4,000 = $0.0375 |
| One question answered | 2 × $0.0375 = $0.075 |

Hobby (700 credits) is not enough here: to reach 2,400 you would buy 1,700 more credits, that is 2 × $40 = $80, a total of $120. Recalculate with your own model and your own question volume.

## What to upload to Chatbase

Bot quality starts with the base. What gives the best results:

1. **A price list** in soums, with a date. A stale price is the most common source of complaints.
2. **Delivery**: cities, timing, cost, the free-delivery threshold.
3. **Payment and instalment** terms.
4. **Returns and exchanges**: a short, clear rule.
5. **Questions and answers**: 30–50 real customer questions (from Direct, Telegram, calls).
6. **Contacts**: phone, address, working hours.

What not to upload: internal reports, salaries, customer lists, contracts. There is a 40 MB limit, but size is not the problem: extra files confuse the bot.

A practical trick: upload not your website text but one clean document you wrote yourself, where each fact appears once and precisely.

## Setup in one evening

1. **Sign up and trial** (10 minutes). Start the 7-day trial.
2. **The base** (60 minutes). Upload the document above.
3. **Instruction** (20 minutes). Start from this text:

```
You are an assistant of an online store. Answer only from the uploaded documents.
If the answer is not in the documents, do not guess: say "A manager will answer this" and ask for a phone number.
State prices, timing and stock only as written in the documents.
Keep answers to 3 sentences. Reply in the customer's language.
If the customer wants to buy, ask for a name and phone and say: "A manager will contact you within 30 minutes".
```

4. **Test** (60 minutes). Check with 30 real questions. For every wrong answer, add the right one to the base.
5. **Widget on the site** (15 minutes). Paste the code into your site settings and show it only to yourself at first.

To capture leads: once the bot takes a phone number, the data must reach a sheet or CRM. For more complex flows see [n8n](/en/blog/n8n-for-business/) or [How to build an AI agent](/en/blog/build-an-ai-agent/). On why reply speed matters, read [Lead response time](/en/blog/lead-response-time/).

## From Level Marketing's experience: store questions and the price of a lead

We are a marketing agency in Tashkent: 3 years on the market, 25+ specialists, 30+ brands and more than 200 projects, with over $700,000 of Meta ad budgets managed. The numbers below are ad numbers, not sales: averages across our ad accounts, lead-form ads.

In electronics and tools stores a lead costs $0.39 on average, and with instalments switched on it is $0.16–0.47. In furniture and interior it averages $4.39, and interior design is the most expensive direction. What it means for a bot: the price of a lead differs about tenfold, so judge a bot against the cost of your own lead. With a cheap lead (electronics) the $0.075 per bot answer is noticeable, with an expensive one (furniture) it is negligible.

Second takeaway: a person coming from an ad usually writes first to the site or to Direct. If there is no immediate answer, they go to another shop. That is why we reply to a lead within 30 minutes, and the AI assistant in our CRM checks the quality of sales calls and reminds the team about leads with no call. A bot can close questions outside working hours, but discussing price and arranging instalments is a person's job.

Our experience with an electronics store: [iComfort case: Instagram and paid ads for an electronics store](/en/blog/case-icomfort/).

Ads work but leads do not turn into sales? We will look at it in a free audit: [leave a request](/en/request/).

## How to control wrong answers

AI can confidently say something that is not in the base; we covered it in [AI hallucinations](/en/blog/ai-hallucinations/). A simple control routine in Chatbase:

- **First week:** only staff see the bot; read 10 conversations a day.
- **Red lines:** price, warranty, returns, medical or legal advice — write "only from the document" and send to a person when there is no answer.
- **Weekly audit:** mark 20 random conversations as correct / partly / wrong. If more than 10% are wrong, fix the base or restrict the bot.
- **Be open with the customer:** write in the widget "This is an AI assistant; a manager will contact you on complex questions".

## Chatbase, Botpress and Intercom Fin: which to choose

| Criterion | Chatbase | Botpress | Intercom Fin |
|---|---|---|---|
| Main job | a ready bot for a site and channels | a platform where you build logic | a large support team |
| Start | fast, upload documents | more setup time | see the article |
| Free plan | none, 7-day trial | yes | see the article |
| Billing | credits | conversations | see the article |

More: [Botpress for business](/en/blog/botpress-for-business/) and [Intercom Fin AI agent](/en/blog/intercom-fin-for-business/). If you need a separate Telegram bot, see [no-code Telegram bot builders](/en/blog/no-code-telegram-bot-builders/): Telegram is not in the channel list on the Chatbase pricing page, so check its documentation first if you need it.

## Uzbek language and privacy

We found no official promise of Uzbek support on the Chatbase pricing page. Answers are produced by the AI model you select (OpenAI, Anthropic, Gemini and others), and Uzbek quality depends on it. The test is simple: 10 questions in Uzbek, in Latin and Cyrillic script, with typos. If the score is below 8 out of 10, keep a Russian bot or handoff to a person.

Privacy: uploaded documents go to a foreign server. Do not ask customers for passport or card data through the bot. Check personal-data collection rules with a lawyer.

## Questions and answers

### Chatbase login: where do I sign in?

Through the "Sign in" button on the official chatbase.co site. Do not enter your password on "Chatbase" pages on other domains; use only the official address.

### Do Chatbase ARR and revenue matter for my business?

The company's revenue does not affect which plan you choose. What matters is that if the service stops, your base stays with you. So keep the source document on your own computer too.

### Is Chatbase free?

The pricing page shows no free plan, only a 7-day trial. The cheapest plan is Hobby at $40 a month.

### Can the "Powered by" label be removed?

Yes, but as a paid add-on: $99 a month per the page.

## Conclusion

Chatbase is the fastest route for a small team: in one evening you upload a clean base and get a working bot. But quality depends on the base and cost on credits. During the 7-day trial measure Uzbek quality, credit use and the share of wrong answers, then pick a plan. So that leads do not get lost before or after the bot, we go through the process together in Level Marketing's free audit.

## More on this topic

- [Botpress for business: pricing, channels and an FAQ bot](/en/blog/botpress-for-business/)
- [Intercom Fin AI agent: pricing, languages and cheaper routes](/en/blog/intercom-fin-for-business/)
- [AI chatbot for a website: when it pays off and how to set it up](/en/blog/ai-chatbot-for-website/)
