---
title: Voiceflow for business: pricing, channels and 3 agent scenarios
description: What Voiceflow is, its pricing picture (as of December 2026), channels, three scenarios for a clinic, shop and learning centre, and Voiceflow vs Botpress and ManyChat.
date: 2026-12-11
slug: voiceflow-for-business
type: article
tags: voiceflow, AI chatbot, voice agent, customer replies, lead capture
key: voiceflow-biznes-uchun
rubric: sotuv
---

Voiceflow is a platform for building AI agents that talk to customers in a written chat and by voice on the phone. You give the agent a knowledge base and rules, and it answers questions and collects a name and phone number. Its price is not published openly, and whether it works well in Uzbek you must test yourself.

## What Voiceflow is and who it is for

Voiceflow AI is a platform for building chat and voice agents: a website widget or a phone agent that answers the customer and hands a hard question to a person. The official site (voiceflow.com) splits its audience in two: agencies and partners (multi-client workspaces, white-labelling, client handoff tools) and businesses themselves (chat and voice, analytics, roles and permissions).

In other words, Voiceflow is a builder, not a ready "one-button" bot. You or a specialist configure the agent scenario. For a small business that is both an advantage (control) and a barrier (time).

On the idea of an agent itself: [AI agents for business: what they are and how they work](/en/blog/ai-agent-for-business/) and [How to build an AI agent: a first no-code agent for your business](/en/blog/build-an-ai-agent/).

## Voiceflow pricing: what it costs

The official page shows no exact prices. As of December 2026 voiceflow.com/pricing has two tracks: for agencies and partners, a free trial with no credit card and usage-based billing; for businesses, pricing on request by booking a demo.

Third-party reviews quote 60 dollars a month (Pro) and 150 dollars (Business), and the credit allowances differ between sources. We treat these figures as unverified. So before budgeting, check the "Plans" screen inside Voiceflow or ask the sales team.

On top of the price, count the cost of the language model itself and possibly paid extra editors. A general costing approach: [What AI costs a small business: seats, API and hidden costs](/en/blog/ai-costs-for-business/).

## Voiceflow login and sign up: how to start

Voiceflow sign up is registration through "Start building" on the official site; Voiceflow login is the sign-in to that same account. A no-card trial is announced for agencies, and a demo plus price request for businesses.

Starting order: 1) pick one clear task (for example, lead capture), 2) write 20–30 frequent questions and answers into a document, 3) restrict the agent to that document, 4) test with 30 real questions. When you sign up, do not paste customers' personal data into a trial.

## Voiceflow chatbot channels: website, phone and others

