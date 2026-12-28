---
title: What is Outlook: business email on your domain and setup list
description: What Outlook is, how free Outlook.com differs from Microsoft 365 Business, how to get info@yourcompany.uz, rules, templates and an SPF/DKIM setup checklist.
date: 2026-12-13
slug: outlook-for-business
type: article
tags: outlook, business email, microsoft 365, custom domain email, calendar
key: outlook-biznes-uchun
rubric: biznes
---

Outlook is Microsoft's email, calendar and contacts app. It comes in two forms: free Outlook.com (a personal address such as name@outlook.com) and Outlook inside Microsoft 365, where mail runs on your own domain (info@company.uz). For a business the real difference is the domain address and central control over staff accounts.

## What Outlook is and its versions

People use the word "Outlook" for three different things.

- **Outlook.com (Outlook mail)** is free web mail. Microsoft's help page says an account without a Microsoft 365 subscription gets 15 GB for email, contacts and calendar items ([source](https://support.microsoft.com/en-us/Outlook/storage-limits-in-outlook-com)).
- **The Outlook app (desktop, phone, web)** is a client that opens mail. It can also connect Gmail, Yahoo, Yandex and other mailboxes, so your mail does not have to sit at Microsoft.
- **Outlook in Microsoft 365 Business** gives a mailbox on your domain, shared calendars, an admin console and the ability to add or disable staff.

There is also a "new Outlook for Windows" next to the classic one. For daily mail, calendar and search the difference is small; check Microsoft's own update page to see which one applies to you.

## Outlook login and sign in: how to get in and not lose access

You sign in through outlook.com or office.com with a Microsoft account. With a business account you enter the work address (name@company.uz) and password; the organisation's admin can require two-step verification.

Practical rules:

1. When an employee leaves, do not delete the mailbox at once. Set up forwarding or hand it to a colleague, otherwise the client correspondence is gone.
2. Do not post passwords in a shared Telegram chat. Each person needs their own account.
3. Turn on two-step verification for everyone. A mailbox is the key to every other service, because password-reset emails arrive there.

## Why info@yourcompany.uz beats a free address

In B2B, the first email is often about a contract or a tender, and the buyer looks at the sender address before opening it. A domain address gives you four things:

- **Trust.** It looks like an organisation and matches the website and business card.
- **Control.** If someone leaves, the admin closes access and the correspondence stays in the company.
- **Deliverability.** With correct SPF and DKIM, mail from your domain is less likely to land in spam (checklist below).
- **Role addresses.** info@, sales@ and hr@ can each feed a shared mailbox.

This applies to your website too: form notifications should land at a company address, not someone's personal inbox. We explain why speed matters for every enquiry in [what is a lead](/en/blog/what-is-a-lead/).

## Outlook pricing: free versus Microsoft 365 Business

Prices are as of December 2026 from Microsoft's US page. They differ by region, currency and tax, so check the page for your country before buying ([Microsoft 365 business email plans](https://www.microsoft.com/en-us/microsoft-365/outlook/outlook-business-email-plans-and-pricing)). The official page does not promise that payment works from Uzbekistan; confirm with Microsoft or an official partner before you commit.

| Option | Price (US page) | Domain email | Fits |
|---|---|---|---|
| Outlook.com | free | no (outlook.com address) | sole trader, first steps |
| Microsoft 365 Business Basic | about $6 per user per month, billed yearly | yes | team of 2–50 |
| Exchange Online Plan 1 | about $4 per user per month | yes, mail only | mail is all you need |

## Three practical uses

### 1. Corporate email on your own domain

