---
title: Separate service requests from sales: 6 steps for DMs and bots
description: How to separate service requests from sales conversations: a "service" label in DMs and your bot, a dedicated owner, a CRM pipeline and a clean ad report.
date: 2026-12-02
slug: separate-service-requests-from-sales
type: article
tags: sales team, Instagram DM, Telegram bot, CRM
key: servis-murojaatlarini-ajratish
rubric: sotuv
weight: 1
---

Your Instagram DMs get 60 messages a day, but some of them aren't from new buyers: "when will my order arrive?", "I lost the warranty card", "when is the technician coming?". When service requests are mixed with sales conversations, the sales rep answers new prospects late, existing customers wait in line, and the ad report shows plenty of "conversations" but few sales. Here is how to split off the service flow in DMs and a Telegram bot in 6 steps.

![Why service requests distort your sales numbers](/img/blog/illus/servis-murojaatlarini-ajratish-1.jpg 1200x675)

## Why service requests distort your sales numbers

Many businesses count every new conversation in DMs and the bot as one number. In a month when ads are working, that number grows and everyone is happy. Look inside, though, and three problems show up.

**1. Ad performance looks wrong.** An existing customer asking "when is delivery?" also counts as a "conversation". The cost per conversation looks cheaper than it is, and conversation-to-sale conversion looks lower. Both numbers lie.

**2. Rep time goes to the wrong place.** A salesperson spends 10 minutes on a service question — calling the warehouse, chasing the courier. Meanwhile a new prospect who asked for a price gives up waiting and messages a competitor.

**3. Service suffers too.** To a salesperson, a service question is work "that doesn't bring money". It gets pushed to the end of the day, and the existing customer, left without an answer, writes a negative review.

The fix is to separate service requests from the very first message: their own label, their own owner, their own count.

## What counts as a service request: 5 types

First, agree with the team in writing what "service" means. The rule is simple: **the customer has already bought or placed an order, and the message is about that purchase.**

| Type | Example message | Who replies |
|---|---|---|
| Order status | "When will the sofa arrive?" | Logistics or service manager |
| Installation, assembly, technician | "Is the assembler coming tomorrow?" | Service manager |
| Warranty and repair | "The air conditioner is noisy" | Service manager, technician if needed |
| Documents and payment | "I need a receipt", "installment schedule" | Accounting or service manager |
| Complaint | "The courier was rude" | Manager or complaints owner |

Edge case: an existing customer wants to buy something new ("we got the kitchen, now we need a table"). That's a **sale**, but the source is "repeat customer", not ads. For how to define a qualified conversation, see [qualified conversation criteria](/en/blog/qualified-conversation-criteria/).

## How to separate service requests: 6 steps

### Step 1. Agree on a set of labels