In the official documentation the channels are: a chat widget for a website, phone calls, SMS and text conversations through Twilio, and an API for building your own interface ([Voiceflow channels](https://www.voiceflow.com/docs/guides/channels/overview), [Twilio integration](https://www.voiceflow.com/docs/guides/integrations/twilio/overview)).

An important difference: we did not find Telegram or WhatsApp in the documentation's list of ready channels. A Voiceflow community announcement advised using the Dialog API or a community integration for WhatsApp, so connecting it may be a developer's job. Check the current documentation before launch.

| Channel | Status (December 2026) |
|---|---|
| Website chat widget | in the official docs |
| Phone / Twilio (calls, SMS) | in the docs, needs a Twilio number |
| WhatsApp | not in the official list; connect through the API, check first |
| Telegram | not in the official list; needs a developer and the API |

## From Level Marketing's experience: what happens after the lead arrives

Level Marketing is a marketing agency in Tashkent: 3 years, more than 25 specialists, more than 200 projects and over 700,000 dollars of ad budgets managed. We see a bot or AI agent as the step after the ads: once a lead arrives, reply speed decides.

Across our ad accounts the average lead costs about 1.59 dollars in education centres (Tashkent 1.27, regions 2.13) and 0.49 dollars in clinics. A free first step (a trial lesson, a master class) makes leads several times cheaper. Because the lead is cheap, losing it is the most expensive mistake: a person who gets an answer after 5 hours has already written somewhere else.

| Niche | Lead cost (our ad accounts) | What the agent is for |
|---|---|---|
| Education centres | ≈ $1.59 | booking a trial lesson |
| Clinics | ≈ $0.49 | collecting details for a booking |
| Electronics shops | ≈ $0.39 | availability and price questions |

Our practical rule: the agent only speeds up the first reply, and a person answers the lead's owner within 30 minutes. The bot states price and booking, but stops at contracts and disputes. The AI assistant in our CRM reminds the team about leads left without an answer.

Our experience with online courses: [Online course cases: 35,000 and 25,000 Telegram subscribers from zero](/en/blog/case-online-courses-telegram-audience/). To review your own lead flow, [leave a request for a free audit](/en/request/).

## Three scenarios for Voiceflow

The rule is the same in all three: the agent answers only from the knowledge base you give it, and hands over to a person when it does not know. Below are sample instructions for the agent.

### 1. Clinic: collecting details for a booking

The agent states the price range and opening hours and collects a name, phone and service. It gives no medical advice. Safe limits: [AI in a private clinic: bookings, reminders and safe limits](/en/blog/ai-for-clinics/).

```
You are the booking assistant of the clinic "[name]". Answer only from the knowledge base below.
Do not diagnose or advise medicines: say "The doctor will tell you that".
Task: collect the service, the name and the phone, and promise "The administrator will contact you within 30 minutes".
If you do not know, say "I will pass your question to the administrator".
```

### 2. Shop: order and delivery questions

The agent answers on delivery times, payment methods, warranty and returns. To show order status you must connect the shop's system, which is a developer's job.

```
You are the assistant of an electronics shop. Answer only from the knowledge base.
Do not invent availability or an exact price: say "A manager will check and write within 30 minutes" and ask for a phone number.
If the customer is upset or asks for a return, hand the chat to a manager immediately.
```

### 3. Learning centre: choosing a course and a trial lesson

The agent asks age, goal and convenient time, suggests a suitable course and books a trial lesson. Other AI tasks for a centre: [AI in an education centre: lessons, parents and leads](/en/blog/ai-for-education-centres/).

```
You are the assistant of a language centre. Ask 3 questions: age, goal, convenient time.
From the knowledge base suggest one suitable course and ask "Shall I book a free trial lesson?".
Ask for a parent's phone. If a price is not in the base, do not invent it.
```

Illustrative example (not a real result): 600 chats a month, 25 % leave a phone number, which is 150 leads. If 20 % of them come to the trial lesson and half of those enrol, that is 15 students. Your numbers will differ, so calculate on your own funnel: [What is a lead? Enquiries, qualified leads and lead generation](/en/blog/what-is-a-lead/).

## Voiceflow vs Botpress and ManyChat

All three build chatbots but solve different tasks. The table rests on the official descriptions and our neighbouring articles; check prices on each site.

| Criterion | Voiceflow | Botpress | ManyChat |
|---|---|---|---|
| Main strength | chat + voice agent, for a team | AI agent, knowledge base | Instagram and Telegram auto-replies |
| Phone (voice) | yes (Twilio) | not the main focus | no |
| Who finds it easy | a team that will configure the scenario | a technical owner | an SMM manager |
| Price | on request | open plans | open plans |

More: [Botpress for business: pricing, channels and an FAQ bot](/en/blog/botpress-for-business/), [ManyChat AI: Instagram and Telegram auto-replies for business](/en/blog/manychat-ai-for-business/).

## When you do not need Voiceflow

If you only need lead capture and answers to questions, a plain Telegram bot may be enough: it is built faster, costs less, and the customer is usually in Telegram already.

| Situation | What is enough |
|---|---|
| Answers to 10–15 questions and lead capture | a plain Telegram bot |
| Auto-reply in Instagram Direct | a ManyChat-type tool |
| AI chat on the website with a knowledge base | Voiceflow or Botpress |
| AI answers phone calls | Voiceflow (Twilio) or a specialised solution |

To start: [How to create a Telegram bot: from BotFather to your first lead](/en/blog/create-a-telegram-bot/) and [No-code Telegram bot builders vs a custom bot: how to choose](/en/blog/no-code-telegram-bot-builders/).

## Questions and answers

### Is Voiceflow free?

The official page announces a no-card trial for agencies. We could not confirm a permanent free plan as of December 2026, so sign up and read the terms yourself.

### Does Voiceflow work in Uzbek?

We could not confirm it from an official source. The language is decided by the language model the agent is connected to, so test with 30 real Uzbek questions and log the errors.

### Does Voiceflow work in WhatsApp and Telegram?

They are not in the official channel list; connecting is possible through the API and is a developer's job. Check the current documentation.

### Is Voiceflow safe?

Customer data goes to the service's servers. Read the contract and privacy terms, and never ask the agent for payment data, passwords or medical diagnoses.

## Conclusion

Voiceflow is a strong builder for a team that needs a chat and voice agent and has the time or a specialist for the scenario. The closed price and the lack of ready Telegram and WhatsApp channels count against it for a small business. For many, it is better to start with a plain Telegram bot and make it more complex later. Which path suits you, we can work out in Level Marketing's free audit.

## More on this topic

- [Botpress for business: pricing, channels and an FAQ bot](/en/blog/botpress-for-business/)
- [ManyChat AI: Instagram and Telegram auto-replies for business](/en/blog/manychat-ai-for-business/)
- [No-code Telegram bot builders vs a custom bot: how to choose](/en/blog/no-code-telegram-bot-builders/)
