---
title: What is KeePass: free password manager, KeePassXC for teams
description: What KeePass and KeePassXC are, how the .kdbx database works, key files, sharing one database in a small team and mobile apps. Entry structure for a marketing team.
date: 2026-12-13
slug: keepass-for-business
type: article
tags: KeePass, KeePassXC, password manager, security, kdbx
key: keepass-biznes-uchun
rubric: biznes
---

KeePass is a free, open-source password manager: all passwords sit in one encrypted file (a .kdbx database) on your own computer, not on any company's server. Today many people use the KeePassXC program. Below: how it works, how to use it in a small team and when to move to a cloud manager.

## KeePass vs KeePassXC: what is the difference

KeePass is the original project; KeePassXC is a modern program developed by a separate team. The short answer to "keepass vs keepassxc": both open the same .kdbx databases, but KeePassXC looks and works the same on Windows, macOS and Linux, while KeePass was historically built for Windows and reaches other systems through separate ports. Check this on each project's official site.

According to the [official KeePassXC site](https://keepassxc.org/), it is open source (GPLv3), passwords live in an encrypted local file and no data is kept on remote servers. The site's release notes mention: in 2.7.12 an Auto-Type placeholder for TOTP (one-time codes) and a browser access confirmation dialog; in 2.8.0 quick unlock on macOS and Linux. The product keeps being updated, so check the current version before downloading.

## KeePass download: official source only

A password manager is the most sensitive program you install. Download only from the project's official site: searches for "keepass download" can show ads or fake sites. A copy from anywhere else can hand your passwords to criminals.

## How the .kdbx database works

The database is one file, for example company.kdbx. It holds groups, entries (site, login, password, note, URL) and attached files, all encrypted with a key you set when creating it. The key can have several parts:

- **Master password** — a long phrase you remember.
- **Key file** — a separate file (for example on a USB stick); without it the database does not open.
- **Hardware key** (for example YubiKey) — the KeePassXC guide has a section on a YubiKey backup; check exact settings in the official guide.

A simple good rule: master password + key file, with the key file stored **separately** from the database. If the database sits in a cloud folder, do not put the key file there.

## KeePass in a team: a shared database

KeePass is not a cloud service. The usual team route is to put the database in a shared folder (Google Drive, Yandex Disk, an office server). It works, with limits:

| Feature | KeePass/KeePassXC | Cloud manager (Bitwarden, 1Password) |
|---|---|---|
| Price | Free | Paid team plans |
| Where the data is | Your file | Provider's server (encrypted) |
| Per-person rights | No: one key for everyone | Yes: by folder and group |
| When someone leaves | Change passwords and renew the key | You switch off their access |
| Simultaneous editing | Conflicts possible; the KeePassXC guide has a section on merging databases | Automatic |
| Who viewed what | Not recorded | Often an audit log (depends on plan) |

Conclusion: a team of 2–4 people whose passwords rarely change can use KeePass. More than 5 people or frequent staff changes — a cloud manager is more convenient. Compare in the articles on [Bitwarden](/en/blog/bitwarden-for-business/) and [1Password](/en/blog/1password-for-business/).

## KeePassDX, Keepass2Android and your phone

KeePassXC is a computer program. For phones there are third-party apps that open .kdbx files: on Android, for example, KeePassDX and Keepass2Android. They are not made by the KeePass project or the KeePassXC team but by independent developers, so install them only from the official store page and check the developer name and update date. For "keepassxc android": the KeePassXC site lists only Windows, macOS and Linux. iPhone also has separate apps; the same rule applies. For "keepass for mac", KeePassXC is the officially supported option on macOS.

## Your first database: 7 steps

1. Install KeePassXC from the official site and create a database (for example company.kdbx).
2. For the master password use a long phrase (4–5 words) never used anywhere else. Writing it on paper and putting it in a safe is a fine backup.
3. Create a key file and store it apart from the database (USB stick or another device).
4. Create groups as in the table below and enter old passwords one by one.
5. Once a week, copy the database to another place.
6. Enable browser integration only in the browser you actually use (the official guide has a section on it) and keep the access confirmation on.
7. Give each employee a one-page rule sheet: who opens the database, where it lives, who to tell if it is lost.

## Entry structure for a marketing team (example)

Order inside the manager is half the value. Groups might look like this:

| Group | What is inside | Who has access |
|---|---|---|
| 01 Ad accounts | Meta Business, Google Ads, TikTok Ads | Lead manager + targeting specialist |
| 02 Domain and hosting | Registrar, hosting, DNS, SSL | Owner, technical specialist |
| 03 Social networks | Instagram, Telegram, YouTube | SMM manager |
| 04 Bank and payments | Bank portal, payment systems | Owner only (separate database) |
| 05 Services | CRM, email, Canva, other | Team |

Important: create a separate .kdbx for "Bank and payments" and keep it out of the shared folder. One key for everyone means rights cannot be split inside one database, so rights are split between databases. Each entry should carry a title, login, URL and a note "owner, last changed". For domain and hosting basics see [what are a domain and hosting](/en/blog/what-are-domain-and-hosting/).

## TOTP and KeePassXC

The official KeePassXC site says an Auto-Type placeholder for TOTP was added, so a one-time code can sit in the same entry as the password. Convenient, but risky: if password and second factor are in one place, both protections vanish when the database is open. For the most important accounts (bank, ad account, domain) keep the second factor separate.

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Short master password, or one used elsewhere | One leak opens everything | A long phrase only for this database |
| Key file next to the database | The key file protects nothing | Store separately |
| Two people edit at once | Two versions of the database appear | Edit in turns or use merging |
| No backup | File lost, everything lost | Weekly copy elsewhere |
| Database on an employee's personal computer | Employee leaves, the database leaves | Company copy and a named owner |

## From Level Marketing's experience: ad account access belongs to the company

Level Marketing is a marketing agency in Tashkent: 3 years, 25+ specialists (targeting, SMM, video, analytics), more than 200 projects and over $700,000 of ad budgets managed in Meta ad accounts. In this kind of work a password manager is not a convenience but a discipline: several people enter one account and you need to know who holds which access.

Average lead cost across our ad accounts: electronics and tools stores $0.39, medicine $0.49, education $1.59, furniture and interior $4.39. These are Meta lead-form ad numbers, not sales. Losing access to an ad account means losing ad history, audiences and reports. A practical rule: the account owner should be the company, not an employee; in the password manager write down the owner and a backup person.

Second rule — staff changes: write in advance the list of which accesses to cut and which passwords to change. In our agency specialists' bonus depends on the client renewing, so continuity is everyone's interest; the same logic applies to your team. If passwords live only in one person's head or personal database, one day the ads will stop.

Third rule — an access map. The bigger the ad budget, the more places hold logins: ad account, page, Instagram, domain, CRM. In our six-step process (brief, strategy, content, launch, optimisation, report) different people need different access at each step. For you one page is enough: which service, who owns it, who is the backup, where the password is stored. Let this map match the groups inside the password manager.

To review accounts, access and the state of your ads together, [leave a request for a free audit](/en/request/).

## Does KeePass have AI?

KeePass and KeePassXC have no AI features (the official site does not mention any). AI does not replace a password manager; it can help draft checklists, but never paste passwords into an AI chat.

Sample prompt without passwords: "Draft the groups of a password manager for a 5-person marketing team: ad accounts, domain, social networks, bank. For each group say who has access and how often to rotate passwords, as a table." Adapt the answer to your team.

## Illustrative example: what to change when someone leaves

Illustrative example: a team of 5, a shared company.kdbx in a cloud folder, master password known to all. The SMM manager quits. Replacement list: 1) master password and key file (1 minute, but the new ones must be handed to everyone); 2) passwords in the 12 entries he used (about 3 minutes each = about 36 minutes); 3) two-factor codes; 4) folder permissions. Total about 1 working hour. In a cloud manager removing the employee is one action, but shared passwords there also need manual rotation.

## Questions and answers

### Is KeePass free?

Yes, the official KeePassXC site presents it as open-source software (GPLv3). No paid subscription is required.

### Is there KeePassXC for Android?

The KeePassXC site lists Windows, macOS and Linux. For Android there are third-party apps (KeePassDX, Keepass2Android).

### What if I lose the master password?

The database is encrypted and the data is in your file: if the master password or key file is lost, there is no provider to recover it. Keep a copy of the key somewhere safe.

### Is KeePass enough for a team?

For 2–4 people, yes. With more people or frequent staff changes, look at a cloud manager with rights and an audit log. General rules are in [business account security](/en/blog/business-account-security/).

## Conclusion

KeePass is free and dependable for a small team, but discipline is on you: store the key file apart, separate the bank database, rotate passwords when someone leaves. When the team grows, move to a cloud manager. Your current access routine can be reviewed in Level Marketing's free audit.

## More on this topic

- [What is 1Password: team password manager, pricing and access](/en/blog/1password-for-business/)
- [What is Bitwarden: a team password manager, pricing and rules](/en/blog/bitwarden-for-business/)
- [Business account security: protecting Instagram and Telegram](/en/blog/business-account-security/)
