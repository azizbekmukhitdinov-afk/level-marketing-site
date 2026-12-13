---
title: Zoho Mail for business: free plan, domain setup, info@company.uz
description: What Zoho Mail is, Forever Free plan terms, paid plan prices, how to connect a domain with MX, SPF and DKIM. Comparison with Google Workspace and Yandex 360.
date: 2026-12-13
slug: zoho-mail-for-business
type: article
tags: Zoho Mail, business email, domain email, SPF DKIM, free email plan
key: zoho-mail-biznes-uchun
rubric: biznes
---

Zoho Mail is a business email service from Zoho: you connect your own domain and create mailboxes such as info@company.uz. The official pricing page, as of December 2026, lists a Forever Free plan: up to 5 users, 5 GB of mail each, one domain. Paid plans start from 1 dollar per user per month.

## What Zoho Mail is and why domain email matters

Zoho Mail is not just a mail app but a mail-server service: you connect a domain, create addresses for staff (info@, sales@, name@), and the service receives and sends the messages. Next to ismoilov1987@gmail.com, info@company.uz looks more credible on a proposal or an invoice.

The reason is simple. A client who gets an offer looks at the sender address first. Domain email shows the company exists, and when an employee leaves, the mailbox stays with the company; a personal Gmail does not.

Language: the official page does not list an Uzbek interface, so test it yourself before rolling it out. Payment by card from Uzbekistan cannot be promised; check on the free plan first.

## Zoho Mail free (Forever Free): terms

Confirmed by the official pricing page:

- free forever, no credit card;
- up to 5 users; from the 6th user everyone must move to a paid plan;
- mail for one domain, 5 GB per user;
- no file storage (no WorkDrive);
- IMAP, POP and ActiveSync are not included, so connecting Outlook or a phone's standard mail app is harder;
- there is a mobile Zoho Mail app, so it is not web-only;
- the Zia AI assistant is not mentioned for the free plan.

Terms change and may depend on region: open zoho.com/mail/zohomail-pricing before registering.

Practical conclusion: for a team of 2–5 the free plan is enough as "business-card" email. If you plan to read mail in Outlook or Apple Mail, the lack of IMAP means you will need a paid plan.

## Zoho Mail prices: paid plans

Prices from the official page (USD per user per month), December 2026:

| Plan | Annual billing | Monthly billing | Mail storage | Extra |
|---|---|---|---|---|
| Mail Lite | 1 / 1.25 dollars (5 / 10 GB) | not offered | 5 or 10 GB | — |
| Mail Premium | 4 | not offered | 50 GB + 50 GB archive | — |
| Workplace Standard | 3 | 4 | 30 GB | 100 GB team storage |
| Workplace Professional | 6 | 7 | 100 GB + 100 GB archive | 1 TB team storage |

The page says prices vary by country and currency and taxes are added separately. Illustrative example: 5 staff on Workplace Standard with annual billing cost 5 × 3 = 15 dollars a month, 180 dollars a year. Take the real sum for your country from the site.

## Connecting a domain to Zoho Mail: MX, SPF, DKIM step by step

Domain email needs a domain; how to choose one and what it costs is in [What are a domain and hosting? Costs and checklist](/en/blog/what-are-domain-and-hosting/). In Zoho the order is:

1. Sign up at zoho.com/mail and enter your domain.
2. Verify ownership: Zoho gives a TXT or CNAME record to add to DNS (in the registrar panel or in Cloudflare).
3. Add the MX records. The admin panel shows the exact values (they can differ by data-centre region); remove the old MX records.
4. SPF: in the domain's TXT record, authorise Zoho's servers. Instructions are in the admin panel; a domain should have only one SPF record, so extend the existing one instead of adding a second.
5. DKIM: generate the key in the panel, add the resulting TXT record to DNS and enable it in Zoho.
6. Add users, sign in to the first mailboxes, send a test message to an outside address and get a reply.

If DNS is managed through [Cloudflare](/en/blog/cloudflare-for-business/), enter the records there. DNS changes can take hours to spread, so change MX outside working hours to avoid mail landing in two places.

## Why info@company.uz beats a personal Gmail

- **Trust.** Your company domain shows on proposals and invoices.
- **Ownership.** If an employee leaves, the address and history stay with the company.
- **Role addresses.** Mail to sales@ and info@ can be seen by several people.
- **Deliverability.** With SPF and DKIM, mail is less likely to land in spam.

It matters for ad leads too: a client trusts a reply that comes from a company-domain address. For what a lead is, see [What is a lead](/en/blog/what-is-a-lead/).

## Example: addresses for a 5-person company

Illustrative example: a training centre in Tashkent, 5 staff, domain markaz.uz. The free plan fits exactly 5 users, so plan ahead.

| Address | Who sees it | Purpose |
|---|---|---|
| info@markaz.uz | director + administrator | general enquiries |
| request@markaz.uz | administrator | website form messages |
| director@markaz.uz | director | contracts, partners |
| accountant@markaz.uz | accountant | invoices, tax correspondence |
| marketing@markaz.uz | marketer | ad accounts, reports |

