---
title: What is Unisender: plans, AI and a welcome email chain
description: What is Unisender: free and paid plans as of December 2026, AI tools, SPF/DKIM/DMARC and a worked example of an email chain for a 2,000-contact list.
date: 2026-12-12
slug: unisender-for-business
type: article
tags: Unisender, email marketing, mailing, leads, automation
key: unisender-biznes-uchun
rubric: sotuv
---

Unisender is a mailing service for email and other channels: you collect a customer list, build an email template and set up an automatic chain. The free plan covers 100 contacts and 1,500 emails a month. Below are the plans, AI, rules that keep mail out of spam and the maths of a chain after a lead form.

## Unisender pricing: free and paid plans, December 2026

According to the official [Russian-language price page](https://www.unisender.com/ru/prices/) the plans are as follows. Prices are in roubles; the exact sum depends on the number of contacts.

| Plan | Price (lowest on the page) | What it gives |
|---|---|---|
| Free | 0 ₽ | 100 contacts, 1,500 emails a month |
| Light | 672 ₽/month or 8,064 ₽/year | by number of contacts, unlimited emails |
| Standard | 952 ₽/month or 11,424 ₽/year | unlimited emails and AI tools |
| Bulk | by email package | for large volumes |
| Personal | by agreement | lists over 1 million contacts |

A list of 2,000 contacts will not fit the free plan: you need Light or Standard. Check the exact sum on the page after choosing the number of contacts.

## Unisender in Uzbekistan: payment and use

The price page lists roubles and Belarusian roubles as payment currencies, and Visa, Mastercard, Mir, YuMoney and bank transfer for companies as methods. We cannot guarantee that a payment from an Uzbek bank card will go through: try the free plan first and check payment yourself. Sending to addresses in Uzbekistan works technically like any email service, but deliverability depends on how your domain is set up (below).

## Unisender AI: what we confirmed

On the price page the Standard plan lists "AI tools: text, subject lines, a check of the email before sending". It also mentions an MCP server for preparing mailings in AI assistants such as Claude or Cursor. We did not confirm any other AI features. Read an AI-written email yourself and check prices, dates and addresses by hand.

## Unisender Go: what it is

Unisender Go is a separate service for transactional emails: an order confirmation, a password reset, a payment receipt. A mailing (promotions, news) and a transactional email are different things: the first one the customer consented to, the second goes automatically in response to their action. Check Unisender Go plans and API documentation on the [official site](https://www.unisender.com/); connecting the API usually needs a developer.

## Way 1: a welcome chain after a lead form

An ad lead often goes cold in 2–3 days. If besides a call you also get the email from the form, a three-email chain works:
- Day 0 (immediately): "Request received", what happens next and when we call.
- Day 2: one question-and-answer or a mini-example (a real one only).
- Day 5: a concrete offer and one button linking to the request form.

On connecting a lead form to a CRM and answering fast: [Connect a Meta lead form to your CRM](/en/blog/connect-meta-lead-form-to-crm/). Do not ask in the email to "write a code word in the comments": a link or a form only.

## Way 2: waking up a "sleeping" list

Customers who have not bought for 6–12 months are the cheapest audience. Send a series of two emails: the first with a concrete reason (a new product, a price change, a season), not "we miss you"; the second 4 days later to those who did not open, with a different subject. Count the result with the formula in [What is conversion rate](/en/blog/what-is-conversion-rate/).

## Way 3: a monthly digest

Once a month one email: 3 news items, 1 useful tip, 1 offer. Rule: one main button per email. A digest is a cheap way to stay in mind, but it needs a schedule. Use a task manager for recurring work like this.

## From Level Marketing's experience: a lead costs money, do not lose it

Every address in your mailing list was once a lead from an ad or a referral. At Level Marketing we have run advertising for 3 years: 25+ specialists, 200+ projects and over $700,000 of Meta ad budgets. The cost of a lead depends strongly on the niche; here are averages across our own ad accounts for Meta lead-form ads (these are ad numbers, not sales):

| Niche | Average cost per lead |
|---|---|
| Education | $1.59 |
| Clinics and medicine | $0.49 |
| B2B and production | $1.89 |
| Furniture and interior | $4.39 |

The practical conclusion: in a niche where a lead costs about $4 (interior design, for example) every lost lead is expensive, so the email chain and a fast call must work together. Our standard is to reply to a lead within 30 minutes: an email on day two does not replace an answer in the first hour. In education a free first step (a trial lesson, a master class) makes a lead several times cheaper: put it in the third email of the chain.

An email list is a second customer list: fill it with ads, bring people back with emails. If you would like us to look at your ads and lead handling for free, [leave a request](/en/request/). A public case on the topic: [Online course cases: 35,000 and 25,000 Telegram subscribers from zero](/en/blog/case-online-courses-telegram-audience/).

## Keeping mail out of spam: SPF, DKIM, DMARC

Your domain has to confirm that you sent the email. Under Google's rules ([Gmail sender requirements](https://support.google.com/a/answer/81126)), those who send more than 5,000 emails a day must set up SPF, DKIM and DMARC, keep the spam complaint rate below 0.30% (ideally below 0.10%) and support one-click unsubscribe in marketing emails. On a small list these settings also improve deliverability.

Checklist:
- Send from your company domain (info@yourcompany.uz), not from free mail.
- Add the SPF and DKIM records to DNS following Unisender's help pages.
- Start DMARC in "none" mode and watch the reports.
- Every email needs a visible "unsubscribe" link.

## Sample subject lines and email text

The subject line decides the open, so be specific. Samples (replace with your own):
- Chain email 1: "Request received: what happens next".
- Chain email 3: "Your offer is valid for 3 days".
- List reactivation: "Prices change on 1 January: buy at the old price".
- Digest: "December: 3 news items and 1 useful tip".

Text structure: why the email is in the first sentence, then one benefit, then one button. Long text and 5 links lower clicks. You can ask AI for subject variants, but enter prices and dates yourself.

## First week: what to set up

- Day 1: register and test on the free plan with 20–30 test contacts.
- Day 2: SPF and DKIM for your domain, a test email to yourself: check it lands in the Inbox.
- Day 3: connect your form or lead form to the list (Zapier/Make or through the CRM).
- Day 4: write the three-email chain and send it only to yourself and a colleague.
- Day 7: look at the first results (clicks, orders, unsubscribes): if unsubscribes exceed 1%, revisit the text or the frequency.

## Consent for mailing

Write only to people who agreed: put a clear checkbox by the form and keep the date of consent. Check the requirements of Uzbekistan's personal data law in the current text on lex.uz or with a lawyer: we do not quote article numbers here.

## Worked example: a list of 2,000 contacts (illustrative)

Illustrative example: 2,000 contacts with consent, average check 400,000 soums.

| Step | Rate | Result |
|---|---|---|
| Sent | 2,000 | 2,000 |
| Opened | 25% | 500 |
| Clicks | 4% of sent | 80 |
| Orders | 10% of clickers | 8 |
| Revenue | 8 × 400,000 | 3,200,000 soums |

One email brought 3.2 million soums; two emails a month would double that. For costs take the cheapest paid plan on the price page (672 ₽ or 952 ₽): the exact sum depends on the contact count. Real rates will differ: opens can be measured unreliably, so make clicks and orders your main numbers.

## Unisender, Mailchimp and SendPulse: comparison criteria

| Criterion | Unisender | Mailchimp | SendPulse |
|---|---|---|---|
| Interface language | Russian available | see the detailed article | see the detailed article |
| Payment currency | roubles, Belarusian roubles | see the article | see the article |
| Free plan | 100 contacts, 1,500 emails | see the article | see the article |
| Focus | email and automation chains | email and CRM | email and chatbots |

More: [Mailchimp for business](/en/blog/mailchimp-for-business/) and [SendPulse for business](/en/blog/sendpulse-for-business/). Criteria for choosing: will payment from your card go through, is the interface comfortable, and does the price fit your list size.

## Questions and answers

### What is Unisender?
A mailing service for email and other channels: lists, email templates, automatic chains and reports. Official site: unisender.com.

### Is Unisender free?
There is a free plan: 100 contacts and 1,500 emails a month. A bigger list needs a paid plan (December 2026).

### Does Unisender have an API?
Yes, the service provides an API with documentation on the site; connecting it usually needs a developer or a ready integration.

### Does email marketing work in Uzbekistan?
In some niches yes, especially B2B and online selling. Who it suits: [Email marketing: who needs it in Uzbekistan](/en/blog/email-marketing-basics/).

## Conclusion

Unisender is for reminding a consenting list about you and not losing leads. Start with a three-email chain, authenticate your domain and in month two bring back the cold list. To tie ads, leads and emails into one system, ask Level Marketing for a free audit.

## More on this topic

- [Mailchimp for business: free plan, pricing, alternatives](/en/blog/mailchimp-for-business/)
- [SendPulse: free plan, chatbots and pricing for business (2026)](/en/blog/sendpulse-for-business/)
- [Email marketing: who needs it in Uzbekistan and how to start](/en/blog/email-marketing-basics/)
