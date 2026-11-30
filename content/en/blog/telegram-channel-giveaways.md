---
title: Telegram channel giveaways: built-in tool or a bot contest
description: How to run a giveaway in a Telegram channel: built-in giveaways (Premium and Stars), bot-based contests, a rules post, picking a winner fairly, and mistakes.
date: 2026-12-01
slug: telegram-channel-giveaways
type: article
tags: Telegram, giveaway, contest, channel, promotion
key: telegram-kanalda-konkurs
rubric: smm
---

A giveaway in a Telegram channel brings subscribers fast, but a month later many businesses see the same picture: the prizes are gone, a big share of the new subscribers has left, and sales haven't moved. The cause is usually the mechanics: a giveaway attracts people who want something for free. This article covers Telegram's built-in giveaway feature, bot-based contests, when to choose which, the rules post and how to pick a winner fairly.

## How Telegram's built-in giveaways work

In November 2023 Telegram let channel owners launch giveaways ([Telegram blog](https://telegram.org/blog/giveaways)). The key principles:

- **Prizes are prepaid.** The organiser buys Telegram Premium subscriptions in advance. Telegram randomly selects winners based on the rules the organiser sets and distributes the prizes itself.
- **Winners get a gift code link.** According to the blog, this link serves as public proof of the win.
- **You can add your own prize.** On top of Premium, the organiser can announce an additional prize, such as a product or service.
- **The channel earns boosts.** For every subscription given out, the channel gets 4 boosts. They stay with the channel for the duration of the subscriptions and unlock stories, colour settings and more.

Settings include the number of winners, the giveaway duration, whether all subscribers or only new ones are eligible, selected countries, and a requirement to subscribe to other channels.

Since September 2024, channels and groups can also give away Telegram Stars ([Telegram blog](https://telegram.org/blog/star-giveaways-iv-in-browser)). Winners can spend Stars on paid media, channel subscriptions, games and mini apps.

## Where to start a giveaway

The Telegram blog gives this path: channel settings → "Statistics" → "Boosts" → the button to create a giveaway. For a group: group info → "Statistics" → "Boosts". Menu labels vary between app versions.

Two points about payment:

- According to the blog, the App Store and Google Play limit transaction size, and larger giveaways are cheaper to create through @PremiumBot. Fragment is mentioned for very large giveaways.
- Terms, prices and availability for buying Premium and Stars depend on the country and payment method. Check in the app which option works in Uzbekistan before you start.

## Built-in giveaway or bot-based contest

| Criterion | Built-in giveaway | Bot-based contest |
|---|---|---|
| Prize | Premium, Stars, plus your own prize | Anything: product, service, voucher |
| Who picks the winner | Telegram, at random | You, by a method announced in advance |
| Trust | High: Telegram verifies it | Depends on how transparent you are |
| Customer data | None: just a subscription | Phone, name, interest — with consent |
| Technical work | A few taps | You need to build or set up a bot |
| Closeness to a sale | Low: people only subscribe | Higher: you can require an order or enquiry |
| Main benefit | Subscribers and boosts | Lead base and sales |

The decision rule is simple. If the goal is to raise the channel's level and widen the subscriber base, the built-in giveaway is faster and more trusted. If the goal is sales or a customer base, a bot-based contest is more useful: you can make "book a free consultation" or "place a first order" a condition. How to build the bot is covered in [how to create a Telegram bot](/en/blog/create-a-telegram-bot/).

## When a giveaway helps sales

A giveaway pays off in three cases:

- **The prize is your own product.** Dinner for two for a cafe, a check-up for a clinic, a month of classes for an education centre. Only someone who could become your customer wants such a prize.
- **The channel has interesting content after the giveaway.** If the next week is all ads, new subscribers leave.
- **Success is measured by an action, not a subscription.** For example, a first purchase with a promo code. We cover this in our article on [promo codes](/en/blog/promo-codes-marketing/).

When a giveaway hurts: the prize is universal (a phone, cash, Premium), the condition is "subscribe to 5 channels", and the goal is "10,000 as fast as possible". Such an audience buys nothing and distorts channel statistics.

## Illustrative example: a cafe in Chilanzar

The numbers below are an illustrative example. A cafe has a channel with 6,800 subscribers. It ran two different giveaways in consecutive months, each with a budget of 3,000,000 soums.

**Month 1, built-in giveaway.** Premium subscriptions plus an additional prize: dinner for two. New subscribers only, Uzbekistan only. The channel gained 1,400 new subscribers; 840 remained after 30 days.

**Month 2, bot-based contest.** The prize: 10 vouchers worth 300,000 soums each. Conditions: leave a phone number in the bot and place at least one order during the month. 520 people opened the bot, 310 left a phone number, 140 ordered; the channel gained 600 subscribers, and 510 remained after 30 days.

| Metric | Giveaway | Bot contest |
|---|---|---|
| New subscribers | 1,400 | 600 |
| Remaining after 30 days | 840 (60%) | 510 (85%) |
| Cost per remaining subscriber | 3,571 soums | 5,882 soums |
| Phone numbers | 0 | 310 |
| Orders | not measured | 140 |
| Cost per order | — | 21,429 soums |

The calculation: cost per remaining subscriber = budget / subscribers remaining after 30 days. 3,000,000 / 840 = 3,571 soums. The giveaway delivered cheaper subscribers; the bot contest delivered sales and a contact base. Which is better depends on your goal; what matters is defining it in advance and measuring. Track subscriber dynamics in [channel statistics](/en/blog/telegram-channel-statistics/).

## Step by step: preparing a giveaway

1. **A goal and one number.** Not "+1,000 subscribers" but "700 subscribers still there after 30 days" or "100 first orders".
2. **The prize.** Tied to your product or service.
3. **Mechanics.** Built-in giveaway or a bot. With a bot, it must be a channel admin to check subscriptions; that's how the Bot API's getChatMember method works ([core.telegram.org](https://core.telegram.org/bots/api#getchatmember)).
4. **The rules post.** A separate post before the announcement: who can take part, dates, prize, how the winner is chosen, when and where results are announced, how to claim the prize. Pin it.
5. **The announcement post.** A photo of the prize, the condition in three lines, a link to the rules post and one button.
6. **Monitoring.** Every day: new subscribers, unsubscribes, steps in the bot.
7. **Results.** Announce winners, hand over prizes and, if possible, a photo of the winner with their consent.
8. **The 30-day review.** Remaining subscribers, orders, cost per result.

## Picking a winner fairly

In a built-in giveaway Telegram picks the winners, which is its biggest advantage. In a bot-based contest you build trust yourself:

- describe the selection method in the rules post in advance;
- publish a numbered list of participants (don't show full phone numbers);
- run the draw live or with a screen recording;
- check that the winner met the conditions after the draw, and publish that checking rule in advance too;
- announce that the prize has been handed over.

Nothing damages trust more than the suspicion that "the winner is one of their own". So state in the rules that employees and their relatives can't take part.

## The legal side

In Uzbekistan, prize promotions are subject to advertising law requirements. See our article on [Instagram giveaway rules](/en/blog/instagram-giveaway-rules-uzbekistan/): the principles there apply to Telegram too. Check current rules on valuable prizes, tax and how terms must be published on [lex.uz](https://lex.uz) and with a lawyer, as they can change.

## Common mistakes

- **A universal prize.** An iPhone or cash appeals to everyone, so it attracts people who will never become customers.
- **"Subscribe to 10 channels".** In partner giveaways people join dozens of channels in a day and then leave them all.
- **An announcement without rules.** After the results come disputes and negative comments.
- **Nothing after the giveaway.** What will a new subscriber see in the first week? Useful posts and a plan for [moving subscribers into your bot](/en/blog/move-channel-subscribers-to-telegram-bot/) should be ready in advance.
- **Measuring only subscriber count.** Without the 30-day retention and orders you can't tell whether the giveaway paid off.

## Questions and answers

### Does a channel need a certain level for a built-in giveaway?

According to the Telegram blog, channels of any level can start a giveaway. But the purchase method and availability depend on the region, so check in the app.

### Can I give away my own product instead of Premium?

In a built-in giveaway the main prize is Premium or Stars, and your own prize is added on top. If you want to give away only your own product, a bot-based contest is more convenient.

### Is "comment with a plus sign" a good condition?

It doesn't lead to sales and breeds spam. Run entries through a bot or a lead form instead, so you keep a contact and consent.

### How long should a giveaway last?

Usually 5–10 days is enough: a short window keeps interest up. In a long giveaway the announcements become tiring and the result barely grows.

## Conclusion

A giveaway in a Telegram channel is a tool, not a goal. The built-in giveaway gives subscribers and boosts quickly and transparently; a bot-based contest is closer to a customer base and sales. In both cases, measure results after 30 days by remaining subscribers and orders. If you'd like to review your giveaway plan together, book a free audit with Level Marketing.

## More on this topic

- [Instagram giveaway rules in Uzbekistan: mechanics and 7 mistakes](/en/blog/instagram-giveaway-rules-uzbekistan/)
- [How to grow a Telegram channel from zero](/en/blog/grow-a-telegram-channel/)
- [Promo codes in marketing: boosting sales and measuring channels](/en/blog/promo-codes-marketing/)
