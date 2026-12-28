---
title: What is Proton Mail: encrypted email, plans and who needs it
description: What Proton Mail is, free and business plans, custom domains and the limit of encryption when you write to Gmail users. Compared with Gmail, Outlook and Yandex Mail.
date: 2026-12-13
slug: proton-mail-for-business
type: article
tags: Proton Mail, encrypted email, business email, security, Gmail
key: proton-mail-biznes-uchun
rubric: biznes
---

Proton Mail is an encrypted email service from Proton, a Swiss company: incoming messages are stored with zero-access encryption, which means Proton itself cannot read them. Not every business needs it, but for lawyers, finance teams and anyone handling medical data it is a serious option. Below: plans, the limits of the encryption and who it suits.

## What Proton Mail is and what makes it different

In an ordinary email service the provider stores messages in a way it can technically open. According to [Proton's official explanation](https://proton.me/support/proton-mail-encryption-explained), inbox messages are stored with zero-access encryption so Proton cannot read them, and message bodies and attachments are end-to-end encrypted.

An important limit: **the subject line is not end-to-end encrypted**, because it sits in the header. The official page itself suggests using generic subjects. Write "Document" instead of "Contract no. 12, Karimov".

## Proton Mail: create an account and log in

Sign-up is on proton.me. Go only to the official address: searches for "protonmail login" and "protonmail sign in" can surface fake sites. Whether registration and payment work from Uzbekistan cannot be promised: test a free account and the payment step yourself. If you lose the password and have no recovery method, getting messages back is hard — the flip side of encryption.

## Plans: Free, Plus and business (as of December 2026)

From the [official pricing page](https://proton.me/mail/pricing):

| Plan | Price (billed annually) | Storage | Custom domain | Addresses |
|---|---|---|---|---|
| Proton Free | $0 | up to 1 GB* | no | 1 |
| Mail Plus | $3.99/mo ($47.88/yr) | 15 GB | 1 | 10 |
| Proton Unlimited | $9.99/mo ($119.88/yr) | 500 GB | 3 | 15 |
| Mail Essentials (business, per user) | $6.99/mo ($83.88/yr) | 15 GB | not listed | 10 |
| Workspace Standard (business) | $12.99/mo | 1 TB | 15 | not listed |
| Workspace Premium (business) | $19.99/mo | 3 TB | 20 | not listed |

*The price table says "up to 1 GB"; the FAQ says the base is 500 MB and rises to 1 GB after completing the "Get started" checklist. Monthly billing is higher (for example Mail Plus is $4.99). Prices change, so check the page before paying.

That is the "proton mail plus" people search for: it lets you connect one custom domain, so info@company.uz works through Proton.

## Using your own domain

A custom domain needs a paid plan (Free does not include one). When you connect it, MX, SPF and DKIM records are added to DNS. If the domain is managed through [Cloudflare](/en/blog/cloudflare-for-business/), mail records must be unproxied ("DNS only"). Basic concepts are in [what are a domain and hosting](/en/blog/what-are-domain-and-hosting/).

## What happens when you write to a Gmail user

This is the most misunderstood part. Per the official page, messages between Proton users are fully encrypted. A message from Proton to another address (Gmail, Yandex, Outlook) is protected by TLS in transit but is not end-to-end encrypted once delivered: the recipient's provider may be able to access it. For this Proton recommends **password-protected emails**: the recipient opens the message through a link, and you give them the password through another channel (for example by phone).

In short: if all your clients are on Gmail, Proton protects only part of the path — not what already sits on their side. So when comparing with [Gmail](/en/blog/gmail-for-business/) or [Outlook](/en/blog/outlook-for-business/), the main question is who you correspond with.

## Proton Mail vs Gmail, Outlook and Yandex Mail

A comparison by neutral criteria (check each service's features on its official pages):

| Criterion | Proton Mail | Gmail | Outlook | Yandex Mail |
|---|---|---|---|---|
| Can the provider read messages | Per the official page, no (zero-access) | Stored on the provider's side | Stored on the provider's side | Stored on the provider's side |
| Custom domain | On paid plans | Via Google Workspace | Via Microsoft 365 | Via Yandex 360 |
| Team tools (calendar, documents) | Proton ecosystem, narrower | Broader (Workspace) | Broader (Microsoft) | Broader (Yandex 360) |
| Integrations (CRM, mailing) | Limited | Many | Many | Moderate |
| Familiarity | Simple, needs getting used to | Most familiar | Familiar to office users | Familiar to Russian-speaking teams |

"Stored on the provider's side" means access is governed by the service's own rules and security policy; check the exact terms in each official document. More on Yandex and Google in [Yandex 360](/en/blog/yandex-360-for-business/) and [Google Workspace](/en/blog/google-workspace-for-business/).

## Who needs Proton and who does not

| Who | Needed | Reason |
|---|---|---|
| Lawyer, legal adviser | Yes, consider it | Client confidentiality in email |
| Finance, accounting | Yes, consider it | Reports, bank data |
| Clinic, medical data | Yes, with extra rules | Patient data; check local requirements |
| Shop, restaurant, SMM team | Usually no | Work runs on CRM, Telegram, integrations |
| Journalist, rights defender | Yes | Source protection |
| 30-person sales department with CRM | Usually no | Integrations matter more |

## Rolling out Proton Mail in a team: 6 steps

1. Decide who handles sensitive data (usually 1–3 people, not the whole company).
2. Choose a paid plan: Mail Plus if one domain is enough, a business plan if each person needs a separate address.
3. Connect the domain: add MX, SPF, DKIM and send test messages before and after (including to Gmail).
4. Store the password and recovery codes in a company password manager — [Bitwarden](/en/blog/bitwarden-for-business/) or [1Password](/en/blog/1password-for-business/) fit.
5. Write a rule for documents to clients: password-protected email, password via another channel, generic subject line.
6. After a month, review: how many messages went through the protected channel and whether it slows people down.

## Proton Mail UK and pages for other countries

A search for "proton mail uk" often means looking for one's own country page. The service is the same, but prices and payment methods may differ by region; check cost only on the official proton.me page with your region selected. In some regions the service or payment may not work — check the official help.

## From Level Marketing's experience: order first, encrypted mail second

We are a marketing agency in Tashkent: 3 years, 25+ specialists, 200+ projects and more than $700,000 of managed ad budgets. We have worked with 5+ clients in legal, accounting and business services, plus lawyers, doctors and experts building a personal brand — examples are on the [personal brand cases](/en/blog/case-personal-brand/) page. In medicine we have 15+ projects.

What these niches share: client data lives in emails and chats after the ad. Across our ad accounts the average lead cost is $0.49 in medicine and $1.59 in education: a lead is cheap, but each one carries personal data (name, phone, sometimes a diagnosis) into your system. A practical rule: before buying encrypted mail, decide where data actually lands — lead form, CRM, Telegram group, mailbox. The weakest spot is often not email but a shared password or a Telegram group every employee can see.

Second rule: moving to secure email takes getting used to, so roll it out not to everyone but to people who handle sensitive documents. Replying to a lead within 30 minutes is our standard; your mailbox should not slow a fast reply. Use the encrypted address as a separate channel for contracts and medical documents.

To review email, lead form and response speed together, [leave a request for a free audit](/en/request/).

## Does Proton Mail have AI?

The official pricing page does not list AI features for this article, so none are described here; check proton.me for the current list. When using ChatGPT, Claude or Gemini next to your mail, the main rule is not to paste sensitive messages — or to replace names, amounts and addresses first.

Sample prompt without data: "Write a polite 5-sentence email to a client about moving the payment deadline. Name [NAME], amount [AMOUNT], new date [DATE]." Fill in the brackets yourself.

## Illustrative example: a 5-person law firm

Illustrative example: a 5-person law firm picks Mail Essentials. Official price: $6.99 × 5 people = $34.95 a month, or $419.40 a year billed annually. Half the clients use Gmail, half use corporate mail. Rule: contracts and documents go to clients as password-protected emails, the password is passed by phone or Telegram, and the subject never names the client (only "Document no. …"). The firm spends about $419 a year on mail, and sensitive documents are protected both in transit and in storage. Prices come from the official page; check the exchange rate and payment method yourself.

## Questions and answers

### Is Proton Mail free?

Yes, there is a Free plan: the official page lists up to 1 GB and 1 address, no custom domain. Paid plans start with Mail Plus ($3.99/mo billed annually), December 2026.

### Is a message to a Gmail address encrypted?

It is delivered over TLS; for end-to-end protection use a password-protected email.

### Can I use my own domain?

Yes, on paid plans: Mail Plus includes 1 domain, Unlimited 3.

### What if I forget my password?

Because of the encryption the provider cannot open messages for you, so set up recovery during registration. More in [business account security](/en/blog/business-account-security/).

## Conclusion

Proton Mail makes sense for a small team handling sensitive data, but encryption is complete only between Proton users. For ordinary retail or SMM work, a mailbox with more integrations may be more practical. Which fits you can be worked out in Level Marketing's free audit.

## More on this topic

- [Gmail for business: own-domain email and a 5-person team setup](/en/blog/gmail-for-business/)
- [What is Outlook: business email on your domain and setup list](/en/blog/outlook-for-business/)
- [Business account security: protecting Instagram and Telegram](/en/blog/business-account-security/)
