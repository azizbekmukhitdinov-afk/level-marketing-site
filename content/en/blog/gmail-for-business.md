---
title: Gmail for business: own-domain email and a 5-person team setup
description: Free @gmail.com versus info@yourcompany.uz, plus labels, filters, templates, delegation, 2-step verification, spam avoidance and a mailbox setup for a 5-person team.
date: 2026-12-13
slug: gmail-for-business
type: article
tags: Gmail, business email, Google Workspace, email, templates
key: gmail-biznes-uchun
rubric: biznes
---

Gmail is Google's email service: you get a free @gmail.com address and read mail in a browser or an app. For business, mail on your own domain (for example info@kompaniya.uz) is better: such an address is connected through Google Workspace, while the familiar Gmail interface stays. On the pricing page this mail starts with the Starter plan (December 2026).

## What Gmail is and why a business needs it

Gmail groups messages with labels, searches fast and has a built-in spam filter. What matters for business is that the client sees who the message is from. A commercial offer from "ali.sales2024@gmail.com" is trusted less than one from "ali@kompaniya.uz". That is why a company needs its own domain and mail attached to it.

Two options compared:

| Criterion | Free @gmail.com | Own domain (Google Workspace) |
|---|---|---|
| Address | name@gmail.com | name@kompaniya.uz |
| Price | free | monthly fee per user |
| When an employee leaves | the account belongs to them, no control | an admin manages the account and hands over data |
| Management | none | admin console: users, mandatory 2-step verification |
| Delegation (mail on someone's behalf) | up to 10 delegates | up to 1,000 delegates |
| Gemini | set up separately | the pricing page lists Gemini in Gmail from Starter |

Delegation limits come from [Google's help page](https://support.google.com/mail/answer/138350). Gemini in Gmail has its own article, so it is not repeated here: [Gemini in Gmail, Docs and Sheets: plans, languages, 3 uses](/en/blog/gemini-in-gmail-docs-sheets/).

Decision rule: if you work alone and have no clients yet, free Gmail is enough. With at least one employee and business correspondence with clients, move to your own domain.

## How to create a Gmail account and log in (gmail account, gmail login)

1. Open accounts.google.com and choose "Create account".
2. Enter your name, date of birth and an address. For business use a short, clear one: "firstname.lastname" or a role.
3. Set a password and add a phone or recovery e-mail; Google sometimes asks for phone verification.
4. Turn on 2-step verification straight away (below).

For "gmail login" use the Google account page and keep the password in a password manager, not in the browser. Google's official pages list no separate restriction for Uzbekistan, and the service is widely used in the country. The interface language is chosen in account settings; check whether Uzbek and Russian are offered in your own account.

## Labels, filters and templates: getting organised

**Labels** replace folders, but one message can carry several labels. A minimal business set: "Client: new", "Offer sent", "Waiting for payment", "Contract". Colour them.

**Filters** tag messages automatically. To create one: click the settings icon in the search bar, enter a condition (for example "to: info@kompaniya.uz and the text contains price"), then "Create filter" and "Apply the label". Never use the "Delete it" option on client messages.

**Templates** are for repeated replies: turn on the Templates section in settings (the interface changes, so check the name in your account), then insert a template from the three-dot menu while writing.

**Signature**: name, position, phone, website. Avoid pictures and a colourful logo: they push a message closer to spam and do not show everywhere.

**Scheduled send and reminders**: a message can be scheduled for the client's working hours (for example 9:00), and Snooze brings a message back to the top at a chosen time. Gmail may also show a nudge for messages that got no reply; check how the feature behaves in your settings.

## Delegation, 2-step verification and security

**Delegation** lets another person read, send and delete messages on your behalf without sharing your password. According to Google's help page a delegate cannot chat or change your password; the invitation expires after a week and access can take up to 24 hours to start. It is set up on a computer in the Accounts section, not in the app. Meaning: a director's assistant works in the mailbox without asking for a password.

**2-Step Verification** protects the account even when a password leaks: sign-in also needs a phone confirmation or a key. Turn it on and keep backup codes somewhere safe. In Workspace an admin can make it mandatory for all staff.

**Privacy**: before forwarding a message, check it contains no contract or passport copy. Do not give links the "Anyone with the link" right.

## Why messages land in spam: 7 mistakes

According to Google's sender requirements ([Email sender guidelines](https://support.google.com/mail/answer/14229414)) all senders must set up SPF or DKIM, bulk senders SPF, DKIM and DMARC; the share of messages users mark as spam should stay below 0.1% and never reach 0.3%. If requirements are not met, messages may be rejected or delivered to spam.

1. SPF/DKIM/DMARC records are not set for the domain (the DNS section at your domain registrar).
2. Hundreds of messages are sent at once from a new address.
3. The message is a single picture or has too many links.
4. A shouting subject line ("URGENT!!!", "100% GUARANTEE").
5. A bulk message with no way to unsubscribe.
6. Mailing an old unchecked list.
7. Content so unwelcome that recipients press "Spam".

Check: send a test message to your own second mailbox and, via "Show original", confirm SPF, DKIM and DMARC show PASS.

## From Level Marketing's experience: reply speed and the commercial offer

Level Marketing is a marketing agency in Tashkent: 30+ brands trust us, we have run more than 200 projects and managed over $700,000 of ad budgets in Meta accounts. For email work the closest rule is replying to a lead within 30 minutes. In a team that works through mail it means one thing: every incoming message has one owner, otherwise it gets lost in a shared inbox.

Across our ad accounts the average lead cost in B2B and production is about $1.89 (lead-form ads; Tashkent $2.18, regions $1.33). Another observation: in B2B a call button often works better than a form. Practical takeaway: after a commercial offer sent by mail, the message alone is not enough, a call should follow. These are ad numbers, not sales.

| Field (average lead cost across our accounts) | Cost |
|---|---|
| B2B and production | $1.89 |
| Education | $1.59 |
| Medicine | $0.49 |

Our own CRM has an AI assistant that checks call quality and reminds the team about leads with no call; email needs the same discipline: a message without a reminder is forgotten. In our 6-step process (brief, strategy, content, launch, optimisation, report) email serves as the written trail of agreements with the client. To review your ads and funnel together, [request a free audit](/en/request/).

## 3 business uses

### 1. A shared sales inbox

Goal: every message to sales@kompaniya.uz has an owner.

1. Create the sales@ address and delegate access to the owner (or set it up as a group address in Workspace).
2. Filter: messages "To: sales@" get the label "Client: new".
3. At the start and end of the day review the label; after replying switch the label to "Offer sent".
4. Make a 30-minute reply norm a rule.

### 2. A commercial-offer template

Illustrative example (template text, adapt it):

> Subject: Offer for [company]: [service], valid until [date]
> Hello [name]! Following our conversation I attached the offer for [service]. Price: [amount] soums, term: [days] days. Next step: a 10-minute call on [date] at [time]. If you have questions, I will answer.

Attach the document as a PDF. For the proposal template: [Google Docs explained: proposal template, PDF, sharing mistakes](/en/blog/google-docs-for-business/).

### 3. Follow-up and reminders

After sending the offer: apply the "Offer sent" label and Snooze for 3 days. On day three send a short message: "[Name], if you have questions about the offer, reply to this message or pick 15 minutes at [link]". Use a link or a form rather than asking for a code word.

## Worked example: mail for a 5-person team

Illustrative example: a small trading company, 5 employees, domain kompaniya.uz.

| Step | What is done |
|---|---|
| 1 | Domain and a Workspace Starter account (pricing page: €6.80 per user) |
| 2 | Addresses: director, 2 sellers, accountant, marketer; shared info@ and sales@ |
| 3 | Admin: 2-step verification mandatory for everyone |
| 4 | Common labels and shared filters |
| 5 | One signature template |
| 6 | SPF/DKIM/DMARC in DNS, checked with a test message |

Calculation (from €6.80 on the pricing page, before tax, per year): 5 × €6.80 × 12 = €408. On Standard (€13.60): 5 × €13.60 × 12 = €816. For new customers the pricing page also shows 10% off for the first 12 months; check the final amount and whether payment works from Uzbekistan in your own account before buying.

Which plan to choose and how to offboard an employee: [Google Workspace pricing: plans, 8-user cost and admin basics](/en/blog/google-workspace-for-business/). An alternative: [What is Outlook: business email on your domain and setup list](/en/blog/outlook-for-business/).

## Questions and answers

### Is Gmail free?

A regular @gmail.com account is free. Mail on your own domain (info@kompaniya.uz) is paid through Google Workspace; the pricing page lists Starter at €6.80 per user.

### Can I read Gmail in a phone app?

Yes, there are apps for Android and iPhone and several accounts can be added. Delegation is set up from a computer only.

### Do I need a separate Gmail for work?

To keep personal and work mail apart, yes. Best of all, an address on your company domain.

### Does Gmail have AI?

The pricing page lists "Gemini AI assistant in Gmail" under Starter. Features, languages and limits: [Gemini in Gmail, Docs and Sheets: plans, languages, 3 uses](/en/blog/gemini-in-gmail-docs-sheets/).

## Conclusion

Gmail itself is simple, the strength is in the setup: labels, filters, templates, delegation, 2-step protection and correct DNS records. An address on your company domain raises client trust and keeps data when an employee leaves. To review your ads and sales process together, book Level Marketing's free audit.

## More on this topic

- [Gemini in Gmail, Docs and Sheets: plans, languages, 3 uses](/en/blog/gemini-in-gmail-docs-sheets/)
- [What is Outlook: business email on your domain and setup list](/en/blog/outlook-for-business/)
- [Google Workspace pricing: plans, 8-user cost and admin basics](/en/blog/google-workspace-for-business/)
