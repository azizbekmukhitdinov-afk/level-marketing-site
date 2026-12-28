---
title: Mail.ru email for business: free box vs mail on your domain
description: Is Mail.ru email suitable for business in Uzbekistan: the free box, domain mail in VK WorkSpace, app passwords, SPF/DKIM and a neutral table vs Gmail and Yandex 360.
date: 2026-12-13
slug: mail-ru-for-business
type: article
tags: mail.ru, business email, VK WorkSpace, SPF DKIM, domain email
key: mail-ru-biznes-uchun
rubric: biznes
---

Mail.ru is an email service of the Russian company VK: an ordinary free mailbox (name@mail.ru) and a separate business product, mail on your own domain inside VK WorkSpace. The free box is enough for personal letters, but messages to clients are more trustworthy from an address like name@yourcompany.uz. Below: how the two differ, how to set them up and how to choose.

## Is free Mail.ru email suitable for business

A free box works for a sole proprietor or a brand-new team: sign-up is quick and costs nothing. The problem is elsewhere: the address belongs to a person, not to the company. When an employee leaves, the supplier correspondence, invoices and approvals stay in a personal box.

Three risks of a free box in business:

- the address does not show your brand, and some clients and suppliers take it less seriously;
- you cannot manage access across a team: who reads what, who has left;
- if ad accounts, a bank and tax services are registered on that box, recovering access after losing it is harder.

The rule is simple: anything sent on behalf of the company and used to register services should sit on your own domain. What a domain is and where to get one: [What are a domain and hosting? Costs and checklist](/en/blog/what-are-domain-and-hosting/).

## Mail.ru for business: what VK WorkSpace is

