---
title: Telegram invite links: a separate link for every ad
description: Telegram invite links: a named link for every ad and partner, join requests, expiry and limits, and how to measure which source brought each subscriber.
date: 2026-12-01
slug: telegram-invite-links
type: article
tags: Telegram, invite links, advertising, analytics, channel
key: telegram-taklif-havolalari
rubric: target
---

You bought ads for your Telegram channel in three places, and the channel grew by 900 subscribers. Which ad worked? If every placement used the same @username, there's no answer. Telegram's additional invite links solve exactly this: each source gets its own link, its own name and its own count. This article covers how to create links, join requests, expiry and limits, and how to calculate ad performance in soums.

## What an invite link is and what it gives you

Every channel and group has a primary invite link. Since 2021 the owner and admins can create additional links with a limited duration, a limited number of uses, or both. According to the Telegram blog, you can see which users joined through each link, which helps you find out which format worked best for growth ([Telegram blog](https://telegram.org/blog/autodelete-inv2)). Any link can be turned into a QR code.

Two important options were added later ([Telegram blog, 2021](https://telegram.org/blog/shared-media-scrolling-calendar-join-requests-and-more)):

- **Link names.** An internal name such as "Channel A, 3 Dec" is visible only to admins and keeps your links organised.
- **Admin approval (join requests).** Someone using such a link doesn't join immediately; they send a join request. The admin sees their public profile photos and bio, then approves or dismisses the request.

The Bot API documentation gives exact limits ([core.telegram.org](https://core.telegram.org/bots/api#createchatinvitelink)): a link name is 0–32 characters, the member limit is 1 to 99,999, and expiry is set as a specific date and time. A link with join requests turned on cannot have a member limit.

## Where to create a link

The path from the Telegram blog: channel or group profile → "Edit" → "Invite Links". Then tap "Create a New Link". Menu labels may vary between app versions.

Fields to fill in:

| Field | What to enter | Example |
|---|---|---|
| Name | Source and date, up to 32 characters | ch-moms-0312 |
| Admin approval | Turn on for a private channel or when you need screening | VIP channel for clients |
| Expiry | A few days after the ad post ends | 14 days |
| Usage limit | Only for a limited offer | 50 places |

Make the naming rule the same for the whole team: source type, source name, date. Then the list of links will still make sense three months from now.

## When it helps and when it doesn't

Invite links are most useful in these cases:

- **Paid placements in channels.** A separate link for each post is the cleanest tracking. We covered choosing and vetting placements in [advertising in Telegram channels](/en/blog/buying-ads-in-telegram-channels/).
- **Partnerships and cross-promotion.** You see exactly how many people came from a partner.
- **Offline materials.** A QR code at the till, a flyer, product packaging: each gets its own link.
- **Instagram, website, email.** A separate link for each place, especially when your channel's growth sources are mixed.

There are limits too:

- **People can join a public channel directly via @username.** Anyone who arrives from search or a forwarded post won't be counted under any link. So use the invite link in ad copy, not the @username.
- **A link counts only joins.** It doesn't show who bought later. For that you need a bot or a CRM.
- **Telegram Ads has its own rules.** The official ad platform has its own measurement tools; see our article on [Telegram advertising](/en/blog/telegram-advertising/).

## Join requests: a filter and a sales tool

A join request is more than control over who gets in. It also works for sales:

- **A private channel for customers.** You approve only people who have bought, which raises the value of the offer.
- **A B2B group.** For dealers or wholesale buyers: check the company name before approving.
- **Automatic handling by a bot.** If a bot is an admin with the right permissions, it receives and approves requests. According to the Bot API, the request includes which invite link was used, and the bot can message the user for 5 minutes until the request is processed ([core.telegram.org](https://core.telegram.org/bots/api#chatjoinrequest)). You can use that window to say hello and ask one question.

Be careful: if you put join requests on an open promotional channel, some people won't wait. For an ordinary channel, turn requests on only when you really need a filter.

## Measuring in soums where subscribers came from

Links give you the number of joins. To spend money well, you need three numbers:

| Metric | Formula | What it tells you |
|---|---|---|
| Cost per join | Ad spend / joins via the link | Where traffic is cheapest |
| Cost per retained subscriber | Spend / subscribers still there after 30 days | Audience quality |
| Cost per lead | Spend / leads from that source | Where money comes back |

You need a bot for the second and third numbers. If the bot is a channel admin, Telegram sends it updates about membership changes, including which invite link was used ([Bot API, ChatMemberUpdated](https://core.telegram.org/bots/api#chatmemberupdated)). The bot records each user with the link name and later marks those who leave. If the same person later leaves an enquiry in the bot, the lead's source is known automatically. Links to the bot can carry a start parameter of up to 64 characters, according to Telegram's documentation ([core.telegram.org](https://core.telegram.org/bots/features#deep-linking)). How to move channel subscribers into a bot is covered in a [separate article](/en/blog/move-channel-subscribers-to-telegram-bot/).

## Illustrative example: a dental clinic in Yunusabad

The numbers below are an illustrative example. A clinic has a channel with 3,000 subscribers. Over a month it attracted subscribers from five sources, each with its own named link.

| Source | Spend, soums | Joined | Still there after 30 days | Leads | Cost per join | Cost per lead |
|---|---|---|---|---|---|---|
| Channel A (for mothers) | 1,200,000 | 260 | 210 | 9 | 4,615 | 133,333 |
| Channel B (city news) | 2,000,000 | 540 | 300 | 5 | 3,704 | 400,000 |
| Channel C (health) | 900,000 | 120 | 105 | 6 | 7,500 | 150,000 |
| Instagram bio | 0 | 80 | 74 | 4 | — | — |
| QR at reception | 0 | 150 | 140 | 7 | — | — |

Looking only at cost per join, Channel B wins at 3,704 soums. But 44% of its subscribers left within 30 days, and a lead costs 400,000 soums, three times more than from Channel A. Moving next month's budget to Channels A and C makes sense. Note something else: the free sources, QR and Instagram, brought the most loyal subscribers, because those people already know the clinic.

One month's result can be chance, so base decisions on 2–3 ad cycles. For how to weigh the influence of several sources, read about [attribution models](/en/blog/attribution-models/).

## Step-by-step plan

1. **List your sources.** Where do you expect subscribers from this month: ad posts, partners, Instagram, website, offline.
2. **A naming rule.** For example: "ad-channelname-date", "qr-branch", "ig-bio".
3. **A link for every source.** For an ad post set an expiry of 2–3 weeks, so an old link reappearing elsewhere won't spoil the data.
4. **A spreadsheet.** Spend and date for each link. Add [UTM tags](/en/blog/utm-tags/) to links that lead to your website.
5. **Connect a bot.** It logs joins, leaves and leads with the link name.
6. **The 30-day review.** Three numbers: cost per join, cost per retained subscriber, cost per lead.
7. **Decide.** More budget to the source with the best cost per lead; stop the worst one.

## Common mistakes

- **One link for all ads.** There's a result, but you don't know which money worked.
- **Unnamed links.** Twenty identical-looking links in the list, and three months later no one can read it.
- **Sharing the primary link.** If you reset it, the links in all your old posts stop working. Always use additional links for distribution.
- **Comparing only subscriber counts.** A cheap subscriber can turn out to be an expensive customer.
- **@username in ad copy.** People from the ad get mixed with people from search.

## Questions and answers

### Do invite links work for a public channel?

Yes, you can create additional links for a public channel too. But people joining via @username aren't tied to a link, so use the link in your ads.

### If I revoke a link, do subscribers leave?

No. New people can't join through a revoked link, but those who already joined stay in the channel.

### How many additional links can I create?

We didn't find an exact limit on Telegram's official pages. In practice, one link per ad post is enough; if the app hits a limit, delete old and expired links.

### What is a paid subscription link?

The Bot API also describes channel links with a monthly payment in Telegram Stars: the subscription period is 30 days and the price is 1 to 10,000 Stars. It's a separate business model; check the current terms in the app before choosing it.

## Conclusion

A named invite link is the cheapest analytics tool in Telegram: it's free, takes a minute to create and ties every soum of ad spend to a source. Add a bot and a simple spreadsheet, and you move from "which channel brings subscribers" to "which channel brings customers". If you want to set up this kind of measurement for your Telegram ads, book a free audit with Level Marketing.

## More on this topic

- [Advertising in Telegram channels: buying posts and measuring](/en/blog/buying-ads-in-telegram-channels/)
- [UTM tags: how to know where every customer came from](/en/blog/utm-tags/)
- [Advertising on Telegram: Telegram Ads or channel placements](/en/blog/telegram-advertising/)
