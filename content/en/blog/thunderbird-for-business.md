---
title: What is Thunderbird: free email app, setup and backup
description: What Thunderbird is, its price, IMAP vs POP, how to connect info@company.uz, filters, reply templates and a profile backup checklist for small teams.
date: 2026-12-13
slug: thunderbird-for-business
type: article
tags: thunderbird, email client, business email, imap, free software
key: thunderbird-biznes-uchun
rubric: biznes
---

Thunderbird is a free, open-source email app made by Mozilla's MZLA team. It gathers several mailboxes (Gmail, Yandex, Outlook, your own-domain address such as info@company.uz) into one window, along with a calendar and contacts. Your messages stay on your email provider's server; Thunderbird is only the window you read and write in.

## What Thunderbird is and who makes it

The official site (thunderbird.net) describes it as a free, open-source email client: email, calendars and contacts in one app, a unified inbox or separate accounts, tags, filters and add-ons. The site calls it "free forever", funded by user donations, with no advertising in the inbox and no collection of personal data ([thunderbird.net](https://www.thunderbird.net/en-US/)).

One distinction matters. Gmail or Outlook.com is an email **service** (server plus window). Thunderbird is only a **program**: your provider stores the mail and the program connects to it. So you need a mailbox first. We cover the main services separately: [Gmail for business: own-domain email and a 5-person team setup](/en/blog/gmail-for-business/) and [What is Outlook: business email on your domain and setup list](/en/blog/outlook-for-business/).

## Thunderbird download: which devices it runs on

The official download page offers Windows (64-bit and 32-bit, plus an MSI), macOS and Linux, with older builds listed for Windows 7/8.1. On Android, Thunderbird Mobile is distributed through Google Play and F-Droid. The homepage does not mention an iPhone app, so check the official news for iOS.

Download only from thunderbird.net. Searches such as "thunderbird download" often surface third-party sites that bundle extra software with the installer. For the interface language, pick it from the list on the download page. Check there whether Uzbek is offered; if not, the interface will be in Russian or English.

## IMAP vs POP in plain words

Two terms appear when you connect a mailbox:

- **IMAP**: mail stays on the server and the program shows a mirror. Read a message on your phone and it is read on your computer too; folders are the same everywhere.
- **POP**: the program downloads mail to your computer (usually removing it from the server). If the computer fails, messages can be lost.

Rule: for any business where people open mail from several devices, choose IMAP. POP only makes sense when server space is tight and you separately back up the downloaded mail.

| Criterion | IMAP | POP |
|---|---|---|
| Where mail is kept | On the server; the app shows a copy | Mostly on the computer |
| Phone + computer | Same state | Each has its own |
| If the computer dies | Mail stays on the server | Risk of loss |
| Server space | Uses more | Uses less |

## Connect info@company.uz to Thunderbird: step by step

The order is the same for Gmail, Yandex or hosting mail. Take server names and ports from your provider's help page.

1. Open Thunderbird, start adding a new account and enter your name, full address (info@company.uz) and password.
2. Usually the program finds the settings itself. If not, choose manual setup: the IMAP server name, port and encryption type (normally SSL/TLS) are listed by your provider.
3. Gmail, Microsoft and Yahoo sign in through OAuth2: a browser window opens, you sign in and grant access. Mozilla's help page recommends IMAP for Microsoft 365 (outlook.office365.com, port 993, SSL/TLS) with OAuth2, and Thunderbird 145 and newer adds native Exchange support ([Mozilla support](https://support.mozilla.org/en-US/kb/thunderbird-and-hotmail)).
4. Outgoing mail (SMTP) uses the same login. Send a test message to yourself and reply to it.
5. Create a separate account for each employee. Do not post a shared password in a Telegram group; see [What is KeePass: free password manager, KeePassXC for teams](/en/blog/keepass-for-business/).
6. Turn on two-step verification: password-reset emails for your other services arrive in this mailbox.

## Filters, tags and reply templates

Under "Tools → Message Filters" you create rules such as "subject contains *price*: move to Sales, red tag". Rules handle the routine and you see only what matters.

For repeated answers, save a message as a template: it sits in the Templates folder, you open it and change the client's name. A copyable example:

> Hello [Name]! Thank you for your enquiry. The price list is attached. Tell us which quantity suits you and we will send a quote today. Kind regards, [Company], [phone].

A template speeds you up, but change two or three words for each client so it does not read like a mass mailing.

## Does Thunderbird have AI

The official homepage lists no AI features inside the program; it only states that Thunderbird does not train AI on your private conversations. So we do not promise a built-in assistant that writes for you. An external AI (ChatGPT, Claude, Gemini) works alongside: copy the text of the email (without the client's personal data), ask for a draft reply and edit it yourself. Example prompt:

> Write a polite 4-sentence reply in English to the customer email below. I will add the price myself. Email: [text without name or phone].

Do not send contract sums, passport or card details to an external AI.

## From Level Marketing's experience: how fast you answer an enquiry

We are a marketing agency in Tashkent: three years in business, more than 200 projects, and over $700,000 of Meta ad budgets managed. Email software is not visible in ads directly, but it affects speed, and a customer who arrives from an ad does not like to wait. Our own rule is a reply to a lead within 30 minutes.

Across our ad accounts, the average cost of a lead depends on the niche:

| Niche | Average cost per lead |
|---|---|
| Education | $1.59 |
| Clinics and medicine | $0.49 |
| B2B and production | $1.89 |
| Real estate | $2.02 |

These are averages for lead-form ads, not sales. The practical conclusion: in a niche where a lead costs $1.5 to 2, every enquiry is money. In B2B the buyer often writes by email first, so route the website form notification with a filter into a separate "New enquiries" folder with a tag, and have someone open it within 30 minutes.

We present each client's monthly report in person at their office: a meeting instead of a long email. The same habit works in your inbox: a short reply and an invitation to talk. If ads bring enquiries and the reply is late, the budget is wasted. For a free audit, [leave a request](/en/request/) and we will look at the chain from ad to answer together. Lead basics: [What is a lead? Enquiries, qualified leads and lead generation](/en/blog/what-is-a-lead/).

## Profile backup: 5 steps

With IMAP the mail stays on the server, but filters, templates, calendar and account settings live in the **profile folder**. Change computers or lose the disk and they are gone.

1. In Thunderbird open "Help → Troubleshooting Information" and find the profile folder.
2. Close the program.
3. Copy the whole folder to another drive or cloud storage.
4. Repeat monthly (put a reminder in your calendar).
5. On a new computer install Thunderbird, restore the profile and check the accounts.

With POP the messages are in this folder too, so the backup is mandatory.

## Thundermail and Thunderbird Pro: what changed

According to Mozilla's official blog, the name "Thunderbird Pro" has been replaced by Thundermail: an email service from Thunderbird, with Appointment (a link to pick a meeting time) and Send (file sharing) alongside. The April 2026 update says the team is focusing on Thundermail first, gives no release date for Appointment or Send, says the price is still being adjusted and points to tb.pro for current pricing ([blog.thunderbird.net](https://blog.thunderbird.net/2026/04/thunderbird-pro-april-2026-update/)). Do not build business processes on these services until they ship; keep working with your current mail and check tb.pro from time to time.

## Thunderbird, Outlook and Gmail web: a neutral comparison

| Criterion | Thunderbird | Outlook | Gmail (web) |
|---|---|---|---|
| Price | Free | A free version exists; company mail comes with Microsoft 365 | Free; own domain needs Google Workspace |
| Mail server | None, your provider's | Microsoft | Google |
| Several mailboxes in one window | Yes | Yes | Yes, by linking |
| Open source | Yes | No | No |
| Admin panel for a team | No | In Microsoft 365 | In Workspace |

Takeaway: if you need a panel to add and remove staff, [Google Workspace pricing: plans, 8-user cost and admin basics](/en/blog/google-workspace-for-business/) or Microsoft 365 is more sensible. Thunderbird suits those who want a comfortable window onto their provider's mail, without an admin panel.

## Privacy and security

- Download only from the official site and keep the program updated.
- Put a password on the computer: the profile holds mail and saved sign-ins.
- Do not open attachments from unknown senders; check a link before you click.
- When an employee leaves, close their account in the provider's panel and hand the correspondence to a manager.

## Who Thunderbird is for

A fit: several mailboxes, a wish for a free open-source program, a team of 1 to 5 people on computers. Not a fit: if you need central administration, company-wide search and enforced policies (Workspace or Microsoft 365 is easier then). If you plan to email your customer base, start with [Email marketing: who needs it in Uzbekistan and how to start](/en/blog/email-marketing-basics/).

Bottom line: Thunderbird is an inexpensive (free) way to bring order to your mail, but it does not create a fast-reply routine for ad enquiries by itself. If your ads bring enquiries and you want to check your reply chain, ask Level Marketing for a free audit.

## Questions and answers

### Is Thunderbird free?

Yes. The official site calls it free and the project runs on donations. Only the Thundermail service has been announced as paid, and it is separate.

### Can I use Thunderbird without an email provider?

No. The program connects to a mailbox but does not provide one. You get a mailbox from a hosting company, Gmail, Yandex or Microsoft.

### Can messages disappear from Thunderbird?

With IMAP the mail is on the server. With POP it is mostly on the computer, so a profile backup is essential.

### Is there Thunderbird for phones?

For Android the app is listed on the official page (Google Play, F-Droid). For iPhone the site does not currently list an app.

## More on this topic

- [Gmail for business: own-domain email and a 5-person team setup](/en/blog/gmail-for-business/)
- [What is Outlook: business email on your domain and setup list](/en/blog/outlook-for-business/)
- [Google Workspace pricing: plans, 8-user cost and admin basics](/en/blog/google-workspace-for-business/)
