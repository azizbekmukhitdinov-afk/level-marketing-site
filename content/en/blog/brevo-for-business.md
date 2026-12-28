---
title: Brevo for business: free plan, pricing and SPF/DKIM setup
description: What Brevo is, 300 free emails a day, Starter, Standard and Professional prices as of December 2026, AI tools, SPF/DKIM/DMARC and the maths of a 2,000-contact list.
date: 2026-12-12
slug: brevo-for-business
type: article
tags: Brevo, email marketing, Sendinblue, newsletter, SPF DKIM
key: brevo-biznes-uchun
rubric: sotuv
---

Brevo (formerly Sendinblue) is a service that sends email, SMS and messages in other channels and keeps your customer database. The free plan lets you send up to 300 emails a day, and paid plans start at $9 a month. Below: plans, the AI tools we confirmed, the domain setup that keeps mail out of spam, and the maths of a 2,000-contact list.

## What Brevo is and how it relates to Sendinblue

Brevo is the new name of Sendinblue: the service changed its name, the product is the same. On the official [brevo.com](https://www.brevo.com/pricing/) the products are grouped like this: marketing (campaigns and automation), sales (CRM and pipelines), transactional messaging (email, SMS and WhatsApp through an API), customer data and loyalty. A small business mostly needs email campaigns and a simple CRM.

Brevo is hosted in the EU and states GDPR and CCPA compliance. For a user in Uzbekistan one thing matters: no bank card is needed to sign up, only an email address and an organisation name.

## Brevo pricing: free and paid plans (December 2026)

On the official [pricing page](https://www.brevo.com/pricing/) with monthly billing:

| Plan | Price | Email volume | What it gives |
|---|---|---|---|
| Free | free | 300 emails a day | after account approval; the Brevo footer stays in emails |
| Starter | $9/month ($97/year) | from 5,000 a month | drag-and-drop editor, templates, AI content generator, forms, segmentation |
| Standard | $18/month ($194/year) | more than Starter | automation, A/B testing, AI send-time optimisation, one landing page |
| Professional | $499/month ($5,389/year) | from 150,000 a month | WhatsApp, popups, push, 10 seats, AI segmentation |
| Enterprise | on request | for 1M+ contacts | dedicated IP, SSO |

Yearly billing shows a 10% discount. The exact volume and price depend on the chosen volume, so check the page. According to the official FAQ payment is by bank card (through Adyen) or PayPal; we do not guarantee that an Uzbek card will go through, so test the free plan first.

## AI in Brevo: what we confirmed

The pricing page lists these AI tools:
- **AI content generator** (from Starter): subject lines and email copy, tone adjustment;
- **AI send time optimization** (from Standard): sends when each contact is most likely to engage;
- **AI segmentation and AI Data Analyst** (Professional): audience groups and answers to questions through «Aura AI»;
- **MCP for ChatGPT & Claude**: manage campaigns and contacts from ChatGPT or Claude.

We did not confirm other AI features. Practical rule: read an AI-written email yourself and check prices, dates and addresses by hand. Judge the quality of Uzbek or Russian text by eye too: automatic translation often comes out clumsy.

## SMS and WhatsApp: what about Uzbekistan

The page says SMS credit is «sold separately» and WhatsApp is in the list of extra channels on the Professional plan. We could not confirm from official information whether they work to Uzbek numbers or at what price, so we make no promise. If you plan this channel, ask support first and send one test message. The email channel works to Uzbek addresses like any other service.

## SPF, DKIM and DMARC in plain words

These three records prove that an email really came from your domain. Without them mail lands in spam.

- **SPF** is a list of servers allowed to send mail on behalf of the domain.
- **DKIM** is a digital signature on the email: it shows the message was not changed on the way.
- **DMARC** is a rule for what to do when SPF or DKIM do not match (let it through, send to spam or reject).

In Brevo the domain-authentication section shows the records you add to your domain settings (DNS); you can usually ask your domain registrar or hosting for help. Google's [official sender guidelines](https://support.google.com/a/answer/81126) say bulk senders need SPF, DKIM and DMARC. The rule targets those sending more than 5,000 emails a day, but even at small volumes these records improve delivery. On domains and hosting: [What are a domain and hosting? Costs and checklist](/en/blog/what-are-domain-and-hosting/).

## Three working situations

### 1. A welcome series for a learning centre

For a person who left a request, three emails: day 0, «request received, when we will call»; day 2, a short useful piece about a lesson or teacher; day 5, a button to sign up for a trial lesson. One main button per email. Brevo builds such a chain in the automation section, starting from the Standard plan.

### 2. A follow-up after an unfinished request

Sometimes a person leaves an email but does not sign up for a trial lesson. Put such contacts in a segment and send one reminder after 3 days: a reason (a new group, places left) and a link. Do not ask people to «write a code word in the comments»: a link or a form only.

### 3. A monthly newsletter

Once a month one email: 3 news items, 1 useful tip, 1 offer. Rule: one main button. It is the cheapest way to stay in mind, but it needs a schedule. Put the recurring job in a calendar.

## The maths: a funnel for a 2,000-contact list

Illustrative example (for the calculation, not a real result). The list is 2,000 contacts, the free plan limit is 300 emails a day.

| Stage | Rate | Result |
|---|---|---|
| Sent | 2,000 emails at 300 a day | about 7 days |
| Delivered | 97% | 1,940 |
| Opened | 30% | 582 |
| Clicked | 2.5% of delivered | 48 |
| Left a request | 12% of clickers | 6 |

6 requests at a 25% sales conversion give 1–2 customers. With an average cheque of 3,000,000 soums that is 3–6 million soums. Conclusion: while the list is small, watch email quality; the main gain comes from how you build the list, not from sending itself. The conversion formula: [What is conversion rate? How to calculate and improve it](/en/blog/what-is-conversion-rate/).

## From Level Marketing's experience: a learning centre's list and the role of email

For a learning centre email is the second layer after the request; the first is advertising and a fast reply. Level Marketing is an agency in Tashkent: 3 years, 25+ specialists and 200+ projects, with over $700,000 of budgets in Meta accounts.

Averages for the education niche across our own ad accounts (Meta lead-form ads; these are ad numbers, not sales): average cost of a lead $1.59, $1.27 in Tashkent and $2.13 in the regions; language schools usually $2–4.

Practical rules that follow:
1. When a lead costs money, each one is valuable, so a welcome series does not replace a call, it adds to it. We made a reply within 30 minutes our standard.
2. A free first step (a trial lesson, a master class) makes a lead several times cheaper. Point the third email of the chain at that step.
3. Fill the list with advertising: one lead form brings new contacts every day, and emails bring them back to life.

| Niche | Average lead cost across our ad accounts |
|---|---|
| Education | $1.59 |
| Clinics and medicine | $0.49 |
| B2B and production | $1.89 |

A public education case: [Online courses case](/en/blog/case-online-courses-telegram-audience/). Want a free review of your ads and email chain? [Leave a request](/en/request/).

## Consent, unsubscribing and frequency

Collect contacts only from people who agreed: a checkbox in the form and clear wording about what the person is signing up for. Every email needs an unsubscribe link; mailing services usually add it automatically. Do not buy lists: such addresses bring spam complaints and damage your domain's reputation. For the first months one or two emails a month plus the welcome series is enough. Check the personal-data rules in Uzbekistan in the current law.

## Brevo, Mailchimp, Unisender, SendPulse and GetResponse: a neutral comparison

By criteria; check plans on each service's official page.

| Criterion | Brevo | Unisender | Mailchimp, SendPulse, GetResponse |
|---|---|---|---|
| Free plan | 300 emails a day | 100 contacts, 1,500 emails a month | in separate articles |
| Currency and payment | dollars, card or PayPal | roubles | in separate articles |
| AI | content, send time, segmentation | text and subject lines | in separate articles |
| SMS | separate credit | separate service | in separate articles |
| Convenient for | starting on a free plan with a daily limit | Russian-language interface | — |

More: [Mailchimp for business: free plan, pricing, alternatives](/en/blog/mailchimp-for-business/), [What is Unisender: plans, AI and a welcome email chain](/en/blog/unisender-for-business/), [SendPulse: free plan, chatbots and pricing for business (2026)](/en/blog/sendpulse-for-business/) and [GetResponse pricing, free plan and revenue per 1,000 emails](/en/blog/getresponse-for-business/). General approach: [Email marketing: who needs it in Uzbekistan and how to start](/en/blog/email-marketing-basics/).

## Launch checklist: 7 steps

- Open a free account and wait for sending approval.
- Set up domain authentication (SPF, DKIM, DMARC).
- Collect contacts only from people who agreed (through a form).
- Build the first chain of 3 emails.
- Test the subject line in two versions.
- Count the result by opens, clicks and requests.
- If the daily limit is too tight, move to Starter.

## Questions and answers

### Is Brevo free?

Yes, the Free plan is free and after account approval allows up to 300 emails a day. The Brevo footer stays in the email; removing it is on paid plans.

### Does Brevo work in Uzbekistan?

Sending email works as with other services. Payment (card or PayPal) and SMS and WhatsApp in Uzbekistan are not guaranteed; ask official support.

### Does Brevo have AI?

Yes, the pricing page lists an AI content generator, AI send-time optimisation, AI segmentation and MCP for ChatGPT and Claude. What you get depends on the plan.

### Are Brevo and Sendinblue the same thing?

Yes, Sendinblue changed its name to Brevo. Instead of the old «sendinblue login», sign in through brevo.com.

## Conclusion

Brevo is a clear start for a small list: 300 free emails a day and, if needed, Starter from $9. What matters most is domain authentication and a list of people who gave consent. If you want to link ads and an email chain into one system, use Level Marketing's free audit.

## More on this topic

- [Mailchimp for business: free plan, pricing, alternatives](/en/blog/mailchimp-for-business/)
- [What is Unisender: plans, AI and a welcome email chain](/en/blog/unisender-for-business/)
- [SendPulse: free plan, chatbots and pricing for business (2026)](/en/blog/sendpulse-for-business/)