Important: on the free plan every address counts as a separate user, so opening a sixth mailbox pushes everyone to a paid plan. Check in Zoho's help centre whether role addresses can be aliases or groups instead of users; that would save the limit.

Signature template (the same for everyone):

> First Last, job title
> Company name | markaz.uz
> Phone: +998 XX XXX XX XX | Telegram: @handle
> Address: Tashkent, street, building

When you register ad accounts and services, use the work address too: account ownership then stays with the company.

## From Level Marketing's experience: reply speed and the sender address

Level Marketing is a marketing agency in Tashkent, three years in business, with more than 25 specialists and over 30 brands trusting us. We have managed more than 600,000 dollars of ad budgets in Meta accounts.

A practical conclusion for email follows: when a lead arrives from an ad, the speed of the first reply decides. Our rule is to answer a lead within 30 minutes. Mail follows the same logic: if an enquiry lands in info@ and nobody sees it, the speed is lost. So at least two people should watch one mailbox, with phone notifications on.

Second, our own CRM has an AI assistant that reminds the team about leads with no call. The same principle works for mail: every incoming message needs a status, "answered / waiting" (in Zoho, a label or folder will do).

Third, across our ad accounts (Meta lead-form ads) the average lead cost in education is 1.59 dollars. Losing a paid lead is losing money, so the commercial offer should go out from the company address, short and with a clear price.

| Step | Rule |
|---|---|
| Incoming message | first reply within 30 minutes |
| Watching the mailbox | at least 2 people |
| Reply templates | 3 ready texts (price, time, address) |
| Proposals | only from the company domain |

We can look at your reply speed and enquiries in a free audit: [leave a request with Level Marketing](/en/request/).

## Zoho Mail and Zia: AI features

On the official pricing page, the Zia assistant is listed in Mail Lite, Mail Premium, Workplace Standard and Workplace Professional, and is not mentioned for the free plan. The page does not describe what Zia exactly does (email summaries, reply drafts and so on), so check the features in Zoho's help centre.

An external AI can work alongside. A ready prompt:

> A client wrote: [email text]. I am [company], my service is [service]. Write a polite short reply (5 sentences): answer the question, give a price range marked "illustrative", and suggest a call time as the next step.

Do not send personal data (passport, card, contract numbers) to an AI tool.

## Zoho Mail vs Google Workspace, Yandex 360, Mail.ru: a neutral comparison

| Criterion | Zoho Mail | Google Workspace | Yandex 360 | Mail.ru |
|---|---|---|---|---|
| Free domain email | yes (up to 5 users, official page) | no (paid) | check | check |
| Starting price | 1 dollar/user/month (annual, official) | on the official page | on the official page | on the official page |
| IMAP/POP | not on the free plan | yes | check | check |
| Documents and drive | in Workplace plans | Docs, Drive | Yandex Disk, documents | check |

More: [Google Workspace](/en/blog/google-workspace-for-business/), [Yandex 360](/en/blog/yandex-360-for-business/), [Mail.ru](/en/blog/mail-ru-for-business/), [Gmail](/en/blog/gmail-for-business/), [Outlook](/en/blog/outlook-for-business/). "Check" means the feature changes or is not clearly stated on the official page.

## Privacy and limits

- Mail is stored on foreign servers; check personal-data law requirements for your client base with a lawyer or on lex.uz.
- The free plan has no IMAP/POP and 5 GB per user; send large files by link, not as attachments.
- From the 6th user you must change plan; factor in team growth.
- A DNS mistake can take down the site or mail: keep a copy of the old records.

## Questions and answers

### Is Zoho Mail free?

Yes, there is Forever Free: up to 5 users, 5 GB each, one domain, no IMAP/POP/ActiveSync. Terms change; check the official page.

### Can I use Zoho Mail on the desktop?

The free plan has no IMAP, so connecting Outlook is limited. For paid plans, check connection options in the help centre.

### What is the Zoho Mail admin console?

The panel where you manage the domain, users and security: creating mailboxes, resetting passwords, MX/SPF/DKIM instructions.

### Does Zoho Mail work in Uzbekistan?

The official page carries no separate information for Uzbekistan. Test sign-up and payment yourself first.

## Conclusion: who it suits

For a team of 2–5 that needs free email on its own domain, Zoho Mail is a good start. If you need a standard Outlook or phone connection and document tools, look at a paid plan or another service. Reply speed to leads and your ads can be checked in Level Marketing's free audit.

## More on this topic

- [Gmail for business: own-domain email and a 5-person team setup](/en/blog/gmail-for-business/)
- [Google Workspace pricing: plans, 8-user cost and admin basics](/en/blog/google-workspace-for-business/)
- [What are a domain and hosting? Costs and checklist](/en/blog/what-are-domain-and-hosting/)
