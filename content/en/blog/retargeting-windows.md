---
title: Retargeting windows: 1, 7, 30 or 180 days, which to choose
description: How many days a retargeting audience should cover: windows by niche and buying cycle, a separate offer for each layer, and audience size maths.
date: 2026-12-01
slug: retargeting-windows
type: article
tags: retargeting, meta ads, audiences, paid social
key: retargeting-oynalari
rubric: target
---

The most common retargeting question is "how many days should the audience cover?" Most people set 30 days out of habit and show everyone the same ad. As a result, the person who abandoned a cart yesterday and the person who visited once three weeks ago get the same message. This article covers how to choose a window by buying cycle, split the audience into layers, and give each layer its own offer.

## What a retargeting window is

A retargeting window (retention) is how many days a person stays in an audience after an action. "Website visitors, 7 days" means everyone who visited in the last 7 days. On day 8 they drop out unless they come back.

Do not confuse it with the [attribution window](/en/blog/meta-attribution-window/). The attribution window decides how many days after an ad a sale is credited to that ad in reporting. The retargeting window decides who sees the ad.

In Meta, windows are capped by source. According to the developer documentation, [website custom audiences](https://developers.facebook.com/docs/marketing-api/audiences/guides/website-custom-audiences) allow 1 to 180 days. For [engagement audiences](https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/guides/engagement-custom-audiences), lead form audiences top out at 90 days, while Instagram profile and Facebook Page audiences allow much longer. Limits change from time to time, so check the maximum the interface shows when you create an audience.

## The main rule: match the window to the buying cycle

The buying cycle is how long a person typically thinks between first interest and purchase. You can calculate it from your CRM: the median number of days between first contact and payment.

- If the window is much shorter than the cycle, you lose people who are still deciding.
- If it is much longer, you pay for people who already bought elsewhere or lost interest.

Practical rule: main window = 1 to 1.5 times the buying cycle; the hot layer = the first 10–20% of the cycle.

## Starting windows by niche

The table is a starting point. Adjust the exact values with your own CRM data.

| Niche | Typical buying cycle | Hot layer | Main window | Long window |
|---|---|---|---|---|
| Food delivery, cafes | A few hours to 1 day | 1 day | 3–7 days | 30 days (reorder) |
| Clothing, cosmetics online | 1–7 days | 1–3 days | 7–14 days | 30–60 days |
| Beauty salon, dentistry | 3–14 days | 3 days | 14–30 days | 90 days |
| Training centre, courses | 7–30 days | 7 days | 30 days | 90 days (next intake) |
| Furniture, appliances | 14–45 days | 7 days | 30–60 days | 90–180 days |
| Real estate, construction | 1–6 months | 14 days | 60–90 days | 180 days |
| B2B services | 1–3 months | 14 days | 60–90 days | 180 days |

Note: the long window should get only a small part of the budget. It is a reminder layer, not the main sales layer.

## Layered retargeting: one offer per window

Instead of one 30-day audience, split it into layers that exclude each other, such as 0–3 days, 4–14 days and 15–60 days. Each layer gets its own ad set; the second excludes the first, and the third excludes the first two. That way one person sees only one message at a time.

| Layer | Where the person is | What to show | Offer |
|---|---|---|---|
| 0–3 days, cart or form opened | About to decide | The exact product or service | Reminder, delivery, instalments |
| 4–14 days, product or pricing page | Comparing | Reviews, before and after, guarantee | Objection handling, free consultation |
| 15–60 days, site or profile | Interest fading | New creative, new angle | Time-limited deal, new collection |
| 61–180 days, long-cycle niches | May return to market | Brand story, expertise | Lead magnet, event invitation |

This matches the [TOFU, MOFU, BOFU](/en/blog/tofu-mofu-bofu-content/) funnel: the hotter the layer, the more precise and direct the message.

### What to do with buyers

Exclude buyers from every layer. Give them a separate audience, "purchased in the last 30–90 days", with a complementary product or a reorder offer. That is a [repeat sales](/en/blog/repeat-sales-and-ltv/) job, not retargeting. If sales are recorded in a CRM, keep the buyer list updated or send sales back to Meta automatically, as described in [Meta offline conversions](/en/blog/meta-offline-conversions/).

## Illustrative example: is the audience big enough?

Illustrative example. A furniture store with 12,000 unique website visits a month and an average buying cycle of 30 days.

| Layer | Approximate size | Ad set budget (per day) | 7-day frequency |
|---|---|---|---|
| 0–3 days, pricing page | ~400 people | 40,000 soums | very high, needs a cap |
| 4–14 days, catalogue | ~2,500 people | 80,000 soums | 3–4 |
| 15–60 days, website | ~9,000 people | 60,000 soums | 1.5–2 |

The maths: about a third of 12,000 visitors reach the pricing page, roughly 130 people a day or about 400 over 3 days. Not every visitor gets matched into a Meta audience (cookies, browser restrictions), so the real size will be smaller. Spending 40,000 soums a day on 400 people means one person sees the ad dozens of times a week. Decision: either widen the hot layer to 7 days or cut its budget. Rule: keep 7-day [ad frequency](/en/blog/ad-frequency/) at no more than 5–6 for the hot layer and 2–3 for colder layers.

## When not to split into layers

Layering only helps when the audience is big enough. If the site gets fewer than 2,000 visits a month, three ad sets make each one too small to learn. In that case:

- one combined retargeting ad set (for example 30–60 days, website plus Instagram engagement);
- 3–4 different creatives inside it: reminder, review, objection handling, offer;
- Meta works out which one lands with whom.

As the audience grows, start by separating out the hottest layer.

## How to test a window

A window is not chosen once and forgotten. A simple check: for a month, record results for each layer separately, including cost per sale or qualified lead, frequency and audience size. If the longest layer's cost per sale is 3–4 times the hot layer's, shorten its window or cut its budget. If frequency in the hot layer climbs fast while results fall, widen the window a little. Wait at least a week or two after each change: in small audiences daily numbers swing a lot, and one-day conclusions lead to wrong decisions.

## Common mistakes

- **Everything at 180 days.** A big audience looks good, but most of it is people who visited once six months ago. The result: cheap impressions, expensive sales.
- **Layers do not exclude each other.** One person lands in three ad sets and the ad sets compete.
- **One creative for all layers.** A brand story for the hot layer and "you forgot your cart" for the cold one: both miss.
- **Creatives never change.** In a small audience [creative fatigue](/en/blog/creative-fatigue/) sets in fast; refresh the hot-layer creative every 2–3 weeks.
- **Events are broken.** A "viewed pricing page" audience only fills if the pixel and Conversions API are set up correctly; check against [Meta Pixel and Conversions API](/en/blog/meta-pixel-and-conversions-api/).

## Questions and answers

### Is 30 days the best retargeting window?

30 days is only a universal starting point. It is too long for food delivery and too short for real estate. Calculate the window from the buying cycle in your CRM.

### Are windows different in catalog ads?

The logic is the same, but the actions are more precise: viewed, added to cart, purchased. Cart abandoners usually get the shortest window. More in our article on [catalog ads](/en/blog/meta-catalog-ads/).

### Should I combine Instagram engagement and website audiences?

On a small budget, yes: one warm audience is convenient. At larger volumes keep them apart, because viewing a pricing page on the site is a much stronger signal than a like on Instagram.

### How much budget should retargeting get?

There is no fixed percentage. Cap it by audience size and frequency: if frequency rises and results fall, the budget is bigger than the audience. Retargeting complements new audiences; it does not replace them.

## Conclusion

A good retargeting window is chosen from the buying cycle, not by eye. Split the audience into layers by warmth, exclude them from each other, give each its own offer and watch frequency. If you want to see how retargeting is set up in your ad account and where budget goes to the same people again and again, book a free audit with Level Marketing.

## More on this topic

- [Retargeting: how to bring back people who didn't buy](/en/blog/how-retargeting-works/)
- [Ad frequency: how many times should one person see your ad?](/en/blog/ad-frequency/)
- [TOFU, MOFU, BOFU: content and ads for each funnel stage](/en/blog/tofu-mofu-bofu-content/)