The Meta Business Suite inbox brings Instagram and Facebook messages into one place. According to [Meta's Inbox help page](https://business.facebook.com/business/help/294426838452244), when you open a conversation you can add labels to the customer's profile, and later search the inbox by label.

You don't need many labels. Three are enough:

- **service** — orders, installation, warranty, documents;
- **service: complaint** — separate, because it has a different deadline and owner;
- **sales** — any conversation about a new purchase.

Chat labels inside the Instagram app aren't available to every account, so it's better to make the Business Suite inbox the team's main workspace. Section names may differ slightly depending on the interface version.

### Step 2. Assign a dedicated service owner

In Meta Business Suite you can [assign a conversation to a specific team member](https://en-gb.facebook.com/business/help/1200925110276123). The rule: any conversation labelled "service" goes straight to the service manager. A small shop may not have a separate person — then you name one employee and set the times when they clear the service queue, twice a day.

When a salesperson sees a service question, they don't solve it themselves: they add the label, write "I've passed your question to our service team, they'll reply within 30 minutes", and get back to new prospects.

### Step 3. Route the customer from the first message

The best split is the one the customer makes. To do that:

- **In DMs:** add one question to the automated reply: "Is this about a new purchase or an existing order?". For setup, see [automated responses in Meta Business Suite](/en/blog/meta-business-suite-automated-responses/).
- **In the Telegram bot:** two buttons in the first menu — "New purchase" and "About my order". After the second one the bot asks for the order number or phone.
- **On receipts and warranty cards:** a separate service link. According to [Telegram's bot documentation](https://core.telegram.org/bots/features), you can give a bot a link with a parameter, like `t.me/your_bot?start=service`, and the bot sees which link the customer came from. The parameter may only contain Latin letters, digits, `_` and `-`, up to 64 characters.

If the business chats from a regular account through Telegram Business, Telegram lets you [sort chats into folders and give them colored labels](https://telegram.org/blog/telegram-business) — that's where a "Service" folder goes.

### Step 4. Don't count service as a lead in your CRM

A service request should land in the CRM too, just not in the sales pipeline. Two options:

1. **A separate "Service" pipeline:** stages "New — In progress — Technician sent — Closed".
2. **A task on the customer record:** if your CRM is simple, add a "service" task to the existing customer's card.

The key rule: a service request never creates a new "lead" or "deal". Otherwise both lead count and conversion drift by month end. We covered planned post-purchase contacts separately: [after-sales service](/en/blog/after-sales-service/).

### Step 5. Clean up the ad report

In your weekly report, split conversations into three lines:

| Metric | How it's counted |
|---|---|
| Total new conversations | All new threads in the inbox and the bot |
| Service | "service" and "service: complaint" labels |
| Sales conversations | Total − service − spam |

Judge ad performance only on the last line: cost per sales conversation = ad spend ÷ sales conversations. Track the service share separately — if it rises, that's a signal about logistics or quality, not ads.

### Step 6. Keep a bridge from service to sales

Sales are born in service conversations too: the technician arrives and the customer asks for another air conditioner; someone writes about warranty and asks about a new model. Then the service manager switches the label to "sales", opens a new deal in the CRM and sets the source to **"repeat customer"**, not ads. That way repeat sales stay visible and the ad report doesn't pick up numbers that aren't its own.

![Illustrative example: a home appliance store](/img/blog/illus/servis-murojaatlarini-ajratish-2.jpg 1200x675)

## Illustrative example: a home appliance store

*Illustrative example, numbers for explanation only.* A home appliance store in Tashkent runs ads to Instagram DMs. Before the split, the weekly report showed 300 conversations and 30 sales — a 10% conversion. After the team started labelling, one week looked like this:

| Metric | Count |
|---|---|
| Total new conversations | 300 |
| Service (delivery, installation, warranty) | 75 |
| Service: complaint | 9 |
| Spam | 6 |
| Sales conversations | 210 |
| Sales (per CRM) | 30 |

Conversion from sales conversations is actually about 14%. And the service share is 28% — one message in four. The store took that load off the salespeople, gave a separate employee a daily service queue, and started sending an SMS on delivery day to cut down "when is installation?" questions.

## A reply standard for the service flow

Service needs its own standard, different from the sales one:

- **First reply:** within 30 minutes during working hours (set your own number, but write it down). Even without a solution yet: "Got it, we're checking your order and will reply by 3 pm".
- **A concrete deadline:** not "soon", but an hour or a day.
- **One owner:** a service conversation stays with one person until it's closed.
- **Closing:** once resolved — the "Closed" stage and a short comment.
- **Complaints take a separate path:** deadlines and authority follow your [complaint handling process](/en/blog/handling-customer-complaints/).

Prepare saved replies for frequent service questions: order status, installation time, warranty terms. How to build them: [saved replies library](/en/blog/saved-replies-library/).

![Common mistakes](/img/blog/illus/servis-murojaatlarini-ajratish-3.jpg 1200x675)

## Common mistakes

- **Too many labels, no order.** With 12 labels nobody applies them the same way. Three are enough.
- **No service owner.** The label exists, but nobody opens the "service" queue — customers go unanswered again.
- **Service is created as a lead in the CRM.** At month end you get the false conclusion "lots of leads, few sales".
- **Repeat sales are credited to ads.** An existing customer's new purchase looks like an ad result, and ads look better than they are.
- **Nobody watches the service share.** Its growth is the earliest signal of delivery or quality problems, or missing information.

## Questions and answers

**Does a small shop need a separate service manager?**
Not necessarily. A named employee and a fixed time to clear the service queue twice a day are enough. What matters is that the owner is named.

**What if the customer doesn't choose where to write?**
The rep who replies first adds the label. Automated replies and bot buttons only make it easier; a manual check is still needed.

**Are service requests completely unrelated to ad results?**
Ads are also shown to existing customers, and they may reply to an ad with a service question. So count these conversations too, just separately from sales conversations.

**What service share is normal?**
There's no universal benchmark: it depends on your niche, order volume and delivery setup. Record your own number for a few weeks and watch the trend.

## Conclusion

Separating service requests from sales doesn't need new software: three labels, a service owner, two buttons in the bot, a separate CRM pipeline and three lines in the report. Your ad numbers become honest, salespeople answer new prospects faster, and existing customers don't go unanswered. When Level Marketing works with clients, it looks at how conversations are sorted before judging the ads — you can't make the right call on mixed numbers.

## More on this topic

- [Qualified conversations: criteria for 4 niches and a rep test](/en/blog/qualified-conversation-criteria/)
- [Unanswered Instagram DMs: a weekly audit and reply standard](/en/blog/unanswered-instagram-dm-audit/)
- [After-sales service: a calendar of touchpoints after purchase](/en/blog/after-sales-service/)
