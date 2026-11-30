---
title: Telegram order bot: menu, cart and the operator's order card
description: A Telegram order bot for a cafe or shop: the required steps, cart, delivery zones, the operator's order card, where customers drop off and which metrics to track.
date: 2026-12-01
slug: telegram-order-bot
type: article
tags: telegram bot, orders, delivery, cafe, online sales
key: telegram-buyurtma-boti
rubric: sotuv
---

Many cafes and shops in Uzbekistan take orders in a Telegram chat: the customer asks for photos, checks the price, dictates the address in a voice note. At 10 orders a day this works; at 60 the operator gets confused and replies slow down. An order bot brings order to the process — but only if the flow is built properly. Below: which steps are required, what the operator should see and which metrics to track.

## When you need an order bot and when you don't

A bot does not increase sales by itself. It speeds up routine orders and cuts mistakes. Simple decision rules:

| Situation | Recommendation |
|---|---|
| 20+ orders a day, stable menu | An order bot pays off |
| Every order is custom (cakes, furniture, curtains) | The bot collects a request, a manager quotes the price |
| 100+ items, many photos and filters | Consider a Mini App |
| 5–10 orders a day | Chat and saved replies are enough |

For custom orders a lead bot fits better — see [collecting leads with a Telegram bot](/en/blog/telegram-bot-for-leads/). For a large catalog, a [Telegram Mini App](/en/blog/telegram-mini-apps-for-business/) may be more convenient.

## The required flow: 9 steps

Every extra question lowers conversion, but without the necessary data the operator has to call the customer. The balance looks like this:

| Step | What the bot asks | Button type |
|---|---|---|
| 1. Start | Language (Uzbek/Russian) | Inline buttons |
| 2. Menu | Category | Inline buttons |
| 3. Item | Photo, price, ingredients, "+/−" | Inline buttons |
| 4. Cart | List, total, "Check out" | Inline buttons |
| 5. Pickup or delivery | Method | Inline buttons |
| 6. Address | Location or text | Send-location button |
| 7. Phone | Number | Send-contact button |
| 8. Time and payment | "Now" or a set time; cash, card or online | Inline buttons |
| 9. Confirmation | Final summary and "Confirm" | Inline button |

