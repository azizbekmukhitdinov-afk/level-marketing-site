---
title: Coze AI: what it is, pricing and access from Uzbekistan
description: What Coze AI is, coze.com vs coze.cn, the open-source Coze Studio, publishing to Telegram, an FAQ bot for a learning centre and a 20-question test checklist.
date: 2026-12-12
slug: coze-ai-for-business
type: article
tags: coze ai, AI agent, chatbot, Telegram bot, knowledge base
key: coze-ai-biznes-uchun
rubric: biznes
---

Coze is a no-code platform from ByteDance: you assemble an AI agent from a prompt, a knowledge base, plugins and workflows, then publish it to channels. An important warning: on 12 December 2026, opened from a connection in Uzbekistan, coze.com pages showed a message that the service is not available in your country or region. So this article also covers the open-source Coze Studio and the alternatives, and you should test access on your own connection.

## What Coze AI is and who makes it

Coze is an all-in-one environment for building AI agents. According to the official README its main blocks are prompts, RAG (finding answers in your documents), plugins and workflows. You connect the agent to a chat or embed it in a site through an API and SDK. For the general picture and a no-code path to a first agent: [How to build an AI agent](/en/blog/build-an-ai-agent/).

Do not mix up the three names:

| Version | What it is | Note |
|---|---|---|
| coze.com | international cloud service | check access from Uzbekistan yourself |
| coze.cn | version for the Chinese market (the Coze Studio README links to it) | Chinese language and jurisdiction |
| Coze Studio | open-source version, GitHub: coze-dev/coze-studio, Apache 2.0 licence | installed on your own server |

## Does Coze work from Uzbekistan

This is the key question. On 12 December 2026 we opened a coze.com documentation page from a connection in Uzbekistan and got the message "Not available. Sorry, our services are not available in your country or region". That is a test from one connection: another provider or a later date may give a different result. A business should not build a plan on bypassing the restriction with a VPN: the risks around the contract, payment and customer data stay with you.

Conclusion: if the site does not open in your test, stop the "we buy Coze" plan and look at the alternatives below.

## Coze pricing (as of December 2026)

The official coze.com/premium page did not open for us, so we could not confirm exact dollar prices. In search results the page describes plans through "credits": each model call spends a number of credits. Third-party reviews mention a free daily allowance and three paid tiers, but their prices disagree. So we give no figures: open coze.com/premium yourself before paying.

The open-source Coze Studio is free, but you connect the model yourself: the README describes adding services such as OpenAI and Volcengine, and the model is paid separately. Minimum requirements: 2 cores and 4 GB of memory, Docker and Docker Compose.

## An FAQ bot for a learning centre, step by step

The plan works in Coze and in any other builder.

1. **Knowledge base.** One document: courses, prices, schedule, address, trial lesson, payment and refund terms. Plus 30–50 real questions and answers (from Direct, Telegram, calls). Write a price in one place only.
2. **Prompt.** A sample:

```
You are the assistant of the "Nur" learning centre. Answer only from the knowledge base.
Reply in the language the customer wrote in, in no more than 3 sentences. If a price, schedule or condition is not in the base, do not guess:
say "A manager will check and write within 30 minutes" and ask for a phone number.
After every answer ask one question: "Shall I book you a free trial lesson?"
Do not decide anything about contracts, refunds or complaints; hand over to a manager.
```

3. **Publish to Telegram.** According to the official documentation: you get a bot token from BotFather, enter it on the agent's Publish page, save and publish; then an "Open in Telegram" link appears.
4. **Capture the lead.** When the bot has a phone number, it must go to a spreadsheet or CRM. Use one of the routes in [Connect a Meta lead form to your CRM](/en/blog/connect-meta-lead-form-to-crm/).
5. **Test.** Run the 20-question test (below), then keep the bot staff-only for a week.

## The 20-question test checklist

Before launch ask the bot 20 questions and mark each answer "correct / partly / wrong".

| Group | Questions | What it checks |
|---|---|---|
| Price and payment | 4 | price from the base, instalments, discount |
| Schedule and address | 4 | days, time, branch |
| Trial lesson and booking | 3 | the lead path, asking for a phone |
| Unexpected | 4 | things not in the base: the bot must not invent |
| Contract, refund | 3 | handover to a manager |
| Language | 2 | Russian and a mixed Uzbek-Russian question |

Rule: if more than 2 of 20 are "wrong", do not launch; fix the base. To judge Uzbek quality separately use the method in [Uzbek language AI services](/en/blog/uzbek-language-ai-services/). Prompt structure: [How to write prompts](/en/blog/how-to-write-prompts/).

