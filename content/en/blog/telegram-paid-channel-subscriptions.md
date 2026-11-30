---
title: Telegram paid channel subscriptions with Stars: a setup guide
description: Paid Telegram channel subscriptions with Stars: how to create the link, how to price it, how to calculate churn and when the model pays off for a school or an expert.
date: 2026-12-01
slug: telegram-paid-channel-subscriptions
type: article
tags: Telegram, paid subscriptions, Telegram Stars, online education
key: telegram-pullik-obuna-kanal
rubric: biznes
---

To charge for access to a private Telegram channel you no longer need a separate bot or manual payment checks: the channel owner can create an invite link that requires a monthly payment in Telegram Stars. It is a handy tool, but it does not suit every business. This article covers how the mechanics work, how to calculate the price, how to measure subscriber churn and when the model pays off for a training centre or an expert.

## How Star subscriptions work

Telegram announced Star subscriptions for channels in August 2024 ([Telegram blog](https://telegram.org/blog/superchannels-star-reactions-subscriptions)). The mechanics are simple:

- The subscription works for a **private channel** through a special invite link.
- The link carries a monthly price in Stars. For now the only available period is 30 days ([Telegram API docs](https://core.telegram.org/api/subscriptions)).
- A user opens the link, pays and joins the channel automatically. Every 30 days the Stars are charged from their balance again.
- A subscriber can cancel at any time. If they leave the channel without cancelling, they can come back without paying again within the period already paid for.
- The Stars you receive go to the channel's balance. You can withdraw them to a TON wallet through Fragment or spend them on Telegram Ads; according to the API docs, ads bought with Stars from the channel balance come at a rate with a 30% discount ([Telegram Stars API](https://core.telegram.org/api/stars)).

The maximum monthly price, the minimum withdrawal amount and the waiting period before withdrawal are set in Telegram's configuration and change from time to time. Check the exact figures in the app itself, in the link creation screen and the channel's revenue section. Telegram's commission is shown there too; make sure it is in your calculation.

## How to create the link

Menus differ slightly between app versions, but the path is roughly this:

1. Open the channel and go to its settings (channel name → "Edit").
2. Under "Channel type", make sure the channel is private.
3. "Manage invite links" → "Create a new link".
4. Turn on "Require Monthly Fee" and enter the price in Stars.
5. Name the link, for example "English B1 — December". The name later helps you see how many subscribers came from which link.

One channel can have several paid links. If you create separate links for your website, your Instagram bio and a partner channel, you will see which source brings paying subscribers. Basic channel setup is covered in [How to create a Telegram channel for business: step by step](/en/blog/create-a-telegram-channel/).

## Who it suits and who it does not

A paid channel is a product. For people to keep paying every month, the channel has to deliver new value every month. The table helps you decide.

| Situation | Paid Stars channel | Better alternative |
|---|---|---|
| An expert publishes new analysis, signals or lessons every week | Good fit | — |
| A training centre wants a "club" for course graduates | Good fit if there is new material every week | — |
| A one-off course or webinar | Poor fit: you need a one-time payment | Payment via a bot or website |
| A shop or cafe gathering customers | Poor fit: people come for discounts | Free channel + promotions |
| A high-ticket B2B service | Poor fit | Contract and invoice |
| The audience does not know how to buy Stars | Careful: conversion will drop | Teach them in the free channel first |

A simple rule: if you cannot deliver at least 8–12 genuinely new and useful posts a month, a paid subscription will soon turn into a churn problem. If you want to sell a single product, [Telegram Mini Apps for business: catalogs, booking, payments](/en/blog/telegram-mini-apps-for-business/) or payment through a bot works better.

## How to choose the price

When you convert a Stars price into soums, account for three layers: what the user pays to buy Stars, Telegram's commission and the rate at which you withdraw. The gap between them can be noticeable, so calculate the price backwards from the amount you actually keep.

Ask three questions:

- **What does the alternative cost?** How much would the same knowledge cost on an offline course or in a one-to-one consultation? A monthly subscription should usually be several times cheaper.
- **What does a subscriber get in a month?** If they make one useful decision or avoid one mistake in a month, what is that worth in money?
- **What is the cost of leaving?** The higher the price, the more people leave after the first month.

More on pricing logic: [How to set prices for a product or service: pricing methods](/en/blog/how-to-set-prices/).

## Worked example

The figures below are an **illustrative example**. An English school in Tashkent opens a private IELTS preparation channel: 3 lesson posts a week, 1 live review and exercises.

| Metric | Value |
|---|---|
| Free channel subscribers | 6,000 |
| Clicked the paid link (per month) | 600 (10%) |
| Completed payment | 90 (15%) |
| Monthly price, net amount kept | 60,000 soums |
| Monthly churn | 25% |

Month one: 90 × 60,000 = 5.4 million soums. In month two, 25% of the 90 leave, 67 stay, and another 90 join: 157 subscribers, 9.4 million soums. If 90 new subscribers arrive every month and churn is 25%, the channel levels off at about 90 / 0.25 = 360 subscribers. That is 21.6 million soums a month.

Now with 15% churn: 90 / 0.15 = 600 subscribers, 36 million soums a month. Cutting churn by 10 points is almost the same as doubling the flow of new subscribers. That is why the main job in a paid channel is retention, not advertising.

Average subscriber "lifetime" = 1 / churn. At 25% that is 4 months, so one subscriber brings 240,000 soums. The cost of acquiring one paying subscriber should be well below that; the logic is covered in [LTV:CAC ratio: calculating it on margin and what 3:1 means](/en/blog/ltv-to-cac-ratio/).

## How to reduce churn

Before cancelling, people usually send signals: they stop opening posts and skip live sessions. These practices lower churn:

- **The first 7 days.** A new subscriber should see a result at once: a "start here" post, links to the 5 most useful materials, a plan for the first week. On navigation: [Telegram channel navigation](/en/blog/telegram-channel-navigation/).
- **A fixed schedule.** For example, Monday is a lesson, Wednesday an exercise, Friday a review. When people know what to expect and when, they keep paying. On frequency: [how often to post on Telegram](/en/blog/how-often-to-post-on-telegram/).
- **A month-end "report" post.** A list of "what happened in the channel this month" reminds subscribers what they pay for.
- **Archive value.** Point out that new subscribers also get the older materials; that justifies the price.
- **Learn from leavers.** Look at the list of expired subscriptions and send some of them a short survey: what was missing?

A general article on the formula and early signals: [Customer churn rate: formula, early warning signs and win-back](/en/blog/customer-churn-rate/).

## Launch plan

1. For 2–4 weeks, test the paid channel's topic in the free channel: which posts are saved and forwarded most?
2. Write a 4-week content plan for the paid channel in advance.
3. Calculate the price backwards from the net amount.
4. Create a separate paid link for each source.
5. Publish an open sample of "what is inside" in the free channel: one full lesson for free.
6. Give a short guide on buying Stars; many users will do it for the first time.
7. Every month: new subscribers, leavers, churn, revenue. Four numbers.

## Common mistakes

- **Closing the free channel entirely.** People come to the paid channel from the free one. Keep the free shop window.
- **Seeing the price in Stars and not calculating it in soums.** Commission and exchange-rate gaps can take a noticeable share of expected revenue.
- **Repeating content in the free channel.** If paid materials appear for free a week later, there is no reason to pay.
- **Promising refunds.** Star purchases are generally final ([Stars terms](https://telegram.org/tos/stars)). Say it plainly: you can cancel at any time and next month will not be charged.
- **Relying on Stars only.** Some customers prefer to pay by card. Keep an alternative payment route for larger packages.

## Questions and answers

### Can a public channel be made paid?

No, Star subscriptions work through an invite link to a private channel. A practical set-up: the public channel is a free shop window, the private channel holds the paid content.

### If a subscriber leaves the channel, do they get their money back?

No. If they did not cancel, they can return without paying again within the paid period. If they cancel, next month is not charged.

### How do Stars become money?

Stars on the channel balance are withdrawn to a TON wallet through Fragment or spent on Telegram Ads. The minimum amount and waiting period are shown in the app. Check the tax and currency rules for converting cryptocurrency into soums with your accountant in advance.

### How many subscribers should I have before starting?

There is no fixed threshold, but without an active audience in the free channel the conversion to a paid link will be very low. Grow the free channel first: [How to grow a Telegram channel from zero](/en/blog/grow-a-telegram-channel/).

## Conclusion

Star subscriptions automate payment for experts and training centres, but success is decided by the value the channel delivers every month, not by the technology. Price from the net amount, track churn monthly and keep the free channel as your shop window. If you want to check a plan for turning your Telegram audience into a paid product, book a free audit with Level Marketing and we will review your channel and funnel.

## More on this topic

- [Telegram channel statistics: how to read them and report monthly](/en/blog/telegram-channel-statistics/)
- [Personal brand: where an expert should start](/en/blog/personal-brand-where-to-start/)
- [Customer churn rate: formula, early warning signs and win-back](/en/blog/customer-churn-rate/)
