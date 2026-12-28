---
title: RustDesk download: is it safe, prices and scam protection
description: What RustDesk is, where to download it officially, connecting by ID and one-time password, self-hosting and Pro prices, 3 business uses, scam safety and a table vs AnyDesk.
date: 2026-12-13
slug: rustdesk-for-business
type: article
tags: RustDesk, remote desktop, security, fraud, IT support
key: rustdesk-biznes-uchun
rubric: biznes
---

RustDesk is open-source software for viewing and remotely controlling the screen of another computer or phone. The client is free, and you can run your own server if you want to. The program itself is not the danger: the danger starts when someone on the phone asks you to install it and read out a code. Never give access to a "bank employee" or "support agent".

## What RustDesk is and what it is for

RustDesk is a remote desktop program written in Rust; the official GitHub page describes it as an alternative to TeamViewer and lists the AGPL-3.0 licence. It works on two sides: on the controlled computer (which shows an ID and password) and on the controlling side (which types in the ID). File transfer and screen viewing are included.

Three things matter for a business:

- the client is free, so a small team's starting cost is close to zero;
- you can run the ID server and relay yourself instead of depending on someone else's server;
- there are versions for Windows, Linux, macOS, Android and iOS (according to the official GitHub page).

The official pages list no AI features: RustDesk is not an AI product. If you need AI (for example ChatGPT or Claude to work through a technical problem), use it separately and hide passwords and personal data on any screenshot before sending it.

## RustDesk download: official sources only

Searches such as "rustdesk download", "rustdesk download free", "rustdesk for pc" and "rustdesk android" can surface fake sites. Take the program only from official places:

- the download page at rustdesk.com;
- the official GitHub repository (github.com/rustdesk/rustdesk, Releases section);
- for Android, F-Droid, which GitHub links to; for Linux, Flathub.

Do not download from a link sent on Telegram, in an email or by a "helper". After downloading, check again that the address bar said rustdesk.com or github.com. On the download page pick the version for your device (Windows, Mac, Android, iPhone); for iOS find the official page in the app store and check the developer name.

## RustDesk on Android and phones

The official GitHub page lists mobile versions (Android and iOS). From a phone you can connect to a computer, see its screen and control it: handy when you need one file from an office PC. A phone must be protected as well as a computer: a screen lock, installing only from official sources and never "lend me your phone for a minute". If a phone is lost, change the permanent passwords of the computers linked to it straight away.

## How RustDesk connects: ID and one-time password

RustDesk opens on the controlled computer and shows an ID and a password. The controlling side types in the ID, the computer's owner approves the request or gives the password, and the connection starts. The order is:

1. The owner opens RustDesk and sees the ID.
2. The helper types in the ID.
3. The owner approves the request only if it was agreed in advance with that helper.
4. After the work the owner ends the session and changes the password.

The main rule: give the ID and password only to someone you know and whom you called yourself, not to someone who wrote to you saying "I will send it, you confirm".

For permanent (unattended) access you can set a permanent password, which is convenient for reaching an office PC from home. It must be long and two-factor protection should be on; the Pro plan list mentions 2FA, and whether the free client has it you should check in your own version.

## Scams: when someone asks you to install it over the phone

The most common scheme: a "bank employee" or "tax officer" calls, talks of a "threat to your account" and asks you to install a remote access program and read out the ID and code. Once connected, the scammer sees your screen, reads SMS codes and moves money through your banking app.

Rules:

- never install any program because of a phone call and never give anyone an ID, password or SMS code; it does not matter whether the program is called RustDesk, AnyDesk or something else;
- a bank or a government body never asks for such a connection;
- if in doubt, end the call and phone the bank's official number yourself;
- if you have already connected, close the program at once, switch off the internet, change passwords from another device and tell the bank.

Put this rule for staff in writing. The article on AnyDesk is useful too: [AnyDesk explained: safe setup for business and fraud warning](/en/blog/anydesk-for-business/); the rule is the same for any remote access program.

## RustDesk self-hosting: do you need it

The official self-hosting documentation names two components: hbbs (the ID and signalling server) and hbbr (the relay server). In the open-source OSS edition they are free; for a business that wants central management there is a Pro server (web console, API, 2FA, device and access management, OIDC, LDAP).

A rule for a small business: with 1–5 devices the ordinary free client is enough. A server of your own makes sense with 10 or more devices, or when connection data must not leave your control. Opening ports and applying updates are your job, so do not set up your own server without an IT specialist.

## RustDesk pricing (as of December 2026)