This is the main benefit. The domain should be registered to the company and you need access to its DNS. In the admin centre you add the domain, then publish the MX, SPF and DKIM records that Microsoft shows at your registrar. Official guide: [set up DKIM (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-office-365/email-authentication-dkim-configure).

### 2. Shared calendar and client booking

Outlook's calendar shows colleagues' availability and sends invitations. Some Microsoft 365 plans include an online booking page (Bookings); check on the official page whether yours does before buying. If your team works in Google, compare with [Google Calendar for business](/en/blog/google-calendar-for-business/); for video calls see [Microsoft Teams for business](/en/blog/microsoft-teams-for-business/).

### 3. Rules and templates for incoming requests

A rule is an automatic "if the email looks like this, do that". A template is a ready reply. Together they bring order to the inbox.

Illustrative setup:

- Rule 1: subject contains "price" or "price list" goes to a "Price requests" folder with a red category.
- Rule 2: website form notifications (sender forma@company.uz) go to "New leads".
- Template: "Hello! Thank you for your request. We will reply on price and timing within 30 minutes. Best time for a call: [time]."

## From Level Marketing's experience: email and reply speed decide what ads earn

We are a marketing agency in Tashkent: 3 years in business, 25+ specialists, more than 200 projects and over $700,000 of ad budgets managed in Meta accounts. One practical lesson from that: ads bring an enquiry, but the first reply decides whether it is warm or cold. The address that receives enquiries, and the person watching it, matter as much as the ad.

Our rule is to answer a lead within 30 minutes. Mail ties into it directly. If a form notification lands in a shared mailbox and push alerts are on, reply time drops. If it sits in one employee's personal Gmail, the lead is lost the day that person is on leave.

Average cost per lead across our ad accounts (Meta lead-form ads, periods up to November 2026) varies by niche:

| Niche | Average cost per lead |
|---|---|
| Education | $1.59 |
| B2B and production | $1.89 |
| Real estate and construction | $2.02 |
| Furniture and interior | $4.39 |

These are ad numbers, not sales. When a furniture or B2B lead costs $2–4, every unanswered one is money burned. In B2B a call button often beats a form, which leaves the mailbox for formal correspondence. For a B2B example, see our [wholesale power-tools case](/en/blog/case-teh-power-tools/).

We present the monthly report to clients in person at their office. In the same spirit, make it clear in your team who answers which email, so sales do not stall. If you want the path from ad to reply checked, [request a free audit](/en/request/).

## Outlook and Copilot: what is confirmed

According to Microsoft's official pages, Copilot Chat comes at no extra cost for users with an eligible Microsoft 365 subscription and an Entra account, but it is limited on Basic. Full Microsoft 365 Copilot is a paid add-on (the US page lists the business version from $18 per user per month). Drafting emails and summarising long threads inside Outlook belong to that paid Copilot; judge its quality in Uzbek on your own messages. More: [Microsoft Copilot for business](/en/blog/microsoft-copilot-for-business/).

A free workaround is to paste the text into ChatGPT, Claude or Gemini and ask for a shorter version. Privacy rule: never paste emails that contain client phone numbers, contract sums or passwords; swap names and amounts for placeholders.

## Outlook versus Gmail: neutral comparison

| Criterion | Outlook / Microsoft 365 | Google Workspace (Gmail) | Yandex 360 |
|---|---|---|---|
| Domain email | yes, paid plan | yes, paid plan | yes, paid plan |
| Free personal mail | Outlook.com | Gmail | Yandex Mail |
| Office documents | Word, Excel | Docs, Sheets | Yandex Documents |
| Prices | on official page | on official page | on official page |
| Paying from Uzbekistan | check first | check first | check first |

Decision rule: if the team lives in Word, Excel and Teams, take Outlook; if it works in Google documents, take Gmail. Either way, the main thing is mail on your own domain.

## Cost for a team of 5 (illustrative example)

Illustrative example: 5 employees, Business Basic at about $6 a month. Assumed rate: 1 USD = 12,500 soums.

- Per month: 5 × $6 = $30 ≈ 375,000 soums.
- Per year: $360 ≈ 4,500,000 soums.

For comparison, suppose (illustratively) an average B2B order is 8,000,000 soums: one deal lost in a year nearly doubles the annual mail cost. A domain and correct SPF/DKIM improve delivery but do not guarantee it, so watch results on your own emails. How to measure outcomes: [what is conversion rate](/en/blog/what-is-conversion-rate/).

## Setup checklist: SPF, DKIM, DMARC

1. Confirm the domain is registered to the company and you can edit DNS.
2. Add and verify the domain in the Microsoft 365 admin centre.
3. Change the MX record to the one Microsoft gives (save the old records first).
4. Keep one SPF record only; two SPF records count as an error.
5. Enable DKIM and publish its records in DNS.
6. Add DMARC in "none" mode, watch the reports, then tighten it.
7. Turn on two-step verification and send a test to Gmail and Yandex; check the spam folder.

## Questions and answers

### Is Outlook free?

Outlook.com and web mail are free. Mail on your own domain (info@company.uz) needs a paid plan. Prices change on the official page.

### Can I use Outlook with Gmail?

Yes. You can add a Gmail account to the Outlook app so both mailboxes show in one window. For company correspondence, make the domain address the main one.

### Do I have to download Outlook?

No, the web version runs in a browser. The desktop app suits offline work and large files; on Windows it installs from Microsoft's official store or from your Microsoft 365 account.

### What happens to emails when an employee leaves?

The admin can assign the mailbox to another employee or archive it. Save the correspondence before deleting.

## Conclusion

The key Outlook decision is to move mail to your own domain and configure SPF and DKIM: it is the cheapest trust upgrade after a free address. Ads, forms and mail are one chain. To see where yours breaks, use Level Marketing's free audit.

## More on this topic

- [Microsoft Teams explained: free plan, price and work-chat rules](/en/blog/microsoft-teams-for-business/)
- [Google Calendar for business: booking page and team calendars](/en/blog/google-calendar-for-business/)
- [Microsoft Copilot for business: Word, Excel, Outlook and Teams](/en/blog/microsoft-copilot-for-business/)
