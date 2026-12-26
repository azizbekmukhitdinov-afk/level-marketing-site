---
title: What is Twilio and how to use it: SMS and APIs
description: What is Twilio and how to use it: APIs for SMS, calls and WhatsApp, the trial account, SMS pricing to Uzbekistan and sender ID rules.
date: 2026-12-26
slug: what-is-twilio-and-how-to-use-it
type: article
tags: Twilio, SMS, API, integration
key: twilio-nima-va-qanday-ishlatiladi
rubric: biznes
cohort: biz2
---

Twilio is a communications platform for developers: through an API, a website, app or CRM can send SMS, make voice calls, message on WhatsApp and send email. It is not a ready marketing dashboard, so someone has to build the integration.

## Why use Twilio

To automate order confirmations, visit reminders, login codes and calls to customers. For an international audience, one API covers many countries.

## Products

| Product | Job | Example |
|---|---|---|
| SMS / Messaging | text messages | order status |
| Voice | calls | automatic reminder |
| WhatsApp | messenger messages | foreign customer |
| Email | sending mail | receipt and letters |

## The trial account

According to [Twilio’s documentation](https://www.twilio.com/docs/usage/tutorials/how-to-use-your-free-trial-account), the trial opens without a card, lasts 30 days and includes free units per product, among them 100 SMS, 100 WhatsApp messages, 3,000 emails and 75 voice minutes. Check trial limits and supported countries there.

## What an SMS to Uzbekistan costs

The [pricing page](https://www.twilio.com/en-us/sms/pricing/uz) shows, as of November 2026, $0.4571 per outbound segment to Uzbekistan. Prices can change and carrier fees may apply.

**Segments matter.** In the standard Latin encoding one SMS holds up to 160 characters, but Cyrillic and the ‘ mark in Uzbek letters switch the whole message to Unicode, cutting a segment to 70 characters.

Illustrative: 1,000 customers receiving a two-segment text is 2,000 segments × 0.4571, about $914. Fitting into one segment halves it.

## Rules for Uzbekistan

From [Twilio’s Uzbekistan guidelines](https://www.twilio.com/en-us/guidelines/uz/sms):

- the Ucell network requires a registered sender ID, and unregistered messages are blocked from 3 August 2026;
- two-way SMS is not supported;
- get consent first, send in daytime and allow opting out.

Check local rules with a lawyer; for customer data see [customer database and personal data](/en/blog/customer-database-personal-data-uzbekistan/).

## From Level Marketing's experience: a text does not replace a reply

Level Marketing is a marketing agency in Tashkent with more than 25 specialists, and replying to a lead within 30 minutes is our rule. An automatic SMS says the enquiry arrived, but the sale is decided by a person’s reply.

We advise sending an ad lead one short confirmation and opening a task for the manager at once. Our CRM has an AI assistant that reminds the team about leads with no call, and the same logic can be set up in any system. Across our ad accounts a clinic lead averages $0.49, and even a cheap lead is lost without a reply. To check the path from enquiry to reminder, [book a free audit](/en/request/). After a month compare messages sent with customers who replied, and adjust wording and timing.

## How to connect

1. Register and verify phone and email.
2. Take keys from the console and keep them on the server.
3. Send a test message.
4. Register your sender name.
5. Collect consent and offer an opt-out (a link or phone number): two-way SMS is not supported, so a STOP reply will not reach you.
6. Track delivery statuses.

The idea of an integration is explained in [what is an API](/en/blog/what-is-an-api/).

## Reducing cost

- Send only messages that are needed.
- Fit text into one segment.
- Shorten links.
- Block duplicate sends.
- Offer a cheaper channel such as a Telegram bot where possible.

## Alternatives

If you text only within Uzbekistan, compare local SMS providers’ rates and registration rules, which are often handier. If customers use Telegram, bot reminders cost less. For international reach a platform such as Twilio makes sense.

## Message templates

Short, clear text lowers cost and complaints:

> **Order:** [Shop]: order No. 123 accepted. Total 250,000 soum.
> **Reminder:** [Clinic]: your visit is tomorrow at 10:00. To cancel: [number].
> **Confirmation:** Enquiry received. We will call within 30 minutes.

Count characters before sending: with Cyrillic, the ‘ mark or emoji, a segment shrinks to 70.

## Counting segments

| Text length | Encoding | Segments |
|---|---|---|
| 140 characters | standard Latin | 1 |
| 140 characters | Unicode (Cyrillic or ‘) | 3 |
| 200 characters | standard Latin | 2 |

In a joined long message part of each segment carries technical data (153 characters standard, 67 Unicode per part), so do not write right at the edge. 1,000 recipients at 3 segments cost about $1,371, at 1 segment $457.

## Watching errors

Failed messages show in console statuses: a wrong number, carrier filtering or sender ID registration can cause rejection. Do not tie an important notice to one channel; if it fails, the manager should call. If a key leaks into code, issue a new one at once.

## An illustrative clinic example

A Tashkent clinic has 40 bookings a day and some patients do not show up. The system sends a reminder the day before: if the text fits one segment, 1,000 messages a month cost about $457. Compare that with bot reminders, an administrator’s calling time and a local SMS rate. Measure no-shows in your own log before expanding the channel.

## Consent and data handling

Record how you obtained each number: form tick, date, wording. Keep marketing messages apart from service ones and send only to those who agreed. Show how to stop in every marketing text and mark opt-outs at once. Never put diagnoses, card numbers or passwords in an SMS.

## Questions and answers

### Is Twilio free?

After the 30-day trial you pay for usage.

### Do I need a developer?

For API work yes; a simple test can be run in the console.

### Do SMS reach Uzbekistan?

There are price and rule pages, but Ucell requires sender ID registration.

### Can WhatsApp be connected?

Yes, but Meta rules and template approval apply.

## Conclusion

Twilio is strong for international messaging and flexible integration, but SMS to Uzbekistan can be expensive, so calculate first and compare local options. If enquiries go unanswered, a [free audit](/en/request/) helps.

## More on this topic

- [What is an API? A plain explanation for business](/en/blog/what-is-an-api/)
- [Customer database and personal data in Uzbekistan: a guide](/en/blog/customer-database-personal-data-uzbekistan/)
- [What is Power Automate and how to use it: first flow](/en/blog/what-is-power-automate-and-how-to-use-it/)
