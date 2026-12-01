---
title: Telegram store setup: channel, catalogue, bot and delivery
description: How to build a Telegram store from scratch: the channel as a storefront, catalogue posts, manager or bot, payment and delivery, growing subscribers, mistakes.
date: 2026-12-01
slug: telegram-store-setup
type: article
tags: telegram, online store, telegram bot, catalogue, sales
key: telegram-dokon-ochish
rubric: smm
---

In Uzbekistan, many small shops start selling on Telegram long before they build a website: the channel acts as the storefront, and buyers either message a manager or order through a bot. It is a cheap and fast route, but it only works when it is set up as a system. Below we cover the four parts of a Telegram store, decision rules, a worked illustrative example and the most common mistakes.

## How a Telegram store is built

A Telegram store is not just a channel. It is a chain of four parts, and the chain breaks wherever one part is weak.

| Part | Job | What happens if it fails |
|---|---|---|
| Channel | Storefront: product, price, trust | People visit, don't understand, leave |
| Catalogue and navigation | Find the right item in 10 seconds | People get tired of scrolling |
| Order intake | Manager or bot | Questions go unanswered, the buyer goes elsewhere |
| Payment and delivery | Collect money, deliver goods | Orders get cancelled or returned |

Most owners put all their effort into the first part, the pretty posts. In reality the last two decide sales: how fast you reply and how clear delivery is.

## Turning the channel into a storefront

Creating a channel takes minutes; we walk through it step by step in [how to create a Telegram channel](/en/blog/create-a-telegram-channel/). For a store, what matters is what people see on the first screen.

- **Name**: brand plus niche, e.g. "Lola Kids — children's clothing". A brand name alone doesn't say what you sell.
- **Description**: three lines covering what you sell, where you deliver and how to order, with a link to the manager's account or the bot.
- **Pinned post**: the store menu with categories, delivery and payment terms, exchange rules and reviews.
- **Trust signals**: real customer reviews, packing videos, the shop or warehouse address.

A new visitor first wants to know whether this is a serious shop. Don't advertise an empty channel: have at least 15–20 product posts and 5 trust posts ready.

## Catalogue posts: one post, one product

A product post should lead to an order without extra questions. Everything buyers usually ask should already be answered.

| Element | What to include |
|---|---|
| Photo or album | 3–6 photos: overall look, details, product in use |
| Name and SKU code | "Dress K-214": the buyer sends the code and the manager finds it instantly |
| Price | An exact amount, never "price in DM" |
| Sizes and variants | Size chart, colours, availability |
| Delivery | Time and cost, Tashkent and regions separately |
| Action | An "Order" button or a link to the manager |

Hiding the price hurts even more on Telegram than on Instagram: asking in comments isn't the habit here, so people simply leave. How to add a button to a post and count clicks is covered in [Telegram channel post with a button](/en/blog/telegram-channel-post-with-button/).

## Navigation: making the channel a catalogue

After a hundred posts the feed becomes a mess. Three tools fix that:

1. **Hashtags**, one per category: #dresses, #trousers, #sale. Tapping a hashtag shows every post in that category.
2. **A pinned menu post** with links to categories. Update it whenever you add a category.
3. **Collections** such as "New arrivals" or "Gift ideas" in a single album post.

Detailed setup is in [Telegram channel navigation](/en/blog/telegram-channel-navigation/).

## Manager or bot

Many owners order a bot on day one. But a bot automates the catalogue and cart; it doesn't give advice. The choice depends on order volume and product type.

| Situation | Recommendation |
|---|---|
| Fewer than 20 orders a day, product needs advice (clothing, cosmetics) | A manager with saved replies |
| More than 100 SKUs, standard orders (groceries, household goods) | A bot: catalogue, cart, address |
| Over 30 orders a day and the manager can't keep up | The bot collects the order, the manager confirms |
| Many repeat orders (water, food, flowers) | A bot with "repeat my last order" |

