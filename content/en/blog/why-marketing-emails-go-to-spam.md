---
title: Why marketing emails go to spam and how to fix it
description: Why marketing emails go to spam: SPF, DKIM and DMARC, subscriber consent, list hygiene, one-click unsubscribe, a pre-send checklist and a recovery plan.
date: 2026-12-27
slug: why-marketing-emails-go-to-spam
type: article
tags: email marketing, spam, SPF DKIM, customer list
key: email-xat-spamga-tushmasligi-uchun-nima-qilish
rubric: sotuv
cohort: biz3
---

Marketing emails go to spam mainly because the sending domain is not authenticated with SPF, DKIM and DMARC, because recipients never agreed to receive them and press "Spam", and because unsubscribing is hard. Old addresses and misleading subject lines add to it. A list of forbidden words will not save you.

## Causes and fixes

Mail services judge the sender and how recipients react.

| Cause | Symptom | Fix |
|---|---|---|
| Domain not authenticated | mail rejected or flagged | set up SPF, DKIM, DMARC |
| No consent | people press Spam | build the list by sign-up |
| Dead addresses | many bounces | clean the list |
| Hard to unsubscribe | complaints rise | one-click exit |
| Misleading subject | opened and closed at once | match subject to content |
| Sudden large volume | new domain looks suspicious | increase gradually |

## What Google requires

The [Gmail sender guidelines](https://support.google.com/a/answer/81126?hl=en) (as of December 2026) require every sender to set up SPF or DKIM and to keep the spam rate in Postmaster Tools below 0.3%. Those sending more than 5,000 messages a day need SPF, DKIM and DMARC, plus one-click unsubscribe and a clearly visible unsubscribe link in marketing messages.

Other mail services have their own rules, but this routine is sound hygiene.

## SPF, DKIM and DMARC in plain words

- **SPF** lists the servers allowed to send for your domain.
- **DKIM** is a digital signature showing the message was not altered.
- **DMARC** says what to do with mail that fails and where to send reports.

All three go into the domain's DNS. Your email service supplies the exact records. If you cannot do it, hand it to whoever manages your domain or mail. Send bulk email from your own domain, not a personal free mailbox.

## Keeping the list clean

Do not write to bought or scraped addresses. Say on the sign-up form what you will send and how often. Remove bouncing addresses. Ask long-silent readers whether they still want your emails and stop if there is no answer. Basics of collecting contacts are in [email marketing](/en/blog/email-marketing-basics/).

## Pre-send checklist

1. The sender name is recognisable.
2. The subject matches the content.
3. The email is not just one large image.
4. Links lead to your domain and work.
5. The unsubscribe link is visible.
6. A test went to you and a colleague.
7. It reads well on a phone.

If the test lands in spam, first check the SPF and DKIM results in the message headers.

## From Level Marketing's experience: record the starting point

Level Marketing is a Tashkent marketing agency with 3 years of work, more than 25 specialists and over 200 projects. Our projects open with a brief and a starting point, and the strategy records plan against actual. For email that means writing down before the first send how many addresses you have, where they came from and when you last wrote.

If those answers are vague, technical setup will not rescue the campaign. For a small business email is often a supporting channel, so check with data where customers really reply. We can review your channels in a [free audit](/en/request/).

One more practical step: write down who has access to the domain, the mail service and the sending platform. If DNS access is lost when a contractor changes, fixing a single record can take weeks.

## If your mail is already in spam

Reduce volume for a while and write only to people who opened recently or subscribed on your site. Check DNS records and the complaint rate and remove bounces. You can ask subscribers to mark you as not spam, but list quality is the real cure. Reputation recovers gradually, not in a day.

## A staged recovery plan: an illustrative example

Say a Tashkent learning centre has 4,000 old addresses and recent mail goes to spam. Writing to everyone at once makes it worse.

| Stage | Recipients | Volume | Watch | Move on when |
|---|---|---|---|---|
| Week 1 | opened or clicked in 3 months | 300 | bounces, complaints | complaints under 0.3% |
| Weeks 2–3 | inactive website subscribers | 800 | opens, clicks, unsubscribes | no sharp rise in unsubscribes |
| Week 4 | the rest, "still interested?" | remainder | replies | silent ones are removed |

The volumes are examples, not a standard. If results worsen, stop and find the cause.

## Content and layout

Make it look like a normal message: one main action, a link instead of heavy attachments and a plain-text version. Unfamiliar short links and capital letters lower trust. Remind readers who you are and why they are on the list, for example "you subscribed on our website".

## Questions and answers

### Do words like "discount" or "free" send mail to spam?

A single word rarely decides it. Sender reputation and recipient reactions matter more.

### Will an unsubscribe link lose me customers?

Someone who wants to leave will press Spam without it, which hurts far more.

### Where can I see the complaint rate?

For Gmail, in Google Postmaster Tools once your domain is verified.

### Does a small list need DMARC?

It is still advisable below 5,000 messages, as it protects your domain against spoofing.

## Conclusion

Authenticate the domain, write only to those who agreed, make leaving easy and watch complaints. Your chances of reaching the inbox rise considerably, though nobody can guarantee it.

## More on this topic

- [Email marketing: who needs it in Uzbekistan and how to start](/en/blog/email-marketing-basics/)
- [What is spam? Types, warning signs and protection](/en/blog/what-is-spam/)
- [Customer database sheet template: columns and status](/en/blog/customer-database-sheet-template/)
