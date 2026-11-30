---
title: Telegram CRM integration: what to send, how, and how fast
description: What should flow from Telegram into your CRM: bot leads, chats and source. Webhook or ready integration, merging duplicates and a manager response-time standard.
date: 2026-12-01
slug: telegram-crm-integration
type: article
tags: Telegram, CRM, integration, leads, sales team
key: telegram-crm-integratsiya
rubric: sotuv
---

In Uzbekistan a lot of leads arrive through Telegram: into a bot, into a manager's personal account, via a button under a channel post. The trouble is that many never reach the CRM, or a manager copies them in by hand in the evening. The ad report then shows 400 leads, the CRM shows 250, and nobody knows who went unanswered. This guide covers exactly what should flow from Telegram into the CRM, three ways to connect it, duplicates and a response-time standard.

## What belongs in the CRM

Not everything on Telegram is a lead. A channel subscriber is audience; someone who typed "hi" to the bot and left is not a lead yet. The CRM should receive whatever carries a sales opportunity:

| Source | What goes to the CRM | When a deal is created |
|---|---|---|
| Bot: lead form | Name, phone, answers, source tag, Telegram ID | Once a phone number or key answer is given |
| Bot: catalogue order | Items, total, address | Once the order is confirmed |
| Chat in a business account | Customer, first message text, time | When the customer writes for the first time |
| Button under a channel post | Which post, which campaign | On moving to the bot or chat |
| Question in a group | Usually nothing | If a manager tags it as a lead by hand |

A minimal field set: name, phone, Telegram user ID, username (if any), source, time of first message, owner. A bot can ask for the phone number with a "share contact" button, which cuts typing errors. Basics of collecting leads in a bot: [Collecting leads with a Telegram bot: a guide for business](/en/blog/telegram-bot-for-leads/).

## Keeping the source: the start parameter