If a manager handles orders, they need a work account. Telegram Business features such as opening hours, greeting messages and quick replies make this much easier. When Telegram announced them, they were available to Premium subscribers ([Telegram blog](https://telegram.org/blog/telegram-business)); check the current terms in the app. Setup details: [Telegram Business](/en/blog/telegram-business-features/).

If you go with a bot, see what its menu, cart and operator order card should look like in [Telegram order bot](/en/blog/telegram-order-bot/). Either way, orders must land in one spreadsheet or CRM, or you lose track of who ordered what. More on that: [Telegram CRM integration](/en/blog/telegram-crm-integration/).

## Payment and delivery

### Payment options

- **Cash or card on delivery**: builds the most trust for a new shop, but carries a refusal risk.
- **Payment link**: the manager confirms the order and sends a link from a payment system.
- **In-bot payment** via Telegram Payments. Telegram doesn't process payments itself; third-party providers do, and Telegram states it charges no commission for using this API ([Telegram Bot Payments](https://core.telegram.org/bots/payments)). The provider charges its own fee. Options compared in [Telegram bot payments](/en/blog/telegram-bot-payments/).

A rule of thumb: if the average order is above 300,000 soums and the buyer doesn't know you yet, a partial prepayment (for example, the delivery fee) reduces refusals without scaring people off.

### Delivery

Write separate terms for Tashkent and the regions: delivery time, cost and the free delivery threshold. A specific promise like "order by 2 pm, delivered tomorrow" is more convincing than "1–3 days". When choosing a courier service, check two things: can you track order status, and how many days does it take to pay out cash on delivery. Packaging is part of the store too; see the 7 rules in [packaging for an online store](/en/blog/packaging-for-online-store/).

## Growing subscribers

Telegram has almost no recommendation feed, so subscribers don't arrive on their own. What works:

- **Paid posts in other channels** whose topic and audience match yours. Check channel quality first.
- **Telegram Ads**, with a different budget and format; we compare both in [advertising on Telegram](/en/blog/telegram-advertising/).
- **Traffic from Instagram and other platforms**: a link in bio, "catalogue on Telegram" at the end of Reels.
- **A QR code in every parcel**: a customer who joins the channel places the next order there too.

Measure growth not by subscriber count but by **cost per subscriber** and **orders per 100 subscribers**. Strategy in detail: [how to grow a Telegram channel](/en/blog/grow-a-telegram-channel/).

## Illustrative example: one month's numbers

A children's clothing store with 4,000 channel subscribers. These numbers are an illustrative example; plug in your own.

| Metric | Value |
|---|---|
| Budget for channel placements | 3,000,000 soums |
| New subscribers | 1,200 (2,500 soums each) |
| Product posts per month | 60 |
| Messages to the manager | 180 |
| Conversion to order | 40% → 72 orders |
| Average order value | 350,000 soums |
| Revenue | 25,200,000 soums |
| Gross margin at 35% | 8,820,000 soums |
| Left after ad spend | 5,820,000 soums |

Now see where the biggest lever is. If the manager replies faster and lifts conversion from message to order from 40% to 50%, orders grow to 90 and margin to 11,025,000 soums: an extra 2.2 million soums without adding a single soum to ads. So before raising the budget, check your [lead response time](/en/blog/lead-response-time/).

## Common mistakes

- **Posts without prices.** You get more questions, not more orders.
- **Several managers using personal accounts.** When someone leaves, the customer chats leave with them.
- **A bot with no operator behind it.** People ask questions and get no answer.
- **Delivery terms only shared on request.** Buyers learn the cost at the last step and cancel.
- **Buying subscribers.** Bots distort reach and ad prices and never buy.
- **Nothing but products in the channel.** Without reviews, packing and answers to questions, trust doesn't form.

Questions after the order, such as "where is my order?", exchanges and complaints, also need a system; see [ecommerce customer support](/en/blog/ecommerce-customer-support/).

## Questions and answers

### Does a Telegram store need a website?

Not to start. A channel plus a manager or bot is enough for the first months. A website matters for search traffic and a large catalogue, usually once you pass about 200 SKUs or want orders from Google.

### Channel or group: which is better?

For a store, a channel: the feed stays clean and shows only your posts. You can add a group for discussions or a regular customers' club.

### How many subscribers before sales start?

It depends more on the product and offer than on subscriber count. With the right audience, orders can come from the first 300–500 subscribers. If 1,000 subscribers still bring no orders, check prices, posts and reply speed first.

### When should I order a bot?

When the manager can't keep up with more than 30 orders a day, or when repeat orders are frequent. Before that, saved replies and a good catalogue pay off more.

## Conclusion

A Telegram store is a system: storefront, catalogue, order intake and delivery. Sort out the channel and catalogue first, then set a reply standard, and only then spend money on subscribers. If you want to know which link in your chain is losing sales, book a free audit with Level Marketing and we'll walk through your channel, ads and the path from message to order together.

## More on this topic

- [How to create a Telegram channel for business: step by step](/en/blog/create-a-telegram-channel/)
- [Telegram order bot: menu, cart and the operator's order card](/en/blog/telegram-order-bot/)
- [Online store marketing: sales from Instagram, Telegram and ads](/en/blog/marketing-an-online-store/)
