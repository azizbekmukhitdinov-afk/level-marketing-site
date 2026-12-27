---
title: Telegram Bot API rate and file size limits (2026)
description: Telegram Bot API rate and file size limits: messages per second, the 429 error, file sizes, and a formula with a table to estimate broadcast time.
date: 2026-12-27
slug: telegram-bot-api-rate-and-file-size-limits
type: article
tags: Telegram Bot API, limits, broadcasting, 429
key: telegram-bot-api-limitlari-xabar-va-fayl-boyicha
rubric: smm
cohort: biz3
---

Telegram Bot API rate and file size limits: one message per second to a single chat, up to 20 per minute in a group and about 30 per second when broadcasting. On the standard server a bot can upload files up to 50 MB and download up to 20 MB. Going over returns a 429 error.

## Message limits

According to the [Bots FAQ](https://core.telegram.org/bots/faq) and [Bot API](https://core.telegram.org/bots/api), as of December 2026:

| Situation | Limit |
|---|---|
| One chat | 1 message per second (short bursts may pass) |
| Group | 20 per minute |
| Free broadcast | about 30 per second |
| Paid broadcast | up to 1000 per second |
| Text message | 4096 characters |
| Media caption | 1024 characters |

Paid broadcasting is enabled in @BotFather: each message above 30 per second costs 0.1 Stars, and the bot needs at least 100,000 Stars on its balance and 100,000 monthly active users. Most companies do not need it.

## File limits

| Action | Standard server | Your own local Bot API server |
|---|---|---|
| Upload (multipart) | 50 MB, photos 10 MB | 2000 MB |
| Send by URL | photos 5 MB, other 20 MB | — |
| Download a file | 20 MB | no limit |

The local server is Telegram's open-source program that you run yourself ([Bot API](https://core.telegram.org/bots/api)). Most bots are fine with the standard one. A file already sent can be resent by file_id without uploading again.

## Estimating broadcast time

Formula: time (seconds) = subscribers × messages ÷ 30.

Illustrative example: 9,000 subscribers, 1 message: 9,000 ÷ 30 = 300 seconds, or 5 minutes. 45,000 subscribers, 2 messages: 90,000 ÷ 30 = 3,000 seconds, or 50 minutes. 180,000 subscribers, 1 message: 6,000 seconds, or 100 minutes.

| Subscribers | Messages | Approximate time |
|---|---|---|
| 1,800 | 1 | 1 minute |
| 9,000 | 1 | 5 minutes |
| 45,000 | 2 | 50 minutes |
| 180,000 | 1 | 100 minutes |

The FAQ suggests spreading large notifications over several hours (for example 8–12).

## Handling the 429 error

The response has a retry_after field: wait that many seconds and resend. Build a queue with separate counters for chats and groups. Do not retry a failed message at once, or the limit will last longer.

- Record the result of every send.
- Stop sending to users who blocked the bot.
- Keep order-status messages apart from ads.
- Do not overload one person: see [broadcast rules](/en/blog/telegram-bot-broadcast-rules/).

## From Level Marketing's experience: choose who to write to first

We are a marketing agency in Tashkent, trusted by more than 30 brands. Limits are a technical matter, while broadcast results depend on the segment: instead of one message to everyone, group people by interest. A small segment rarely hits a limit.

Where leads are cheap, the flow is large: across our ad accounts the average lead costs $0.49 in medicine and $0.39 in electronics stores. Such businesses grow a bot base quickly and need a queue from the start. Our rule is to answer a lead within 30 minutes, so a broadcast should not leave customers waiting.

Calculate the technical limit once, then spend your time on the offer and the segment, because those change the result.

To check your base and broadcast plan, [request a free audit](/en/request/).

## Common planning mistakes

Bot owners often make three mistakes. They send everything at once, so 429 errors arrive and some messages are lost. They upload a large video every time, although saving the file_id saves traffic and time. And they push several promotions a day, so people block the bot and the base shrinks.

For a test, send to a group of 100 people first, check errors and only then to everyone. If your customers are not yet in the bot, see [how to move channel subscribers into your bot](/en/blog/move-channel-subscribers-to-telegram-bot/). For the server side read [choosing hosting](/en/blog/how-to-choose-hosting-for-a-telegram-bot/).

## How a queue works

A queue is a list of outgoing messages from which the program takes one at a time within the limit. A simple scheme: order statuses get high priority, ads low. An order message then does not get stuck behind a broadcast.

Illustrative example: while broadcasting to 30,000 people, 200 orders arrive. The broadcast takes 30,000 ÷ 30 = 1,000 seconds, about 17 minutes. With order confirmations in a separate priority queue, customers do not wait and the broadcast lasts only a few seconds longer.

## Groups and channels

A group allows 20 messages a minute, so a helper bot should answer with one precise message rather than a chain. Send the same notice to several groups with gaps, not at once, and reuse file_id instead of re-uploading a large file.

## Big files

For video or catalogues over 50 MB there are three routes: post the file in a channel and share the link, run a local Bot API server, or compress it. Test each on a customer's phone: does it open and how long does it load?

## Questions and answers

### What happens if I send 100 messages in one second?

You get a 429 error. In free mode a bot should stay around 30.

### How does a bot send a video over 50 MB?

Use a local Bot API server, up to 2000 MB, or post the file in a channel and share a link.

### Can limits change?

Yes, Telegram can change them. Check the official page before planning.

## Summary

Roughly 30 messages per second, 20 per minute in a group and files up to 50 MB. Three supports: a queue, retry_after and segmentation. A [free audit](/en/request/) helps organise Telegram sales.

## More on this topic

- [Telegram bot broadcasts: 7 rules so customers don't block you](/en/blog/telegram-bot-broadcast-rules/)
- [Telegram bot analytics: funnel, events and cohorts](/en/blog/telegram-bot-analytics/)
- [Collecting leads with a Telegram bot: a guide for business](/en/blog/telegram-bot-for-leads/)
