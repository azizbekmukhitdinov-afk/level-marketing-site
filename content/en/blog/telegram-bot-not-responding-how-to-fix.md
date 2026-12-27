---
title: Telegram bot not responding: how to fix it
description: Telegram bot not responding, how to fix it: check the token, webhook or polling, the server, group privacy mode and 429 errors with a step-by-step routine.
date: 2026-12-27
slug: telegram-bot-not-responding-how-to-fix
type: article
tags: Telegram bot, webhook, errors, Bot API
key: telegram-bot-javob-bermay-qolsa-sabablari-va-yechim
rubric: smm
cohort: biz3
---

Telegram bot not responding, how to fix it: the usual causes are a stopped server, a changed token, a wrong webhook or a bot that cannot see messages in a group. Check the token with getMe first, then the webhook status with getWebhookInfo. These two calls often find the cause within minutes.

## Cause table

| Symptom | Likely cause | Fix |
|---|---|---|
| Silent to everyone | Server or program stopped | Restart, read logs |
| getMe returns an error | Token changed or wrong | Copy the current one from BotFather |
| No updates although code runs | Webhook and polling conflict | deleteWebhook or fix the webhook |
| Silent in a group | Privacy mode on | Address it by command or make it admin |
| Delays, 429 | Limit exceeded | Wait retry_after, queue |
| Silent for one person | They blocked the bot | Mark it in your database |

## Step 1: token and getMe

Call https://api.telegram.org/bot<TOKEN>/getMe in a browser or program ([Bot API](https://core.telegram.org/bots/api)). “ok: true” with the bot name means the token works. The token is secret: keep it out of screenshots and public repositories. If it leaks, renew it in BotFather and replace it on the server.

## Step 2: webhook or polling

Updates arrive either through getUpdates (polling) or a webhook, never both. If getWebhookInfo shows an empty url, polling is used; if it has a url, read the error field.

Webhook requirements ([Bots FAQ](https://core.telegram.org/bots/faq)):

- a valid SSL certificate;
- port 443, 80, 88 or 8443;
- no redirects;
- the certificate name matches your domain exactly.

Unclaimed updates are stored for no more than 24 hours, so if the server is down longer, those messages are lost.

## Step 3: server and code

Find the latest error in your logs. Common ones: memory exhausted, database not connecting, a library update, or a computer going to sleep. Do not run a bot on a laptop, because sleep mode or a dropped connection will stop it. For hosting advice see [choosing hosting for a bot](/en/blog/how-to-choose-hosting-for-a-telegram-bot/).

## Why a bot is silent in a group

With privacy mode on, a bot sees only commands addressed to it, replies to it and certain service messages ([Bots FAQ](https://core.telegram.org/bots/faq)). If it needs every message, turn privacy mode off in BotFather or make it an admin. Bots generally do not see other bots' messages.

## From Level Marketing's experience: a silent bot loses leads

We are a marketing agency in Tashkent, three years old, trusted by more than 30 brands. If ads run while the bot is silent, people do not write twice and the money is already spent. We advise testing the bot every morning and showing a backup route, such as an operator's phone number.

Our rule is to answer a lead within 30 minutes, so if the bot lags, a person has to step in. Our CRM has an AI assistant that reminds the team about leads with no call; a similar check can be built in a simple spreadsheet.

Another useful habit: before every ad launch, walk the whole path in the bot, from /start to an order and a message to the operator. You will catch a fault before a customer does.

If you want the path from ad to bot checked, [request a free audit](/en/request/).

## Limits and blocks

A 429 error means you are sending too fast: wait the number of seconds in retry_after and resend. Exact figures are in [Bot API limits](/en/blog/telegram-bot-api-rate-and-file-size-limits/). A “Forbidden” error often means the user blocked the bot or it was removed from a group, so stop sending there.

## Keeping it from happening again

1. Make the process restart automatically (systemd or your platform setting).
2. Keep error logs and review them weekly.
3. Set up a monitor that sends a test message every hour.
4. Write down who holds the token and server access.
5. Do not mute alerts: BotFather warns owners of popular bots about problems ([Bot Features](https://core.telegram.org/bots/features)).

For menu and command problems, see the [setup guide](/en/blog/how-to-set-up-bot-menu-and-commands-in-botfather/).

## A ten-minute diagnostic list

Copy it for your developer or yourself:

1. Send /start from another account: is it broken for everyone?
2. Call getMe: does the token work?
3. Call getWebhookInfo: url, last error and pending update count.
4. Is the server process running and what is the last log line?
5. Are disk and memory full?
6. Has the domain or SSL certificate expired?
7. What changed last: update, password, token?

Illustrative example: on Monday morning the bot went silent. getMe worked, but getWebhookInfo showed an SSL error because the certificate had expired on Sunday. After renewal the bot was back in five minutes. Put every expiry (domain, certificate, hosting payment) in a calendar.

## What to tell customers

While the bot is down, post a temporary phone number in the channel or profile description. After recovery, go through unanswered requests; with polling, updates from the last 24 hours can still be fetched. In a late reply, apologise and answer the actual question instead of sending a template.

## Questions and answers

### What if a no-code builder bot is silent?

Check the subscription, the bot connection and token inside the platform, then contact support.

### What if it ignores only some people?

Usually they blocked the bot or your code fails for their case. Search the logs for their chat IDs.

### What if replies are slow?

Move heavy work into a queue, answer the webhook quickly and check server resources.

### What if the bot is off for several days?

Unclaimed updates are kept no longer than 24 hours, so older messages are lost. After restarting, contact important customers yourself, but do not send advertising without consent.

## Summary

Check in order: token, webhook, server, permissions, limits, and add monitoring. To stop losing customers from ads, use the [free audit](/en/request/).

## More on this topic

- [How to create a Telegram bot: from BotFather to your first lead](/en/blog/create-a-telegram-bot/)
- [Telegram bot analytics: funnel, events and cohorts](/en/blog/telegram-bot-analytics/)
- [Collecting leads with a Telegram bot: a guide for business](/en/blog/telegram-bot-for-leads/)
