---
title: What is MailerLite: free plan, pricing and DKIM setup
description: What MailerLite is, free plan limits, paid plans, account approval, DKIM and SPF setup, plus a worked example from 1,200 contacts to orders in soums.
date: 2026-12-13
slug: mailerlite-for-business
type: article
tags: mailerlite, email marketing, automation, dkim, newsletter
key: mailerlite-biznes-uchun
rubric: sotuv
---

MailerLite is an email marketing service. You keep a contact database in it, send newsletters, build signup forms and simple pages, and set up automatic email sequences. It has a free plan, so a small business can start there.

## What MailerLite is and who needs it

MailerLite helps you stay in regular touch with customers by email. You collect contacts in one database, split them into groups and send a message by hand or automatically (for example, right after someone signs up).

An honest view for Uzbekistan: most customers live in Telegram and Instagram, and email gets opened less. Email makes sense when:

- you sell B2B and the decision maker reads a work inbox;
- you run an online course or learning centre, where students give an email at sign-up;
- you run an online store, where buyers leave an email at checkout;
- your audience is export or foreign.

If your database holds only phone numbers, MailerLite is not your first step: collect email addresses first. We cover enquiries and their cost in [what is a lead](/en/blog/what-is-a-lead/).

## MailerLite pricing and free plan (as of December 2026)

