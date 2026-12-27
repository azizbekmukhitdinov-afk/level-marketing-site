---
title: How to choose hosting for a Telegram bot
description: How to choose hosting for a Telegram bot: polling or webhook, VPS or serverless, Uzbekistan data rules, a monthly cost example and deployment steps.
date: 2026-12-27
slug: how-to-choose-hosting-for-a-telegram-bot
type: article
tags: Telegram bot, hosting, server, webhook
key: telegram-botni-serverga-joylash-va-hosting-tanlash
rubric: smm
cohort: biz3
---

How to choose hosting for a Telegram bot: pick a place where it runs around the clock, such as a VPS, a cloud platform or serverless. With polling the program runs continuously, while a webhook needs a server with an HTTPS address. A small business bot is usually fine on a cheap VPS or serverless, not on a laptop.

## Choose polling or webhook first

The hosting choice depends on how the bot receives updates.

| Feature | Polling (getUpdates) | Webhook |
|---|---|---|
| Domain and SSL | Not required | Required |
| Program | Always running | Answers on request |
| Suitable hosting | VPS, persistent process | VPS, platform, serverless |
| For testing | Easy | Harder |

Both cannot work at once. A webhook needs port 443, 80, 88 or 8443, a valid certificate and no redirects ([Bots FAQ](https://core.telegram.org/bots/faq)). Unclaimed updates are kept no longer than 24 hours ([Bot API](https://core.telegram.org/bots/api)).

## Types of hosting

| Type | Good when | Drawback |
|---|---|---|
| VPS | Several bots, a database, full control | You configure and update it |
| Platform (PaaS) | Quick launch with little server know-how | Price and limits depend on the platform |
| Serverless | Light or uneven traffic | Not for long tasks |
| Bot builder | A simple bot without code | Data and features sit on the platform |
| Your own computer | Testing only | Sleep, internet and power cuts |

For example, the Cloudflare Workers free plan allows 100,000 requests a day, resetting at midnight UTC ([official documentation](https://developers.cloudflare.com/workers/platform/limits/), as of December 2026). Check other providers' prices and limits on their own pages. If you will not write code, see [no-code bot builders](/en/blog/no-code-telegram-bot-builders/).

## Deployment steps on a VPS

1. Choose a server and operating system and create an SSH key.
2. Move the program over; keep the token in an environment variable, not in code.
3. Install libraries and run the bot manually.
4. Set up automatic restarts (systemd or a container).
5. For a webhook, connect a domain and HTTPS, then call setWebhook.
6. Turn on backups and logs.
7. Verify with getWebhookInfo or a test message.

If something fails, read [why a bot is not responding](/en/blog/telegram-bot-not-responding-how-to-fix/).

## Where customer data is stored

If the bot collects names and phone numbers, personal data law applies. Since the March 2026 amendment, article 27¹ of Uzbekistan's [ZRU-547](https://lex.uz/docs/4396419) requires biometric and genetic data and data of users of telecom operators working in Uzbekistan to be stored in the country; other data may be kept abroad under conditions (a country with equivalent protection, approved contractual clauses or compliance with international standards). Check this with a lawyer before picking a foreign server and publish a [privacy policy](/en/blog/website-privacy-policy-uzbekistan/).

## From Level Marketing's experience: the server is the last link of an ad

We are a marketing agency in Tashkent, three years old, with more than 25 specialists. Managing ad budgets (over $600,000 in Meta accounts), we know the most frustrating case is an ad that runs while nobody answers the customer. So we advise starting from the risk of downtime, not from the hosting price.

In electronics and tool stores leads are cheap (on average $0.39 across our accounts), so the flow is large; such a business needs a bot that stays up and passes orders to an operator quickly. Even with a small budget, name one person to check the server daily.

Prepare this monitoring routine before the ads go live.

If you want the path from ad to bot reviewed, [request a free audit](/en/request/).

## Cost: an illustrative example

Count monthly. The figures are illustrative; get real ones from your provider.

| Item | Per month, soums |
|---|---|
| VPS | 80,000 |
| Domain (120,000 a year ÷ 12) | 10,000 |
| Backups | 20,000 |
| Developer check (1 hour) | 150,000 |
| Total | 260,000 |

Per year: 260,000 × 12 = 3,120,000 soums. The biggest part is often not the server but the person's time. With a free plan, remember that the bot stops when the limit is reached.

## Six questions before choosing

Write answers down before opening a provider page so you do not overbuy.

| Question | Why it matters |
|---|---|
| How many messages a day? | Sets limits and resources |
| Is there a database? | Serverless may not be enough |
| What data is collected? | Affects storage location |
| Who configures and watches? | A VPS needs a technical person |
| Which card pays? | The service must accept it |
| Is moving easy? | Avoid lock-in |

Illustrative example: a flower shop in Tashkent receives 40 orders a day, stores them in a database, and a developer checks the bot monthly. A small VPS with daily backups is enough; with serverless the database would sit in a separate service. A bot receiving 4,000 messages a day needs a queue and monitoring.

## Minimum security

Keep tokens and passwords out of the code, log in with an SSH key, close unused ports and update libraries. Store a backup elsewhere and test restoring it monthly, since a backup that cannot be restored is useless. Server and domain should sit on the company's account, not a developer's.

## When to move

Review the plan if messages lag, memory is always full, no backups run or a free limit ends mid-month. Before moving, export the database, call setWebhook again at the new address and do not switch off the old server at once; compare for a day or two.

## Questions and answers

### Is free hosting enough?

It can be for testing and a tiny bot, but plans that put the service to sleep do not suit an order bot. Read the limits and terms.

### Must the server be in Uzbekistan?

It depends on the data you collect. Check the legal requirements with a lawyer.

### Who deploys the code?

A developer or technical employee. Ask for server access, the token and the backup routine in writing.

## Summary

First choose the method (polling or webhook), then the type of hosting, data requirements and backups. Never leave a bot without an owner. A [free audit](/en/request/) helps you sell more through it.

## More on this topic

- [How much a Telegram bot costs: builder vs custom development](/en/blog/telegram-bot-cost/)
- [How to create a Telegram bot: from BotFather to your first lead](/en/blog/create-a-telegram-bot/)
- [Telegram bot payments: provider, payment link or Stars](/en/blog/telegram-bot-payments/)