According to the [Bot API](https://core.telegram.org/bots/api#keyboardbutton), the special buttons that request a phone number or location work only in a private chat with the bot. So checkout happens in the bot itself, not in a group. The hidden data an inline button sends is limited to 1–64 bytes — a note for your developer: put a short item ID in the button, not the whole cart.

To build a bot from scratch, see [how to create a Telegram bot](/en/blog/create-a-telegram-bot/).

## Menu and cart: 6 rules

- **No more than 8 categories.** A long list means scrolling on a phone.
- **Every item has a photo and an exact price.** "Price on request" does not belong in an order bot.
- **The cart is always visible.** Every screen has a "Cart (3) — 126,000 soums" button.
- **Show the minimum order amount up front.** If the customer learns it at the last step, they leave.
- **Hide items that are out of stock.** A sold-out item in the cart means the operator has to call.
- **A "Repeat last order" button.** The fastest path for regulars.

## Delivery zones

If the bot detects the zone itself, the operator saves time and the customer sees the price in advance. A simple option is zones by distance from the cafe:

| Zone | Distance | Delivery fee | Minimum order | Time |
|---|---|---|---|---|
| A | 0–3 km | free | 80,000 soums | 30–40 min |
| B | 3–7 km | 15,000 soums | 120,000 soums | 45–60 min |
| C | 7–12 km | 25,000 soums | 180,000 soums | 60–90 min |
| Out of zone | 12+ km | — | — | pickup offered |

This table is an illustrative example; work out your own numbers from courier costs. When a customer sends a location, the bot calculates the distance and picks the zone. With a text address the operator confirms the zone manually — a source of delays.

## The operator's order card

Each order should land in a work group or CRM as a card in one fixed format. The operator should be able to read it in 5 seconds:

```
#1047 | DELIVERY | Zone B
Customer: Dilshod, +998 90 *** ** 12 (3rd order)
Address: location + "Yunusabad 4, bldg 12, entrance 3"
Time: now
— Large lavash x2 — 64,000
— Lemon tea x1 — 12,000
Delivery: 15,000
TOTAL: 91,000 soums | Payment: cash
Note: no onion
Source: channel_post_28nov
[Accept] [Call] [Cancel]
```

The essentials: order number, which order this is for the customer, a source tag (which post or ad brought it) and quick buttons. When "Accept" is pressed, the bot automatically messages the customer and the operator's name stays on the card. To analyse orders later, log them in a CRM — on choosing one, see [what a CRM is and which one suits a small business](/en/blog/crm-for-small-business/).

## Status updates for the customer

When the customer can see progress in the bot, "where is my order?" calls drop. A minimal set: "Accepted", "Being prepared", "Courier on the way", "Delivered", and a short rating request 1–2 hours after delivery. These are service messages, not ads. Promotional broadcasts have their own rules, covered in [Telegram bot broadcasts](/en/blog/telegram-bot-broadcast-rules/).

## Where customers drop off

In practice most losses happen in four places:

- **Start → menu.** A language picker or a long greeting. Fix: one short greeting, then the menu straight away.
- **Cart → checkout.** The minimum amount or delivery fee appears unexpectedly. Fix: show them in the menu in advance.
- **Address.** The customer is away from home or doesn't know how to send a location. Fix: offer location and text options and remember the previous address.
- **Phone.** The customer doesn't want to share their number. Fix: a note under the contact button: "Only for the courier's call".

## Metrics table

Log an event at every step (start, menu opened, added to cart, checkout started, order, delivered). Then you can see which step leaks.

| Metric | Formula | What it shows |
|---|---|---|
| Menu rate | menu opens / starts | Quality of the greeting |
| Cart rate | added to cart / menu opens | Menu and prices |
| Checkout rate | orders / carts | The flow's steps |
| Delivered share | delivered / orders | Operator and couriers |
| Average order value | revenue / delivered | Offer and upsells |
| CPO | ad spend / delivered | Ad efficiency |
| Repeat orders | share with 2+ orders in 30 days | Loyalty |

How to calculate CPO and find its maximum is explained in [CPO: cost per order](/en/blog/cpo-cost-per-order/).

## Worked example: a cafe bot

Illustrative example. A cafe in Tashkent gets 1,800 bot starts a month from ads and its channel. Ad spend is 6 million soums, the average order is 145,000 soums.

| Step | Before | After fixing the address step |
|---|---|---|
| Start | 1,800 | 1,800 |
| Menu opened (70%) | 1,260 | 1,260 |
| Added to cart (40%) | 504 | 504 |
| Order | 277 (55%) | 343 (68%) |
| Delivered (92%) | 255 | 316 |
| Revenue | 36.98m soums | 45.82m soums |
| CPO | 23,529 soums | 18,987 soums |

What changed: the address step accepted text only, and the operator assigned each order to a zone by hand. A location button, automatic zone detection and a remembered previous address were added. The budget stayed the same, yet the month brought 61 more delivered orders and 8.8 million soums of extra revenue.

## Common mistakes

- **No "contact an operator" button.** A customer with a tricky question leaves.
- **No source on the card.** You can't tell which post or ad brought the order.
- **Orders accepted after hours with nobody answering.** The bot should state opening hours and when you open next.
- **Prices and menu updated by hand.** A dish runs out in the cafe but stays in the bot.
- **Cancellation reasons not recorded.** Without reasons the statistics are useless.

## Questions and answers

### How do I connect the bot to my channel?

Add an "Order" button to the pinned post and to every menu post. We covered this in [Telegram channel post with a button](/en/blog/telegram-channel-post-with-button/).

### Should I connect online payment right away?

Not necessarily. Many cafes start with cash or card payment to the courier. Online payment helps where prepayment is needed (large orders, distant zones) — details in [Telegram bot payments](/en/blog/telegram-bot-payments/).

### Can one bot serve several branches?

Yes. Detect the nearest branch from the location and send the order to that branch's group. Each branch gets its own zone table.

### How fast should an order be confirmed?

For the customer, speed matters most. Set an internal rule: for example, if "Accept" isn't pressed within 3 minutes, the manager gets an alert.

## Conclusion

A good order bot is not a pretty menu; it is a short flow, a clear card for the operator and a metric at every step. Find the step where you lose the most customers first, then fix it. At a free Level Marketing audit we will review your bot and ads together and find where orders are getting lost.

## More on this topic

- [How to create a Telegram bot: from BotFather to your first lead](/en/blog/create-a-telegram-bot/)
- [Telegram Mini Apps for business: catalogs, booking, payments](/en/blog/telegram-mini-apps-for-business/)
- [Telegram bot payments: provider, payment link or Stars](/en/blog/telegram-bot-payments/)