The official [pricing page](https://www.mailerlite.com/pricing) lists the following. Plan names and limits change often, so open the page yourself before buying.

| Plan | Price | Subscribers | Emails per month | Automations | Pages |
|---|---|---|---|---|---|
| Free | $0 | up to 250 | 2,500 | 3 | 1 site/page |
| Paid (entry) | from $12 a month | tiered | 10 times the subscriber tier | 50 | up to 10 |
| Paid (advanced) | from $25 a month | up to 200,000 | unlimited (fair use) | unlimited | unlimited |
| Enterprise | custom | 200,000+ | custom | unlimited | unlimited |

Notes: a new account gets 14 days of paid features without a card, then moves to Free; if you exceed Free limits, items are paused, not deleted. Yearly billing is listed at 10% off. The official page does not promise that payment works from Uzbekistan, so check the payment method first.

## MailerLite login and sign up: opening and approving an account

MailerLite login is on mailerlite.com with email and password. Sign up asks for a work email and company details. New accounts are usually reviewed manually to keep spam out, and the service may ask where your contacts came from. So:

- do not buy lists; add only people who gave consent (form, order, event list);
- give a real company name and website;
- sign up from an address on your own domain (not gmail.com), then verify the domain.

## MailerLite DKIM and SPF: authenticating your domain

MailerLite's help centre says mail sent from your own domain must be authenticated; a new account may send its first campaigns without it only during the 14-day trial ([official guide](https://www.mailerlite.com/help/how-to-verify-and-authenticate-your-domain)).

Steps:

1. In account settings open "Domains" and add your domain.
2. The "Authenticate" button shows the DKIM and SPF values.
3. Enter them in your registrar's DNS panel exactly as shown. They cannot be edited inside MailerLite, so copy carefully.
4. Click "Check DNS records". Verification is usually quick but can take up to 24 hours.

Tip: if your DNS panel appends the domain name by itself, try the short name such as "litesrv._domainkey", as MailerLite's troubleshooting article suggests.

## MailerLite AI: what is confirmed

According to the pricing page, the service has AI features under the name "HeyLite Intelligence": an AI writing assistant (paid plans), an AI landing page builder and an A/B test generator (limited on Free). The official page does not describe output quality in Uzbek, so edit the text yourself.

An example with an external AI (ChatGPT, Claude or Gemini):

> "A learning centre opened a new group. Write a 3-line email to a person who left a request but has not paid: greeting, an offer of a free trial lesson, a booking link [link]. Friendly tone, not formal. In Uzbek."

Privacy: do not upload the contact database (names, phones, emails) to an AI chat; give only a sample text.

## Three practical uses

### 1. A welcome sequence for a learning centre

Someone books a trial lesson and a series of emails goes out automatically. Illustrative example:

- day 0: "Request received, lesson on [date] at [time]";
- the day before: reminder and a map;
- after the lesson: feedback survey and a payment offer.

This fits inside the 3 automations of the Free plan. A free first step makes leads several times cheaper, which matches our experience (see the block below).

### 2. A repeat-purchase reminder for a store

A customer buys a consumable (cosmetics, supplements, filters), and near the end of its life an email goes out: "You bought 30 days ago, order a new one." The order date is stored as a contact field (via import) and the automation starts from that date.

### 3. A B2B newsletter

One email a month: new prices, warehouse stock, order lead times. The value is in a clean list: only companies with a contract or a request.

## From Level Marketing's experience: email starts to work once leads flow

We are a marketing agency in Tashkent: 3 years, 25+ specialists, 200+ projects and over $700,000 of ad budgets managed in Meta accounts. An email service does not bring customers by itself; it keeps the leads that ads or a website bring and returns to them. A lead-collection system has to come first.

Average cost per lead across our ad accounts (Meta lead-form ads, periods up to November 2026):

| Niche | Cost per lead |
|---|---|
| Education | $1.59 |
| B2B and production | $1.89 |
| Electronics and tools stores | $0.39 |
| Furniture and interior | $4.39 |

These are ad numbers, not sales. A practical rule: if a lead costs $2 and no email goes to it, the database stays dry. In education, send a confirmation right after the lead form and call within 30 minutes (our reply rule); the email sequence complements the call but does not replace it. In education a free first step (trial lesson, master class) makes leads several times cheaper, and the sequence should lead exactly to that lesson. See how we worked with an online-course audience: [online course cases](/en/blog/case-online-courses-telegram-audience/).

We present the monthly report to the client in person at their office. We can review the path from your leads to your email list in a free audit: [leave a request](/en/request/).

## Forms, pages and sending rules

A signup form can sit on your website or be used as a separate page; the Free plan lists 3 forms and 1 page. Keep the form short: a name and an email are enough; add phone as a separate field only if you need it.

Three sending rules:

1. **Consent.** Write only to people who left their email themselves. Every email needs an unsubscribe link; MailerLite adds it automatically.
2. **Frequency.** With a new list start at 2–4 emails a month and watch complaints and unsubscribes.
3. **One offer.** One button and one goal per email: booking, payment or a call.

The subject line decides the open: a concrete one ("3 seats left in the group") usually beats a generic one ("News"). That is a hypothesis, so test it on your list: send the same email with two subjects 50/50 and compare opens.

## Worked example: 1,200 contacts to orders (illustrative example)

The numbers are illustrative; measure your own list.

| Stage | Value | Calculation |
|---|---|---|
| Contacts | 1,200 | — |
| Opened | 35% | 420 |
| Clicked | 4% | 48 |
| Submitted a request | 25% | 12 |
| Ordered | 40% | 5 |

With an average order of 300,000 soums: 5 × 300,000 = 1,500,000 soums. If we assume the plan costs $30 a month ≈ 375,000 soums (rate 12,500, illustrative), the campaign covers the cost about four times. Track each metric separately: opens reflect subject and sender name; clicks reflect text and offer; orders reflect your sales process. How to calculate conversion: [what is conversion rate](/en/blog/what-is-conversion-rate/).

## MailerLite versus other services: neutral comparison

| Criterion | MailerLite | Mailchimp | Brevo | Unisender | GetResponse |
|---|---|---|---|---|---|
| Free plan | yes, see official page | see official page | see official page | see official page | see official page |
| Landing pages | yes | yes | yes | yes | yes |
| Automations | yes | yes | yes | yes | yes |
| Russian interface | check | check | check | check | check |
| Paying from Uzbekistan | check | check | check | check | check |

Choose by subscriber count, automation complexity, interface language and payment method. More: [Mailchimp](/en/blog/mailchimp-for-business/), [Brevo](/en/blog/brevo-for-business/), [Unisender](/en/blog/unisender-for-business/), [GetResponse](/en/blog/getresponse-for-business/).

## Questions and answers

### Is MailerLite free?

Yes, there is a free plan, but it is limited: the official page lists up to 250 subscribers and 2,500 emails a month. Limits may change, so check before you buy.

### Why is my MailerLite account under review?

New accounts are reviewed to prevent spam. Real company details, an address on your own domain and a clear contact source speed it up.

### Why does MailerLite need DKIM?

DKIM is a digital signature proving the email was sent from your domain. Without it the chance of landing in spam is higher, and the help centre lists authentication as a requirement.

### Can I send emails in Uzbek?

The email text can be in any language. The official page does not list an Uzbek interface.

## Conclusion

On the free plan, MailerLite is a good start for a list of up to 250 contacts, but the value comes from collecting contacts properly, setting up DKIM and running a simple welcome sequence. To review the ads, form and email chain together, use Level Marketing's free audit.

## More on this topic

- [Mailchimp for business: free plan, pricing, alternatives](/en/blog/mailchimp-for-business/)
- [Brevo for business: free plan, pricing and SPF/DKIM setup](/en/blog/brevo-for-business/)
- [What is Unisender: plans, AI and a welcome email chain](/en/blog/unisender-for-business/)
