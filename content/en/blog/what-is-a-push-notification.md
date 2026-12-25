---
title: What is a push notification? Types, examples and rules
description: A push notification is a short message from an app or website on a screen. Types, getting permission, sample copy and the metrics to track.
date: 2026-12-25
slug: what-is-a-push-notification
type: article
tags: push notification, mobile marketing, customer retention
key: push-bildirishnoma-nima
rubric: target
cohort: biz
---

A push notification is a short message that an app or website shows on a phone or computer screen even when the program is closed. It reports order status, recalls an abandoned cart or announces a promotion. Sending one requires the user’s permission.

## Types of push notifications

| Type | Example | Job |
|---|---|---|
| Transactional | “Your order is on the way” | service information |
| Reminder | “Trial lesson tomorrow at 15:00” | prevent a missed visit |
| Marketing | “Free delivery today” | sales |
| Abandoned cart | “Two items are still in your cart” | finish the purchase |
| Security | “Sign-in from a new device” | protection |

People expect transactional messages but often not promotional ones, so it is sensible to ask consent for them separately and set different frequencies.

## How permission works

The operating system asks the user. On Android 13 and later an app must request notification permission separately ([Android documentation](https://developer.android.com/develop/ui/views/notifications/notification-permission)). On iPhone, web push works only if the site has been added to the Home Screen as a web app ([WebKit announcement](https://webkit.org/blog/13878/web-push-for-web-apps-on-ios-and-ipados/)), as of December 2026.

In practice, do not ask in the first second. Explain the benefit first (“Shall we tell you when your order arrives?”), then show the system dialog, and do not nag people who say no.

## Sample copy

A good push says three things: what happened, why it matters and what to do.

| Situation | Weak | Stronger |
|---|---|---|
| Cart | “Keep shopping!” | “The size 41 trainers are still in your cart. Complete the order” |
| Course | “We have news” | “Free lesson Friday 18:00. Reserve a seat” |
| Delivery | “Status changed” | “The courier will arrive in 30 minutes” |

Keep it short, since screens cut long text. Put the key word in the title, avoid a pile of emoji and never invent urgency.

## From Level Marketing's experience: no message left unanswered

We are a three-year-old Tashkent marketing agency trusted by more than 30 brands. A rule that matters to us is fast reply: we aim to answer a lead within 30 minutes, and the AI assistant in our CRM reminds the team about enquiries that have had no call. So we value notifications first as a working tool inside the team.

Our advice: before using push as an advertising channel, use it for service, such as order, booking and payment status. If people find those useful they will not switch off your next offer. Deciding who picks up an ad enquiry and when belongs to the same plan. We can review that path in a [free audit](/en/request/).

## Frequency and timing

More than a few promotional messages a week irritates many users, but there is no exact norm; it depends on the product. Check your own data: if uninstalls or notification opt-outs rise after sends, slow down. Do not send at night, segment by interest, and do not promote to a recent buyer the item they just bought.

## Metrics

| Metric | Meaning |
|---|---|
| Opt-in rate | how many agreed |
| Delivered | how many arrived |
| Open rate | share who tapped |
| Target action | purchase, booking |
| Opt-outs | sign of overdoing it |

Do not judge on open rate alone: a loud title may be tapped without selling. For alternatives see [Telegram bot broadcasts](/en/blog/telegram-bot-broadcast-rules/) and [OneSignal](/en/blog/onesignal-for-business/).

## What to use instead

Without an app there is no need to build one just for push. Many customers in Uzbekistan use Telegram, so a bot or channel is often cheaper. SMS suits service messages but each one costs money and promotional SMS carry their own rules ([SMS advertising rules](/en/blog/sms-advertising-rules-uzbekistan/)). Choose by where customers reply, not by technology.

## A sample flow for an online shop

The flow below is illustrative. Each step has one job and a stop condition.

| When | Message | Cancelled if |
|---|---|---|
| Order placed | “Order received, we will tell you the courier time” | — |
| An hour before delivery | “Courier on the way” | order cancelled |
| Cart waits 3 hours | “The item is still in your cart” | bought |
| After 14 days | “A matching accessory is available” | marketing switched off |

Three of the four messages are service messages, which helps avoid annoying people. Send the cart reminder once and check the result before trying a second.

## Safety and testing

Never put a card number, password or confirmation code in a notification, as others may see the screen. Explain data handling in your privacy policy and check personal data requirements with a lawyer. When testing, change one thing at a time, split the audience into two equal halves and compare purchases, not just opens.

## Questions and answers

### How is push different from SMS?

Push goes through an app or browser and needs internet; SMS arrives on the phone number without an app.

### Can I send without permission?

No. The system will not show it without consent, and working around that is wrong.

### Does a small shop need push?

Usually not without an app. Fix Telegram and phone handling first.

### Why are my pushes ignored?

Generic text, bad timing or unclear benefit. Change one element at a time and compare.

## Conclusion

A push notification is a short, useful message sent with consent. Start with service messages, watch frequency and measure sales. A [free audit](/en/request/) can help plan your channels.

## More on this topic

- [OneSignal for business: push, free plan and shop flows](/en/blog/onesignal-for-business/)
- [Telegram bot broadcasts: 7 rules so customers don't block you](/en/blog/telegram-bot-broadcast-rules/)
- [SMS advertising rules in Uzbekistan 2026: after 1 November](/en/blog/sms-advertising-rules-uzbekistan/)
