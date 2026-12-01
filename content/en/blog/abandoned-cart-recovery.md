---
title: Abandoned cart recovery: causes, measurement and fixes
description: What to do when shoppers add items to the cart and leave: how to measure cart abandonment, what to fix on the site, Telegram, SMS and call reminders, and retargeting.
date: 2026-12-01
slug: abandoned-cart-recovery
type: article
tags: online store, abandoned cart, conversion rate, retargeting, reminder messages
key: tashlab-ketilgan-savat
rubric: sotuv
---

The most expensive loss for an online store is a shopper you paid to bring in with ads, who picked a product, added it to the cart and never placed the order. They have already shown interest, so winning them back costs less than finding someone new. This article covers how to measure cart abandonment, how to find the cause, what to fix on the site and which channel to use for reminders.

## How to measure cart abandonment

The core metric is simple: what share of sessions with a cart did not end in an order.

**Abandonment rate = (sessions with add-to-cart − sessions with an order) ÷ sessions with add-to-cart × 100%**

A single overall percentage tells you little, though. Split the funnel into steps so you can see where people drop off.

| Step | What we count | What it tells you |
|---|---|---|
| Add to cart | AddToCart event | The product page works |
| Open the cart | Cart page views | The shopper is considering a purchase |
| Start checkout | Visits to the checkout page | Price and delivery terms are acceptable |
| Enter contact details | Phone number entered | You can now send a reminder |
| Order | Purchase event or an order in the CRM | The final result |

If many people open the cart but never start checkout, the problem is price or the delivery fee. If they start checkout but don't enter a phone number, the problem is the form itself. You can track these events in your site analytics or with Meta Pixel [standard events](https://developers.facebook.com/docs/meta-pixel/reference). For conversion rate in general, see [What is conversion rate? How to calculate and improve it](/en/blog/what-is-conversion-rate/).

## Why people abandon carts

It helps to split the reasons into two groups, because each needs a different response.

**Group one: people who were never really going to buy.** They compare prices, "park" an item to come back to later, or are just browsing. You can't win them all back, and you don't need to try.

**Group two: people who wanted to buy, but something got in the way.** This is the group to work on. Typical barriers:

- The delivery fee appeared only at the last step and came as a surprise.
- The delivery time is vague: "1–7 days" doesn't inspire confidence.
- The form is long: registration, email, every part of the address in a separate field.
- On a phone the page loads slowly or the button sits off-screen.
- The right payment method is missing: the shopper wants to pay cash and the site only takes cards, or the other way round.
- A question came up about size, colour or warranty, and there was no answer.
- The returns policy isn't stated, so the shopper decided not to risk it.

## What to fix on the site first

Reminders deal with the consequences. Reduce the cause first, or the same loss will repeat every month.

- **Show the delivery fee early.** On the product page or in the cart, add a line such as "Tashkent: X soums, free over Y soums."
- **Shorten the form.** Name and phone number are enough for a first order; an operator can confirm the address on a call.
- **Don't force registration.** Let people check out as guests.
- **Make the phone number the first field.** Even if the shopper leaves at the next step, you can still reach them.
- **Test on a phone.** Page speed matters most in the cart; we covered it in [Website speed: how a slow page wastes your ad leads](/en/blog/website-speed/).
- **Add a short FAQ next to the cart:** delivery times, payment methods, returns terms.
- **Add a "Contact an operator" button**, via Telegram or a call. Some shoppers ask a question first and order afterwards.

## Reminders: Telegram, SMS or a call

To send a reminder you need the shopper's contact details. That's why asking for the phone number at the start of checkout matters so much. Each channel has its own limits.

| Channel | When it works | Limitation |
|---|---|---|
| Phone call | Expensive item, phone number available | Operator time; you need to call within 30–60 minutes |
| Telegram bot | The order was placed in the bot, or the shopper started the bot | The bot can't message first |
| SMS | Phone number available, no other channel | Rules for advertising SMS and text length |
| Retargeting ads | No contact, but a Pixel event was recorded | Needs budget, slower results |

