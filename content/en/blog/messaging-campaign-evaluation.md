---
title: Evaluating messaging ads: from cost per chat to cost per sale
description: How to evaluate a messaging campaign: what cost per conversation hides, a 5-stage chain in your CRM, labelling each ad and calculating the real cost per sale.
date: 2026-11-29
slug: messaging-campaign-evaluation
type: article
tags: paid social, meta ads, instagram direct, crm
key: xabarlar-kampaniyasini-baholash
rubric: target
---

Click-to-Direct ads are one of the most popular formats in Uzbekistan. Yet evaluating a messaging campaign often comes down to a single number: "how much does one conversation cost". Cheap — everyone is happy; expensive — the creative gets switched off. In reality, cost per conversation is only the start of the chain. Below we look at what Ads Manager shows, what it doesn't, and how to track every ad all the way to a sale.

![The main mistake: looking only at cost per conversation](/img/blog/illus/xabarlar-kampaniyasini-baholash-1.jpg 1200x675)

## The main mistake: looking only at cost per conversation

Ads Manager sees the click and the conversation that started. What happened next — did a manager reply, did the customer ask for the price, leave a phone number, pay — it doesn't know. That's why the best ad by cost per conversation is often not the best ad by sales.

The reason is simple: cheap conversations often come from the merely curious. Someone writes "hi", "price?", "where are you?" and leaves without reading the reply. A more expensive conversation comes from someone who already understands the product and asks about size, colour or delivery. We covered this in detail in [the cheap leads trap](/en/blog/cheap-leads-trap/) — the same trap works in messaging campaigns.

## What Ads Manager shows and what it doesn't

For a messaging campaign, people usually look at these columns:

| Column | What it shows | What it doesn't show |
|---|---|---|
| Messaging conversations started | How many people messaged the business after the ad | Whether that person is ready to buy |
| Cost per messaging conversation started | Spend ÷ conversations started | What one sale cost |
| Clicks and CTR | How well the ad grabs attention | Whether the person who clicked actually wrote |
| Frequency | How many times on average a person saw the ad | Whether the audience is tired or the offer is weak |

One important detail: "conversations started" doesn't count only new people. Check the exact definition in Ads Manager itself, in the tooltip next to the column name — it says that a conversation after a certain break can also count, even when it's an existing customer writing again. Meta's [Messaging Insights API documentation](https://developers.facebook.com/docs/messenger-platform/analytics/messaging-insights/) has a separate metric for new conversations with people who have never messaged the business before. So "200 conversations" does not mean "200 new customers".

Also, the reply window for conversations that start from an ad is longer than usual — Meta's [policy page](https://developers.facebook.com/documentation/business-messaging/messenger-platform/policy) gives such conversations a window of up to 7 days. We explained how to use it in [Click-to-Direct ads: the 7-day window](/en/blog/click-to-direct-ads-7-day-window/).

## A 5-stage chain for evaluating a messaging campaign

Your own tracking starts where Ads Manager stops. Every conversation goes through five stages, and each one should be marked in your CRM or a simple spreadsheet:

| Stage | How it is counted | Who marks it |
|---|---|---|
| 1. Conversation started | The Ads Manager number | Ads Manager |
| 2. Replied conversation | A manager sent at least one reply | Manager or CRM automatically |
| 3. Qualified conversation | The customer asked a specific product question or answered a clarifying question | Manager |
| 4. Contact or appointment | Phone number, visit date or order details received | Manager |
| 5. Sale | Payment or deposit received | Cashier or accountant |

Each stage has its own cost:

- **cost per conversation** = spend ÷ conversations started;
- **cost per qualified conversation** = spend ÷ qualified conversations;
- **cost per sale** = spend ÷ sales.

The number that judges the ad is the last one. The others help you find where the problem is. If you lose a lot at stage 2, the issue isn't the ad but reply speed — use the [weekly audit of unanswered Instagram DMs](/en/blog/unanswered-instagram-dm-audit/) to check.

Define a "qualified conversation" in advance and the same way for everyone, otherwise each manager will mark it differently. For a furniture store it might be "the customer gave a size, colour or delivery address"; for a learning centre, "they gave the child's age or course level".

![How to track each ad to a sale](/img/blog/illus/xabarlar-kampaniyasini-baholash-2.jpg 1200x675)

## How to track each ad to a sale

To see the chain per ad, you need to know which ad each conversation came from. A simple routine is enough:

1. **Give ads clear names.** Not "Ad 1" or "Copy of ad", but "Sofa-video-price" or "Kitchen-carousel-instalments". You should recognise the ad from its name in a report.
2. **Use a different greeting or set of ice-breaker questions in each ad.** Messaging ads let you set a first-message template. If the greeting differs slightly per ad, the manager can see from the first message where the conversation came from.
3. **Add an "ad" field in your CRM.** The manager fills it in for every new conversation. If the CRM is connected to Instagram, the source may come through automatically — ask your CRM provider about this before connecting.
4. **Update the stage every day.** Ten minutes in the evening: who got a reply, who is qualified, who left a phone number, who paid.
5. **Build the table once a week.** Columns: ad, spend, conversations, replied, qualified, contacts, sales and the three costs.

Ads Manager and CRM numbers will never match 100% — that's normal. If the gap is large, look for the cause using the list in [Ads Manager leads don't match your CRM](/en/blog/ad-leads-vs-crm-mismatch/).

## The calculation: an illustrative example

A furniture store in Tashkent ran two ads for a week. The numbers are made up purely to show the method (illustrative example):

| Metric | Ad A (banner with price) | Ad B (sofa test video) |
|---|---|---|
| Spend | $150 | $150 |
| Conversations started | 300 | 150 |
| Cost per conversation | $0.50 | $1.00 |
| Replied | 270 | 145 |
| Qualified conversations | 90 | 80 |
| Cost per qualified conversation | $1.67 | $1.88 |
| Phone or visit | 30 | 35 |
| Sales | 3 | 7 |
| Cost per sale | $50 | $21.4 |

Looking only at Ads Manager, Ad A seems twice as good, and you'd be tempted to move the budget there. Following the chain, Ad B brought a sale for less than half the cost. The banner collected lots of short "how much?" messages, while the video explained the product up front and brought people who were readier to buy.

Drawing firm conclusions from small one-week numbers is risky: the difference between 3 and 7 sales could be chance. Before deciding, collect 2–3 weeks of data or wait for at least 10–20 qualified conversations per ad.

## A weekly review in 6 steps

1. **Set the period.** Monday to Sunday. Sales lag, so keep adding sales from last week's conversations into the following week.
2. **Pull spend and conversations per ad from Ads Manager.** Keep the attribution setting the same every week — see [Meta attribution window](/en/blog/meta-attribution-window/).
3. **Pull stages per ad from the CRM.** Replied, qualified, contacts, sales.
4. **Calculate the three costs.** Conversation, qualified conversation and sale.
5. **Find where you lose people.** A big drop from 1→2 means reply speed. 2→3 means the ad attracts the wrong people or the first reply is weak. 3→5 points to price, offer or sales script.
6. **Make one decision.** Move budget to the ad with the lowest cost per sale, switch off a weak ad, or change the greeting. One main change per week — otherwise you won't know what worked.

![5 common mistakes](/img/blog/illus/xabarlar-kampaniyasini-baholash-3.jpg 1200x675)

## 5 common mistakes

1. **Switching ads off by cost per conversation.** The ad with expensive conversations may bring the most sales.
2. **No definition of a "qualified conversation".** Each manager marks it differently and the numbers can't be compared.
3. **Unnamed ads.** You can't build a report from "Copy of ad 3".
4. **Blaming the ad for unanswered conversations.** If a quarter of conversations get no reply, the creative isn't the problem.
5. **Concluding too early.** Reallocating budget on 2–3 days of numbers often means deciding by chance.

## Questions and answers

### What is a normal cost per conversation?

There's no universal number: it depends on the niche, city, offer and creative. In one niche $0.30 is expensive, in another $2 is cheap. The right question is "what does one sale cost, and does that fit the margin".

### Ads Manager shows more conversations than the CRM. Why?

Ads Manager may count existing customers writing again after a break, and some people message from several ads. Managers may also not log every conversation in the CRM. If the gap is stable week to week, that's normal; if it changes sharply, investigate.

### Which is better: a messaging campaign or a lead form?

That's a separate question — we compared the formats in [Lead form or Direct messages](/en/blog/lead-form-or-messages/). Whichever you choose, the evaluation method is the same: cost per sale.

### What if we don't have a CRM?

Google Sheets is enough: each row is one conversation, with columns for date, ad, stage and amount. What matters is filling it in every day.

## Conclusion

Evaluating a messaging campaign doesn't end with the cost per conversation in Ads Manager — that's where it begins. Mark every conversation across five stages, give your ads clear names, calculate three costs once a week, and move budget to the ad with the cheapest sale, not the cheapest chat. At Level Marketing this is how we work with clients: next to the Ads Manager numbers, the report shows the CRM chain.

## More on this topic

- [Click-to-Direct ads: the 7-day window and a follow-up plan](/en/blog/click-to-direct-ads-7-day-window/)
- [Lead form or Direct messages: which brings more sales](/en/blog/lead-form-or-messages/)
- [Meta attribution window: how to read results in your report](/en/blog/meta-attribution-window/)