The Mail.ru business product is now called VK WorkSpace: biz.mail.ru redirects to workspace.vk.ru on the official site. The page lists "corporate mail on a domain" separately: the domain is verified with an HTML file, a meta tag or a DNS record, and no website is required ([workspace.vk.ru](https://workspace.vk.ru/)).

Plans on the official page as of December 2026 (in roubles, per user per month):

| Plan | Price | What is included |
|---|---|---|
| Basic | 309 RUB | ad-free mail, 150 GB disk, calls up to 300 participants, document editing |
| Advanced | 499 RUB | 1 TB disk, calls up to 500 participants, built-in AI assistant, SSO, audit log |
| Individual | on request | large companies, from 3 TB, dedicated support |

The official page does not list a free plan; it offers a trial instead: 14 days for 1 RUB. The page does not list supported regions or payment terms from Uzbekistan, so nobody can promise that payment will go through: ask the sales team before ordering. Prices change, so check the site.

## What happened to Mail.ru Agent

People search "mail ru agent" for the messenger, but the service is closed: Mail.ru Agent shut down on 20 August 2024, and VK suggested VK Messenger for personal chats and VK WorkSpace for work ([hi-tech.mail.ru](https://hi-tech.mail.ru/news/113756-messendzher-mailru-agent-oficialno-zavershil-rabotu/)). If your team still kept work chats there, move them to Telegram or another corporate messenger.

## Security: app passwords and phone binding

To connect a mailbox to Outlook, Thunderbird or a phone mail app, you use an app password instead of the main one. According to Mail.ru help, a phone number must be attached to the mailbox to create it ([help.mail.ru](https://help.mail.ru/mail/security/protection/external)).

Steps:

1. In the mailbox open Settings, then All settings, then Security.
2. In the app passwords section click Create.
3. Name the password, for example "manager-phone", so you can later see which program uses it.
4. For an ordinary mail program choose full mail access and copy the password: it cannot be viewed later.

Server settings: IMAP imap.mail.ru (993, SSL/TLS), POP3 pop.mail.ru (995), SMTP smtp.mail.ru (465, SSL/TLS). When an employee leaves, delete their app password: the program is logged out at once.

Do not reuse the main password on other sites; a team password manager helps: [What is 1Password: team password manager, pricing and access](/en/blog/1password-for-business/).

## SPF and DKIM: keeping your emails out of spam

When you send mail from your domain, the receiving server checks that the domain owner really sent it. Three DNS records are involved:

| Record | Purpose | Where the value comes from |
|---|---|---|
| SPF | lists the servers allowed to send mail for your domain | the mail service's setup guide |
| DKIM | adds a digital signature to the message | domain settings in the service |
| DMARC | tells receivers what to do with failing mail | the domain owner adds it |

Do not invent the values: the service shows them in the domain settings and you copy them into the DNS panel. A domain should have only one SPF record: if you add a newsletter service, extend the existing record instead of creating a second. DNS changes take from a few hours to a few days to spread. If you plan mass mailings, first read [Email marketing: who needs it in Uzbekistan and how to start](/en/blog/email-marketing-basics/).

## Mail.ru, Gmail and Yandex 360: a neutral comparison

Set your criteria before comparing prices. The table below holds questions, not verdicts: take the answers from each service's official page.

| Criterion | Mail.ru free box | VK WorkSpace | Google Workspace | Yandex 360 |
|---|---|---|---|---|
| Own domain | no | yes | check | check |
| Free option | yes | not listed on the official page | check | check |
| Admin panel | no | yes | check | check |
| Payment from Uzbekistan | not needed | not listed on the page | check | check |

More on the other options: [Gmail for business: own-domain email and a 5-person team setup](/en/blog/gmail-for-business/), [Google Workspace pricing: plans, 8-user cost and admin basics](/en/blog/google-workspace-for-business/) and [Yandex 360 for business: mail, Disk, Telemost and prices 2026](/en/blog/yandex-360-for-business/). If encryption matters: [What is Proton Mail: encrypted email, plans and who needs it](/en/blog/proton-mail-for-business/).

## From Level Marketing's experience: keeping leads from vanishing into a mailbox

Level Marketing is a marketing agency in Tashkent: 3 years old, 25+ specialists, 200+ projects and more than $700,000 of ad budgets managed. Ads bring leads, and the notification about each one has to reach the right people, so here is practical advice.

First: send lead-form notifications and CRM messages not to one person's private box but to a shared address such as info@ with at least two recipients. A lead should get an answer within 30 minutes, so the message has to reach several people at once. Second: register the ad account, Instagram and the domain on an address at your own domain, not on an employee's personal Mail.ru: when the person leaves, the access leaves with them.

Third: keep working correspondence in the company mailbox. We present the monthly report in person in the client's office. You should keep agreements with contractors in writing, on company addresses, not in private boxes.

| Task | Where it should live |
|---|---|
| Lead notifications | shared address, at least 2 recipients |
| Ad accounts and social networks | domain mail |
| Emails to clients | name@yourcompany.uz |
| Private correspondence | private box |

To check where the leads from your ads actually land, [leave a request for a free audit](/en/request/). On how reply speed affects sales: [Lead response time: how it affects sales](/en/blog/lead-response-time/).

## Illustrative example: cost for a team of 6

The calculation is illustrative and the rate is not real. Say 6 employees on the VK WorkSpace Basic plan: 309 RUB x 6 = 1,854 RUB a month. At an illustrative rate of 1 RUB = 150 soums that is 278,100 soums a month, about 3.3 million soums a year. Add the price of the domain (.uz or .com). Calculate the exact sum at the moment of payment: the rouble rate and the bank's fee change the result.

## AI and Mail.ru: what is confirmed

The official page lists a built-in AI assistant in the VK WorkSpace Advanced plan; AI features are not listed there for the Basic plan or the free mailbox. Next to the mail you can use an external AI (ChatGPT, Claude, Gemini). Example prompt:

> Write a polite, warm reply to this client email. Goal: clarify the price and agree on a call tomorrow. No more than 5 sentences. Email: [text]

Do not paste confidential data into AI: contract amounts, passport details, card numbers; strip the extras before sending.

## Who it suits

- **Free box**: personal correspondence or testing an idea.
- **VK WorkSpace**: a Russian-speaking team with ties to Russia; clarify payment terms in advance.
- **Google Workspace or Yandex 360**: may fit better on other criteria: interface, payment, team habits.

In every case the principle is the same: the address should belong to the company, not to a person.

## Questions and answers

### Does Mail.ru work in Uzbekistan?

The free mailbox usually opens in a browser, but check the current status yourself: the service may face regional restrictions. The VK WorkSpace page does not list regions.

### Can I get mail on my own domain at Mail.ru?

Yes, through VK WorkSpace: you verify the domain and add MX, SPF and DKIM records. The ordinary free box does not offer this.

### What is an app password for?

You enter a separate password in the mail program instead of the main one. If a phone is lost or an employee leaves, you delete only that password and the account stays protected.

### Does Mail.ru Agent still work?

No, the service was closed on 20 August 2024.

## Conclusion

A free Mail.ru box is for personal use; a company needs mail on its own domain. VK WorkSpace is one option, Google Workspace and Yandex 360 are others. To pick a plan and build a setup where leads do not get lost, use Level Marketing's free audit.

## More on this topic

- [Gmail for business: own-domain email and a 5-person team setup](/en/blog/gmail-for-business/)
- [Yandex 360 for business: mail, Disk, Telemost and prices 2026](/en/blog/yandex-360-for-business/)
- [Google Workspace pricing: plans, 8-user cost and admin basics](/en/blog/google-workspace-for-business/)
