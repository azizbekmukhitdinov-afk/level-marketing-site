---
title: Telegram bot analytics: funnel, events and cohorts
description: How to measure a Telegram bot funnel: starts, steps, leads, payments and blocks. An event log, a cohort table and rules for what to fix first.
date: 2026-12-01
slug: telegram-bot-analytics
type: article
tags: Telegram bot, analytics, funnel, cohorts, sales
key: telegram-bot-analitikasi
rubric: sotuv
---

**Telegram bot analytics** in many businesses comes down to one number: "how many people are in the bot". That number says almost nothing about sales. To see where money is lost, you have to count every step separately: who opened the bot, who answered the questions, who left a phone number, who paid and who blocked the bot. Below we look at how to build that funnel, how to read it and what to fix first.

## Why a ready-made report is not enough

Telegram does not give a bot owner a ready funnel report the way an ad manager does. The [Bot API](https://core.telegram.org/bots/api) delivers messages and events; storing and counting them is the job of your bot's code. No-code builders sometimes show simple counters, but these are usually limited to "number of users" and "number of messages".

So the first rule is: **the bot must record every important action as an event**. If you don't have a bot yet, plan the event log at the design stage — we covered this in [how to create a Telegram bot](/en/blog/create-a-telegram-bot/). Adding it later costs more, because past months of data never come back.

## The 6 metrics of a bot funnel

Any sales bot — orders, bookings or lead collection — is built like roughly the same staircase. Read it with [sales funnel](/en/blog/what-is-a-sales-funnel/) logic: each step as a percentage of the previous one.

| Metric | What it counts | Formula | Question it answers |
|---|---|---|---|
| Start | New users who pressed /start | number of unique user_ids | Do ads and links bring people? |
| Step completion | People who answered each question | step N / starts | Where do people stop? |
| Lead | People who shared a phone or contact | leads / starts | Are the offer and the number of questions right? |
| Qualified lead | Leads a manager marked as relevant | qualified / leads | Does the bot bring the right people? |
| Payment | People who made a first payment | payments / qualified leads | Can sales turn leads into money? |
| Block | People who blocked the bot | blocks / starts per period | Are the messages annoying? |

You don't have to guess blocks. The Bot API has the `my_chat_member` update: in a private chat it arrives exactly when a user blocks or unblocks the bot ([Bot API, Update](https://core.telegram.org/bots/api#update)). Store it — it is the most honest measure of your broadcast quality.

## The event log: a minimal structure

You don't need a complex analytics system. One table (a database or Google Sheets) is enough if it has these columns:

| Column | Example | Why |
|---|---|---|
| user_id | 123456789 | Link one person across all steps |
| event | start, step_done, lead, paid, blocked | Funnel step |
| step | 2 (question number) | See which question loses people |
| source | ads_reels_dec | Which ad or channel brought the person |
| created_at | 2026-12-01 14:05 | Cohorts and speed |
| meta | service, branch | Segmentation |

For the **source**, use the start parameter: a link like `t.me/your_bot?start=ads_reels_dec` passes that text to the bot. According to Telegram's documentation, the parameter can be up to 64 characters and may use only Latin letters, digits, `_` and `-` ([Bot features, deep linking](https://core.telegram.org/bots/features#deep-linking)). Give a separate parameter to every ad, channel post and partner. How to link from a channel to the bot is covered in [moving Telegram channel subscribers into your bot](/en/blog/move-channel-subscribers-to-telegram-bot/).

Three rules make the log reliable:

- **An event is written once.** If someone presses /start three times, there is one "new start"; the rest are marked separately.
- **Leads and payments come back from the CRM.** The bot doesn't know lead quality or payment — a manager marks that in the CRM. Link the CRM and the bot by user_id or phone number; [what a CRM is and which one suits a small business](/en/blog/crm-for-small-business/) helps with choosing a system.
- **One time zone.** Pick Tashkent time and use it everywhere, otherwise evening leads "move" to the next day.

## The cohort table: counting from when people arrived

A plain monthly report can mislead: some December payments come from people who opened the bot in November. A cohort table groups people by **the week of their first start** and shows what each group did afterwards.

Illustrative example, weekly cohorts:

| Start week | Starts | Lead within 1 day | Lead within 7 days | Payment within 30 days | Block within 30 days |
|---|---|---|---|---|---|
| Week 1 | 400 | 18% | 24% | 6.0% | 9% |
| Week 2 | 520 | 15% | 20% | 4.8% | 14% |
| Week 3 | 380 | 19% | 25% | 6.3% | 8% |

Week 2 stands out: many starts, but fewer leads and payments and more blocks. Usually that means an ad that reached a different audience, or an aggressive broadcast that week. Filtering by the source column finds the cause in minutes. We showed how to build such a table in Google Sheets in [cohort analysis](/en/blog/cohort-analysis/).

## Worked example: an education centre bot

Illustrative example. An English school in Tashkent sends people from ads to a bot. The bot asks 4 questions (age, level, branch, preferred time) and then asks for a phone number. One month's result:

| Step | People | From previous step |
|---|---|---|
| Start | 1,000 | — |
| Question 1 (age) | 860 | 86% |
| Question 2 (level) | 790 | 92% |
| Question 3 (branch) | 760 | 96% |
| Question 4 (time) | 480 | 63% |
| Phone | 300 | 63% |
| Qualified lead | 210 | 70% |
| Booked a trial lesson and paid | 63 | 30% |

The ads cost 6,000,000 soums. So one paying student cost 6,000,000 / 63 ≈ 95,200 soums.

The biggest loss is at question 4: from 760 to 480, which is 280 people. On inspection, the bot asked for the time as free text; people didn't know what to type and left. The question was replaced with three buttons ("morning", "afternoon", "evening"). If that step rises from 63% to 90% and the other rates stay the same:

- Question 4: 760 × 0.90 = 684
- Phone: 684 × 0.63 ≈ 431
- Qualified lead: 431 × 0.70 ≈ 302
- Payment: 302 × 0.30 ≈ 91

For the same 6,000,000 soums you get 91 students, about 65,900 soums each. The budget didn't change — one question was fixed.

## What to fix first

Don't try to improve every step at once. These rules set the order:

| Signal | Likely cause | First step |
|---|---|---|
| One question loses twice as many people as the others | The question is unclear or needs free text | Switch to buttons or remove the question |
| Many starts, few reach question 1 | The greeting is long or doesn't match the ad's promise | Cut the first message to 2–3 lines and repeat the promise |
| Big loss at the phone step | No reason given for the phone number | State a concrete reason, e.g. "a manager will call you back within 30 minutes" |
| Many leads, few qualified | The bot lets everyone through | Add a screening question (budget, district) |
| Many qualified leads, few payments | The problem is sales, not the bot | Check response speed and the sales script |
| Blocks rise after broadcasts | Messages are too frequent or useless | Send less often and segment |

The general order: **start with the biggest loss in absolute numbers that is closest to money**. Fixing a step that loses 5 people before one that loses 50 wastes time. Detailed rules on blocks are in [Telegram bot broadcasts](/en/blog/telegram-bot-broadcast-rules/).

## Common mistakes

- **Counting only "total users".** That number only grows and includes people who blocked the bot.
- **Links without a source.** If every ad leads to the same `t.me/bot` link, you can't tell which creative brought a payment.
- **Bot and CRM kept apart.** The bot says "300 leads", the CRM says "240" — duplicates, test leads, wrong numbers. Compare both numbers in one table.
- **Conclusions from one week.** With 50–100 starts, percentages jump randomly. Collect at least a few hundred starts per variant before deciding.
- **Changing several things at once.** If you change the question, the text and the ad together, you won't know what helped.

## Step by step

1. Write down the funnel steps: start, each question, lead, qualified lead, payment, block.
2. Add an event log to the bot and store the `my_chat_member` update.
3. Create a separate start parameter for every ad and channel.
4. Bring back "qualified lead" and "payment" statuses from the CRM by user_id or phone.
5. Build a weekly cohort table.
6. Find the biggest absolute loss, make one change and watch for 1–2 weeks.

## Questions and answers

### Do I need a developer for bot analytics?

If the bot is your own code, adding an event log is a small task for a developer. If you use a no-code builder, check whether it can send events to an external table or CRM. If not, at least give each ad its own start parameter.

### How do I know someone blocked the bot?

In a private chat the Bot API sends the `my_chat_member` update when a user blocks or unblocks the bot. If you store it, you see the date of the block and which message came before it.

### What conversion rate counts as "good"?

There is no universal norm: it depends on the offer, the price and the audience. Treat your bot's first 4 weeks as the baseline and compare later changes against it.

### Should cohorts be weekly or monthly?

With a few hundred starts a month, use monthly cohorts; with more than a thousand, weekly. When a cohort has too few people, the percentages are unreliable.

## Conclusion

If your bot is a sales tool, measure it the way you measure an ad account: by step, by source and by cohort. Often the way to better results is not a bigger budget but fixing one awkward question. If you want to know where your bot and ads are losing money, request a free audit from Level Marketing and we'll go through your funnel together.

## More on this topic

- [Collecting leads with a Telegram bot: a guide for business](/en/blog/telegram-bot-for-leads/)
- [Cohort analysis: a customer retention table in Google Sheets](/en/blog/cohort-analysis/)
- [What an advertising report should include](/en/blog/what-an-ad-report-should-include/)