Take prices only from [rustdesk.com/pricing](https://rustdesk.com/pricing/); they change.

| Plan | Price (billed annually) | Main contents |
|---|---|---|
| Free | $0 | open source, community support |
| Individual | $11.88 / month | 1 user, 20 devices, 2FA, web console, audit log |
| Basic | $23.88 / month | 10 users, 100 devices, OIDC, LDAP |
| Customized | $23.88 / month + extras | you choose the number of users and devices |

The page says the paid plans are Pro licences for self-hosting and that payment is annual only. Calculation (illustrative example): Individual is $11.88 × 12 = $142.56 a year, Basic $23.88 × 12 = $286.56. For 5 cash-desk computers a paid plan is usually unnecessary.

## 3 business uses

**1. An accountant helps from home.** When there is a problem in 1C, the accountant connects to the office PC. Order of work: connect only after the manager or the PC's owner approves; agreed working time; end the session when finished. On 1C: [1C in Uzbekistan: what it is, configurations, cloud and CRM link](/en/blog/1c-for-business/).

**2. IT support for 5 shop cash-desk computers.** Install RustDesk on each till, give each its own long permanent password and keep them in a password manager: [What is KeePass: free password manager, KeePassXC for teams](/en/blog/keepass-for-business/). The IT specialist connects only on request and logs every connection.

**3. Access to the office PC from home.** A permanent password, strong second protection and the office computer's night sleep switched off. Rules for working from home: [Remote team rules: hours, response times and control](/en/blog/remote-team-rules/).

## From Level Marketing's experience: who controls remote access

Level Marketing is an agency in Tashkent, three years old, with more than 25 specialists (targeting, SMM, video, analytics), more than 200 projects and more than $700,000 of ad budgets in Meta accounts. Access to client accounts and ad cabinets is the most sensitive part of marketing, so here is our view on remote access.

First rule: tie access to a task. A specialist gets only what the task needs, and access closes when it is done. Our work follows 6 steps (brief, strategy, content, launch, optimisation, report), and at each step it is clear who answers for what: the same order suits access rights.

Second rule: set a response time. We answer a lead within 30 minutes; for an internal IT request set your own time too (for example, connect within 30 minutes if a till is down), otherwise staff start looking for "quick" workarounds, including third-party programs.

Third rule: keep results visible. We present the monthly report to the client in person at their office; inside your company the list of remote connections should also pass the manager's eyes once a month.

Fourth, about bonuses: our specialists' bonus depends on the client renewing, so account security is in their own interest. More on protection: [Business account security: protecting Instagram and Telegram](/en/blog/business-account-security/).

For a free review of access and marketing in your business, [leave a request](/en/request/).

## RustDesk, AnyDesk, TeamViewer and Chrome Remote Desktop: a comparison

| Criterion | RustDesk | AnyDesk | TeamViewer | Chrome Remote Desktop |
|---|---|---|---|---|
| Code | open (AGPL-3.0) | closed | closed | closed |
| Own server | yes (OSS and Pro) | check the official pages | check the official pages | no (through a Google account) |
| Free client | yes | for personal use | for personal use | yes |
| Account needed | can connect by ID and password | by ID | by ID | Google account |
| Business control | in Pro plans | in paid plans | in paid plans | limited |

Check the rows against the official pages: terms change. More detail: [AnyDesk](/en/blog/anydesk-for-business/), [TeamViewer](/en/blog/teamviewer-for-business/) and [Chrome Remote Desktop](/en/blog/chrome-remote-desktop-for-business/).

## Who RustDesk is for

RustDesk suits a small company that wants to keep data in its own hands and has an IT specialist, and a team of 1–5 computers for which the free client is enough. It suits less a business that is not ready to configure things itself and needs ready support and a contract: in that case choose a paid solution or outsourced IT.

## Questions and answers

### Is RustDesk free?

On the official pricing page the Free plan is listed at $0: it is open source. The paid Pro plans are sold with annual billing; check the current price at rustdesk.com/pricing.

### Where do I download RustDesk?

Only from rustdesk.com or the Releases section of the official GitHub repository. For Android GitHub points to F-Droid.

### Is RustDesk safe?

The program itself is a legitimate tool, and safety depends on your rules: do not give the ID and password to outsiders, make the permanent password long, and close the program when it is not needed.

### What if a "bank" on the phone asks me to install RustDesk?

End the call and install nothing. A bank or a government body does not ask for such a connection. Call the bank's official number yourself.

## Conclusion

RustDesk is a free and flexible remote connection tool for a small business, but it is useful only with clear rules. To review processes and access rights together, you can ask Level Marketing for a free audit.

## More on this topic

- [AnyDesk explained: safe setup for business and fraud warning](/en/blog/anydesk-for-business/)
- [TeamViewer for business: free use, QuickSupport and safety](/en/blog/teamviewer-for-business/)
- [Remote team rules: hours, response times and control](/en/blog/remote-team-rules/)