## From Level Marketing's experience: the bot is the first step to a lead, not the last

Level Marketing is a marketing agency in Tashkent: 3 years in business, 25+ specialists (target, SMM, video, analytics), 30+ brands trust us, more than 200 projects and over $700,000 of ad budgets managed.

Our numbers for learning centres: across our ad accounts (averages, Meta lead-form ads) a lead in education costs $1.59, $1.27 in Tashkent and $2.13 in the regions. A free first step (a trial lesson, a master class) makes leads several times cheaper. Two rules for a bot follow:

- **The bot sells the trial-lesson booking.** The goal is not "answer a question" but to reach the "book a free lesson" step: every answer should end with one next step.
- **A cheap lead must not become an expensive one.** We reply to a lead within 30 minutes. The bot gives the first answer instantly, but a live manager calls the person who left a phone number. On speed: [Lead response time](/en/blog/lead-response-time/). The AI assistant in our CRM reminds the team about leads with no call, and the bot does not replace the call.

Our experience with online courses: [Online course cases: 35,000 and 25,000 Telegram subscribers from zero](/en/blog/case-online-courses-telegram-audience/). To go through your own lead flow together, [leave a request](/en/request/) for a free audit.

## If Coze does not open

If the site does not open for you, do not lose time: move the same plan to another tool. The knowledge base, the prompt and the 20-question test do not depend on the tool.

- **You need a ready bot for a site or Telegram:** look at Chatbase or the Telegram bot builders in the table.
- **You need an internal assistant over documents:** the self-host option of Dify.
- **You have a developer:** install Coze Studio on your own server, but security and the model bill are yours.

Decision rule: load the base and ask the 20 questions in one day. If fewer than 18 are correct, fix the base first and only then change the tool.

## Data and jurisdiction

Load only public information into the knowledge base: prices, schedules, terms. Before collecting phone numbers, payment details and personal questions on someone else's server, read the service's privacy policy. If you install the open-source version on your own server the data stays with you, and so does security: the README advises assessing risks before exposing it on a public network (registration, the code execution environment, SSRF). Uzbekistan has a personal data law; show your setup to a lawyer if needed.

## Coze, Chatbase, Voiceflow and Dify: compared by criteria

Prices and features rest on the official pages as of December 2026; re-check them yourself.

| Criterion | Coze | Chatbase | Voiceflow | Dify |
|---|---|---|---|---|
| Opens from Uzbekistan | did not open for us | check | check | check; self-host exists |
| Free option | Studio is open source; cloud price not confirmed | no free plan, 7-day trial | trial for agencies | Sandbox, Community self-host |
| Price | not confirmed | from $40/month | on request | Professional $590/year |
| Telegram | in the official documentation | check | not in the official list | check |
| Fits | building an agent with a developer | a ready site bot | chat and voice for a team | a service over documents |

More: [Chatbase](/en/blog/chatbase-for-business/), [Voiceflow](/en/blog/voiceflow-for-business/), [Dify AI](/en/blog/dify-ai-for-business/). On a website bot: [AI chatbot for a website](/en/blog/ai-chatbot-for-website/).

## Questions and answers

### Is Coze free?

The open-source Coze Studio is free (Apache 2.0), but you pay for the server and the model. Check the cloud version's prices on the official page.

### Can I build a Telegram bot in Coze?

According to the official documentation, yes, through a BotFather token. But first check that the service opens for you.

### Does Coze know Uzbek?

It depends on the model connected to the agent. Test Uzbek and mixed questions separately in the 20-question test.

### What can replace Coze?

For a ready website bot, Chatbase, Telegram bot builders or a custom bot. Criteria for choosing: [No-code Telegram bot builders vs a custom bot](/en/blog/no-code-telegram-bot-builders/).

## Conclusion

Coze has a strong no-code environment and an open-source version, but for Uzbekistan the main question is whether the service opens. Test it on your own connection and do not pay without testing. Whatever tool you use, the knowledge base and the 20-question test decide the bot's quality, and a person closes the lead. We can review your ads and reply process in a free audit.

Sources: [Coze Studio README](https://github.com/coze-dev/coze-studio), [publishing to Telegram](https://www.coze.com/open/docs/guides/telegram), [coze.com/premium](https://www.coze.com/premium).

## More on this topic

- [How to build an AI agent: a first no-code agent for your business](/en/blog/build-an-ai-agent/)
- [Chatbase for business: AI chatbot for your site, pricing, setup](/en/blog/chatbase-for-business/)
- [Dify AI explained: pricing, self-hosting and staff knowledge bot](/en/blog/dify-ai-for-business/)