Telegram has no UTM tags, but the start parameter does the same job. A link looks like `t.me/your_bot?start=insta_december`, and when someone opens the bot it receives the text `/start insta_december`. The parameter can be up to 64 characters and may contain only Latin letters, digits, underscores and hyphens ([Telegram Bot Features](https://core.telegram.org/bots/features)).

A practical rule: a separate parameter for every ad campaign, blogger and channel post, and the bot writes it into the lead's "source" field. Then the CRM shows which channel brought leads and which brought sales. The same logic for websites: [UTM tags: how to know where every customer came from](/en/blog/utm-tags/).

## Three ways to connect

### 1. Directly through the bot's webhook

The bot receives updates via a webhook, and your server sends the lead to the CRM's API immediately. The Bot API supports ports 443, 80, 88 and 8443 for webhooks, and the `secret_token` parameter sends a secret in a header with every request so your server can confirm it really came from Telegram ([Bot API](https://core.telegram.org/bots/api)). It is the fastest and most flexible route, but you need a developer.

### 2. A ready integration or a middle service

Many CRMs offer a ready Telegram connector, or a bot builder sends each lead to an external URL and an automation service passes it to the CRM. It launches quickly, but every link in the chain is another point where things can break. On choosing a builder: [No-code Telegram bot builders vs a custom bot: how to choose](/en/blog/no-code-telegram-bot-builders/).

### 3. Business account chats

If managers sell from personal accounts, those chats never reach the CRM on their own. With Telegram Business you can connect a bot to the account: it processes messages on your behalf, and you choose which chats it can access ([Telegram blog](https://telegram.org/blog/telegram-business)). In the Bot API such a bot receives separate updates for messages from the business account ([Bot API](https://core.telegram.org/bots/api)). This requires Telegram Premium, so check availability in your app. On setup: [Telegram Business: opening hours, greetings and quick replies](/en/blog/telegram-business-features/).

| Method | Speed | Cost | Risk | Best for |
|---|---|---|---|---|
| Webhook + own code | Seconds | Development | Dependence on a developer | Hundreds of leads a month, complex funnel |
| Ready integration | Seconds to minutes | Subscription | Broken link, mismatched fields | A simple lead form |
| Bot on a business account | Seconds | Premium + bot | Access to personal chats | Businesses that sell in chats |
| Manual copying | Hours | Manager time | Lost leads | A test period only |

## Duplicates: one customer, one record

On Telegram one person may write to the bot and to a manager in the same week. Rules against duplicates:

- **The main key is the Telegram user ID.** Usernames and names change; the ID stays the same.
- **Normalise phone numbers** to one format: +998 XX XXX XX XX. "90 123 45 67" and "+998901234567" are the same customer.
- **A repeat request is not a new deal but a new task on the existing record** if the last deal is still open.
- **Keep the source:** store the first and the latest source in separate fields.

More detail: [Duplicate leads in your CRM: when one client applies twice](/en/blog/duplicate-leads-in-crm/).

## A response-time standard

The point of integration is that every lead reaches its owner quickly and reliably. Level Marketing replies to its own leads within 30 minutes. Write your own SLA down:

| Situation | Target | What the CRM does |
|---|---|---|
| New lead during working hours | 15–30 minutes | Task and notification to the owner |
| Deadline passed, no reply | Escalate at once | Alert to the manager's lead |
| Outside working hours | First hour of the morning | Auto-reply saying when you will answer |
| Customer writes again | Priority | Record moves to the top |

These numbers are guidelines; they depend on your niche and the number of managers. Why speed matters: [Lead response time: how it affects sales](/en/blog/lead-response-time/).

## Illustrative example: a home appliance shop

Illustrative example. A shop gets 450 enquiries a month from Telegram: 300 through the bot and 150 in managers' chats. Before integration, managers typed chat leads into the CRM by hand in the evening.

| Metric | Before | After |
|---|---|---|
| Enquiries in the CRM | 330 (73%) | 445 (99%) |
| Average first reply | 2 hours | 20 minutes |
| Conversion to sale (of CRM enquiries) | 12% | 15% |
| Sales | 40 | 67 |

With an average order of 2.5 million soums, the extra 27 sales bring 67.5 million soums of revenue a month. In this example the conversion lift is assumed to come from faster replies; in your own data, verify that by watching it for several months. Just as important, after integration you can finally reconcile the ad account with the CRM.

## Connection plan: 7 steps

1. List every Telegram entry point: bots, manager accounts, channel buttons.
2. Create CRM fields: Telegram ID, username, source, time of first message.
3. Build a start-parameter link for every ad and partner.
4. Choose the method: webhook, ready integration or a bot on a business account.
5. Set duplicate rules: merge by ID and phone.
6. Switch on the response-time standard and escalation.
7. For a week, compare daily counts in the bot, chats and CRM; if the gap exceeds 5%, find the break.

## Common mistakes

- **Connecting only the bot.** Chat leads stay outside, and the manager promises to "add them later".
- **Leads without a source.** The CRM has 400 leads, but nobody can tell which ad sold.
- **Using the username as the key.** It changes, and duplicates multiply.
- **Integration without notifications.** The lead reached the CRM, but nobody saw it.
- **Not watching for breaks.** A token was regenerated or a service payment lapsed, and leads vanish for a week. What to do when numbers do not match: [Ads Manager leads don't match your CRM: 7 causes and a check](/en/blog/ad-leads-vs-crm-mismatch/).

## Questions and answers

### Can personal Telegram chats be connected to a CRM?

Yes, through a bot connected to a business account, with Telegram Premium. The alternative is to send customers to a bot instead of a chat, and the bot passes the lead to the CRM itself.

### Which is better: a webhook or a ready integration?

For a simple form a ready integration is enough. With a catalogue, payments, several bots or custom routing rules, a webhook and your own code are more reliable.

### Should channel subscribers go into the CRM?

No. They are audience, not leads. Only people who wrote to the bot or chat and left a contact or a question belong in the CRM.

### How do I know the integration works?

Compare three numbers every day: new leads in the bot, new enquiries in chats and new deals in the CRM. A persistent gap means something is broken.

## Conclusion

Integrating Telegram with a CRM is not a technical project but sales discipline: every enquiry with its source, no duplicates and a reply within an agreed time. Start by listing every entry point and connect the one that brings the most leads first. If you want to see where your leads are getting lost, book Level Marketing's free audit.

## More on this topic

- [Duplicate leads in your CRM: when one client applies twice](/en/blog/duplicate-leads-in-crm/)
- [Lead response time: how it affects sales](/en/blog/lead-response-time/)
- [Connect a Meta lead form to your CRM: 4 ways and a checklist](/en/blog/connect-meta-lead-form-to-crm/)
