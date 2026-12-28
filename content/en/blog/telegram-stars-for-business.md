---
title: Telegram Stars: what they are and how a business can use them
description: What Telegram Stars are, what they pay for, how users buy and owners withdraw them. A paid channel, a paid post and a digital guide in a bot: illustrative maths and risks.
date: 2026-12-13
slug: telegram-stars-for-business
type: article
tags: Telegram Stars, paid channel, Telegram bot, digital goods
key: telegram-stars-biznes-uchun
rubric: sotuv
---

Telegram Stars is Telegram's internal currency: a user buys it and pays for bots, mini apps, paid media, channel subscriptions and gifts, while a content owner can convert accumulated Stars into a reward under Telegram's rules or spend them on advertising. For a business that sells digital goods, it is the official way to accept payment without a payment provider.

## What Telegram Stars are and what they pay for

Telegram Stars is a virtual in-app item; according to the official payments page a seller can later convert Stars into a reward, and bots and mini apps can use them to buy Telegram Ads ([core.telegram.org/bots/payments-stars](https://core.telegram.org/bots/payments-stars)). Under the terms, Stars are used for digital goods and services in bots and mini apps, paid media, donations to creators, gifts and channel subscriptions ([Stars terms](https://telegram.org/tos/stars)).

In short:

| What for | Who pays | Who receives |
|---|---|---|
| Digital item in a bot (guide, course, access) | User | Bot owner |
| Paid media (locked photo or video in a post) | User | Channel owner |
| Monthly channel subscription | User | Channel owner |
| Reactions and gifts | User | Channel or user |

## Telegram Stars price and buying: how a user gets them

To buy Telegram Stars a user pays inside the app through the App Store or Google Play, in the Web and Desktop apps, and in the direct Android version also through @PremiumBot; Stars can also come from paid messages and converted gifts ([Stars terms](https://telegram.org/tos/stars)). For searches such as "telegram stars price" no sums are given here: the price depends on the store, country and taxes, and you will see the current table in the purchase window.

Important: Stars can be bought, but they cannot be sold, withdrawn or transferred by the user; this is written in Telegram's terms ([Stars terms](https://telegram.org/tos/stars)). So any outside seller offering "cheap Stars" is breaking the rules or is a scammer.

## Digital goods: Stars only; physical goods: an ordinary provider

According to Telegram's payments page, digital goods and services must be sold for Stars: the invoice is issued in the XTR currency and no provider token is needed. Physical goods use other currencies and payment providers. Telegram ties the rule to app store requirements (Apple, Google): if digital goods are sold another way, a bot or mini app cannot be shown to mobile users ([source](https://core.telegram.org/bots/payments-stars)).

Decision rule:

- a course recording, a PDF guide, access to a closed channel, a function inside a bot = **digital**, sold for Stars;
- furniture, clothing, food delivery = **physical**, an ordinary provider or cash. More in our article on [payments in a Telegram bot](/en/blog/telegram-bot-payments/).

## How to launch sales for Stars: the order of steps

Before selling anything, go through a short five-step path. It is the same for a paid channel, a paid post and a bot.

1. **Decide what exactly you sell.** A file, access, a feature or a closed material is a digital good and is paid for in Stars. If the customer receives a physical item or a service outside Telegram, an ordinary payment method is needed.
2. **Prepare the free part.** An open channel, a sample of the material or the first page of a guide shows the value before purchase. A person who has seen nothing yet will not pay.
3. **Set the price in Stars and test it on yourself.** Buy your own product from a separate account to see how many steps the buyer goes through and where they may stop.
4. **Write the refund terms.** The bot must answer the `/paysupport` command, and the product description should say what the buyer gets and how to contact you.
5. **Track the result by stage.** Count views of the offer, clicks to payment and the payments themselves separately: this shows where people drop off.

| Question before launch | What to check |
|---|---|
| Is the good digital? | If not, Stars do not fit; use an ordinary provider |
| Does the buyer see what they get? | Description, sample, access period |
| Is there an answer for refunds? | The `/paysupport` command, clear terms |
| Is there a flow of new people? | Open channel, ads, links from social media |

## Typical mistakes when selling for Stars

- **Asking for payment before showing the benefit.** First an open post with a ready fragment, then the paid part.
- **The same good sold both for Stars and "by card in private messages".** For digital goods Telegram's rule is Stars; parallel workarounds put the bot at risk and confuse customers.
- **No retention plan.** A channel subscription renews every 30 days, so post closed materials regularly and remind subscribers what the subscription includes.
- **Delivery is not checked.** Hand over the good only after a successful payment (the `successful_payment` update) and check that the file or link really opens.

If you launch such a product for the first time, start with one small offer: a paid post or a short guide. Once you see that people pay and do not ask for refunds, move on to a paid channel with a regular subscription.

## From Level Marketing's experience: selling a digital product and advertising it

Level Marketing is a marketing agency in Tashkent, 3 years old, with 25+ specialists, more than 200 projects and over $700,000 of ad budgets managed in Meta accounts. We have worked with online courses and experts, including a public case on building a Telegram audience from zero: [Online course cases: 35,000 and 25,000 Telegram subscribers from zero](/en/blog/case-online-courses-telegram-audience/).

In education the average lead cost across our ad accounts is $1.59 (25+ projects, about $146,000 of spend, about 92,000 leads). These are ad numbers, not sales. Two rules follow from them:

| Indicator | Value (Meta lead-form ads, our accounts) |
|---|---|
| Education, average lead cost | $1.59 |
| Tashkent | $1.27 |
| Regions | $2.13 |
| With a free first step | leads several times cheaper |

- **A free first step.** A free lesson or master class makes leads several times cheaper. For an owner of a paid channel this means "first week free" or an open sample post.
- **A lead is not yet a sale.** Ads bring leads, and payment happens when the customer decides; so count each funnel step separately (lead, conversation, payment).

Our working order is: brief and "point A", strategy, content, launch, optimisation, report and "point B". We answer a lead within 30 minutes. If you want to build sales for Stars on Telegram, start with [advertising and audience growth](/en/blog/telegram-advertising/); we will look at your ads and funnel in a free audit: [leave a request](/en/request/).

## Telegram Stars withdrawal for a channel owner

The user sees the Stars price in the purchase window, and a channel owner withdraws accumulated Stars through Fragment. According to the Telegram blog, Stars can be withdrawn 21 days after they are earned, and withdrawn funds can be spent at once on Telegram Ads or other Fragment options ([Telegram blog](https://telegram.org/blog/star-messages-gateway-2-0-and-more)). The minimum amount, fees and verification requirements (for example two-step verification) may change: read current terms in the channel's monetisation section.

An honest answer to the search "telegram stars to uzs": the conversion rate into soums is set by Telegram and third-party services, and there is no guaranteed rate. In an income plan mark the rate as "p" and recalculate at the value on the day of withdrawal. On tax in Uzbekistan, check with your accountant or soliq.uz.

## 3 practical ideas with Stars

**1. A paid channel.** The admin creates a 30-day subscription link: the user pays Stars every month ([core.telegram.org/api/subscriptions](https://core.telegram.org/api/subscriptions)). What works: financial analysis, expert advice, closed lessons. An open channel attracts customers, a closed one gives deep material.

**2. A paid post (paid media).** Lock a photo or video inside an open post behind Stars: for example a full template, a table or a solution option. The user pays and sees.

**3. A digital guide in a bot.** A bot sells a PDF, a template or an access code, paid in Stars. Technically, the bot must answer a pre_checkout_query within 10 seconds and deliver the item only after the `successful_payment` update ([official page](https://core.telegram.org/bots/payments-stars)). To build a bot see [how to create a Telegram bot](/en/blog/create-a-telegram-bot/).

### Illustrative example: income of a paid channel

The numbers below are an **illustrative example**; the Stars price and rate are not guaranteed. A channel subscription costs 500 Stars a month and has 40 subscribers. Monthly: 40 × 500 = 20,000 Stars. If your share and the rate into soums equal "p", the approximate income is 20,000 × p. For arithmetic only, take p = $0.01 (not an official rate): $200. Say 15% of subscribers leave each month: next month 34 remain, and if 6 new ones do not arrive, income drops to 17,000 Stars. Conclusion: the key metric of a paid channel is subscriber retention, so you need a content plan and a flow of new members.

## Risks: "cheap Stars" sellers and others

- **Scammers.** Stars are bought only in the app or via @PremiumBot; do not trust offers of "cheap Stars" or "I will top up your account" on outside pages. Give nobody your account data or codes.
- **Refunds.** Purchases are final, but a bot owner can refund Stars for an undelivered item, and a bot must answer `/paysupport` ([Stars terms](https://telegram.org/tos/stars)). Take refunds seriously: silence leads to complaints.
- **Rule changes.** Telegram may change prices and features, and local laws may restrict the use of Stars; check the rules in advance.
- **Loud promises.** Phrases such as "$1,000 a month on Stars" are not official information.

## Does Telegram Stars have AI

Stars themselves are a payment unit and have no AI. An external AI (ChatGPT, Claude, Gemini) helps draft a paid channel description, a plan of closed posts and bot texts. Sample prompt: "Build a 3-month content plan for a paid channel: weekdays, post type, headline. Topic: [topic]. Audience: [profession] from Tashkent". Do not send customers' personal data to an AI.

## Questions and answers

### How do I get Telegram Stars?

In the app through the App Store or Google Play, in Web and Desktop, or via @PremiumBot in the Android version. Do not buy from outside sellers.

### What can I sell for Stars?

Digital goods and services in bots and mini apps, paid media and channel subscriptions. Physical goods need ordinary payment providers.

### Can I withdraw Stars into soums?

Telegram lets you convert accumulated Stars into a reward; the withdrawal goes through Fragment and the rate is not guaranteed. Settle tax questions with an accountant.

### What if a customer asks for a refund?

Purchases are final, but a bot owner can refund an undelivered digital item. The bot must answer `/paysupport`.

## Conclusion

Telegram Stars suit digital goods, paid channels and closed posts, but income from them cannot be treated as guaranteed: the rate, terms and audience change. First give free value, then offer the paid step, and buy Stars only through official routes. To plan the product, channel and advertising together, sign up for Level Marketing's free audit.

## More on this topic

- [Telegram bot payments: provider, payment link or Stars](/en/blog/telegram-bot-payments/)
- [Telegram Premium for business: features, price and channel boosts](/en/blog/telegram-premium-for-business/)
- [Advertising on Telegram: Telegram Ads or channel placements](/en/blog/telegram-advertising/)