A key point about Telegram: according to Telegram's documentation, [bots can't start conversations](https://core.telegram.org/bots). A user has to message the bot first or add it to a group. So a Telegram reminder only works for shoppers who built their cart in the bot or have started it. For taking orders through a bot, read [Telegram order bot: menu, cart and the operator's order card](/en/blog/telegram-order-bot/); on message frequency, see [Telegram bot broadcasts: 7 rules so customers don't block you](/en/blog/telegram-bot-broadcast-rules/).

If you use SMS, check the requirements for promotional messages: [SMS advertising rules in Uzbekistan 2026: after 1 November](/en/blog/sms-advertising-rules-uzbekistan/). The safest approach is to write the reminder as a service message ("Your order wasn't completed") with no promotional promises.

## Reminder message templates

Send reminders as a sequence, but no more than three. Don't offer a discount in the first message, or shoppers will learn to abandon carts on purpose and wait for it.

**Message 1 (after 1 hour), an offer of help:**
"Hello! You left [product name] in your cart. You can finish your order here: [link]. If you have a question about size or delivery, reply here and an operator will answer."

**Message 2 (after 24 hours), removing a barrier:**
"[Product name] is still waiting for you. Delivery in Tashkent takes 1 day, and you can pay on delivery. Order: [link]."

**Message 3 (after 72 hours), optional offer:**
"Free delivery on the items in your cart is available for the next 48 hours. Order: [link]."

The offer in the third message isn't a discount; it removes a barrier, since the delivery fee is often the main reason. Every message has one action, a link or a question to an operator, never "comment below."

## Retargeting people who added to cart

A shopper who left no contact details can only be brought back with ads. In Meta, build an audience from the AddToCart event and exclude people who bought in the last 7 days. If you have a catalog, use dynamic ads that show the exact item the person put in the cart. We covered this in [Meta catalog ads: feed, product sets and retargeting](/en/blog/meta-catalog-ads/).

A short window (1–7 days) usually works better, because interest fades fast. How to pick a window: [Retargeting windows: 1, 7, 30 or 180 days, which to choose](/en/blog/retargeting-windows/). These audiences are small, so watch frequency: if one person sees the same ad more than ten times a week, that's not recovery, that's annoyance.

## Illustrative example: what recovery is worth

Illustrative example. An online clothing store gets 2,000 carts a month, and 600 of them end in an order. Abandonment rate: (2,000 − 600) ÷ 2,000 = 70%. Average order value is 350,000 soums, margin is 35%.

| Metric | Value |
|---|---|
| Abandoned carts | 1,400 |
| Left a phone number (40%) | 560 |
| Came back after the reminder sequence (12%) | 67 orders |
| Extra revenue | 67 × 350,000 = 23.45 million soums |
| Extra gross profit (35%) | ~8.2 million soums |
| Cost: SMS and operator time | ~1.5 million soums |

This calculation leaves out the effect of fixing the site. If showing delivery fees early and a shorter form cut abandonment from 70% to 65%, that's another 100 orders a month, more than the reminders deliver. So the order of work is: the site first, then reminders, then retargeting.

## Common mistakes

- **A discount in the first message.** Shoppers learn the pattern fast and your margin disappears.
- **Endless reminders.** A fifth message won't bring the shopper back, but it may well get your bot blocked or your number flagged as spam.
- **Reminding people who already ordered.** If the CRM and the site aren't in sync, people get "you left something in your cart" after buying. Check the order status before sending.
- **Looking only at the overall percentage.** If you don't know which step loses people, you don't know what to fix.
- **Not measuring results.** Tag orders that come from reminders (UTM in the link or a source field in the CRM), or you won't know whether the sequence pays off.

## Questions and answers

### What is a "normal" cart abandonment rate?

There's no universal benchmark: it depends on product price, traffic source and device. Expensive items and mobile traffic usually show higher rates. Instead of comparing with others, track your own figure monthly and watch how it changes after each fix.

### When is a phone call worth it?

When the cart value is high and the shopper left a phone number. Call fast, within an hour, because later they may have bought elsewhere. The operator shouldn't push a sale but offer help: "Did something go wrong with your order?"

### I sell through Instagram. Does this apply to me?

Partly. On Instagram, the "cart" is the customer who asked for the price and went quiet after your answer. The logic is the same: find the step where they stopped, remove the barrier, and write again with one clear action.

### Should reminders include a discount?

Only in the last message, and only if the numbers support it. A reminder about free delivery or a warranty is often cheaper than a discount and works just as well.

## Conclusion

An abandoned cart isn't a lost customer; it's an unfinished order. Measure the funnel step by step first, then remove the barriers on the site, then add a three-message reminder sequence and short-window retargeting. At Level Marketing we review an online store's funnel from ad to order. Book a free audit to see where you're losing money.

## More on this topic

- [Retargeting: how to bring back people who didn't buy](/en/blog/how-retargeting-works/)
- [Online store marketing: sales from Instagram, Telegram and ads](/en/blog/marketing-an-online-store/)
- [Average order value (AOV): formula, median and how to raise it](/en/blog/average-order-value-aov/)
