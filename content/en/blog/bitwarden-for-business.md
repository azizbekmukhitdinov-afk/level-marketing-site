---
title: What is Bitwarden: a team password manager, pricing and rules
description: What Bitwarden is, free and Teams plan prices as of December 2026, how to set it up for a team of 5 and an offboarding checklist for when an employee leaves.
date: 2026-12-13
slug: bitwarden-for-business
type: article
tags: Bitwarden, password manager, account security, team, two-step login
key: bitwarden-biznes-uchun
rubric: biznes
---

Bitwarden is a password manager: it keeps passwords in an encrypted vault and shares them with a team safely. Its source code is open, there is a free plan for personal use, and the Teams plan costs $4 per user per month billed annually. For a business the main value is that logins for Instagram, the ad account, the bank and the CRM stop living in a notebook or a Telegram chat.

## What Bitwarden is and who makes it

Bitwarden (bitwarden.com) is a password manager. It creates a long, unique password for each site, encrypts it and fills it in on your browser and phone. You remember only one master password.

The official open-source page says the Bitwarden source code is hosted on GitHub and that outside firms such as Cure53 run security audits ([bitwarden.com/open-source](https://bitwarden.com/open-source/)). If you wish, you can host the server yourself (self-hosting).

An important limit: if you forget the master password, Bitwarden cannot recover it. The official help page states that the company has no way to access or reset it ([bitwarden.com/help/forgot-master-password](https://bitwarden.com/help/forgot-master-password/)). What remains is a hint, emergency access and, on corporate plans, a reset by an administrator.

## Bitwarden pricing: free plan and Teams (December 2026)

Prices come from the official page ([bitwarden.com/pricing](https://bitwarden.com/pricing/)). Check it yourself before buying. The page says nothing about paying with cards issued in Uzbekistan, so payment cannot be promised.

| Plan | Price | What it includes |
|---|---|---|
| Free | $0 | unlimited devices and passwords, sharing with one other user, Bitwarden Send, passkeys, password generator, two-step login |
| Premium | $1.65 a month ($19.80 a year) | built-in authenticator (TOTP), 5 GB attachments, emergency access, vault health reports |
| Families | $3.99 a month, up to 6 users | shared folders, 6 Premium accounts |
| Teams | $4 per user a month, billed annually | central management, secure sharing, event logs, directory sync |
| Enterprise | $6 per user a month, billed annually | everything in Teams, SSO, enterprise policies, self-hosting |

Russian is in the official list of interface languages; Uzbek is not on it ([bitwarden.com/help/localization](https://bitwarden.com/help/localization/)).

Which exact shared-folder permissions come with Teams, confirm in the official documentation before you buy: the help pages describe "can view" and "can manage" permissions on shared folders.

## Why business passwords should not live in a notebook or a chat

In a small business it usually goes like this: the Instagram password is on the SMM manager's phone, the ad account password sits in a Telegram group, the CRM password is on paper. The problems:

- when an employee leaves, the passwords leave with them or stay with them;
- anyone in the chat sees a password, including in old messages;
- if one password is reused in several places, a single leak opens everything;
- to hand a password over, someone "just writes it in a DM", which cannot be controlled.

A password manager fixes this in three ways: passwords sit in one place, access is set by permissions, and a departing employee is removed in one action. General rules for protecting business accounts are in [Business account security: protecting Instagram and Telegram](/en/blog/business-account-security/).

## How to set up Bitwarden for a team of 5

Example: owner, SMM manager, media buyer, sales manager and accountant.

1. **Make a list.** Write down every business account: Instagram, Telegram, Meta ad account, hosting, domain, CRM, bank, tax account, email.
2. **Create an organisation.** The owner opens the Teams plan. Only owners can access the subscription and billing ([about roles](https://bitwarden.com/help/user-types-access-control/)), so name at least two owners: yourself and a trusted partner.
3. **Split folders by function.** For example: "Ads", "Social media", "Finance", "CRM and website".
4. **Grant permissions.** The media buyer sees only "Ads", the accountant only "Finance". Give "manage" rights only to those who need them, and "view" to everyone else.
5. **Switch on two-step login for everyone.** Each employee turns on 2FA on their own account with an authenticator app. Bitwarden's help lists the methods: authenticator app, email, Duo, YubiKey.
6. **Move the passwords.** Enter passwords from the notebook and chats into the vault, then delete them from the old places, including Telegram messages.
7. **Replace weak passwords.** Generate long unique passwords with the built-in generator.
8. **Write the rule.** "A password lives only in the vault. Never in chats, email or on paper."

## Worked example: a password audit and its cost

The numbers are illustrative. A small agency listed 18 business accounts.

| Where the password is now | Accounts |
|---|---|
| Telegram group or chat | 5 |
| Notebook or paper | 4 |
| Browser (on one employee's phone) | 5 |
| Only in one person's memory | 4 |

So if one person leaves, access to 4 of the 18 accounts must be rebuilt, and five passwords are visible to everyone in a chat. The Teams cost for 5 people: 5 × $4 = $20 a month, or $240 a year billed annually (derived from the official $4 per user; add exchange rate and taxes yourself). Compare that with the cost of a lost ad account or a blocked Instagram profile.

## From Level Marketing's experience: account access is money and a customer base

Level Marketing is a marketing agency in Tashkent: 3 years old, more than 25 specialists (media buying, SMM, video, analytics), 30+ brands trust us, and we have managed more than $600,000 of ad budgets in Meta ad accounts.

With budgets of that size one rule becomes obvious: an ad account is a card, a balance and an audience base in one place. Access to an ad account or Instagram should be given to a role, not a person, and the password should sit where the team can see how it is used. This holds for an agency and for an owner who hands advertising to a contractor.

Practical advice:

- add a specialist to the ad account through a **role** (in Meta Business) instead of handing over a password: when they leave, you remove them in one action;
- in the password manager, each employee sees only the folder their task needs;
- note the date passwords were changed: the day an employee leaves or changes role.

Risky situations are better sorted out in advance. A small table:

| Situation | Rule |
|---|---|
| The account was opened on an employee's personal email | move it to a business address or add the owner as a second admin |
| Agency and client share one password | everyone signs in under their own role, nothing is passed around |
| A specialist is replaced | add the new person by role, remove the old one, change the password |
| Ad spend runs through one card | keep card details out of the shared vault, only the owner holds them |

These rules work where the account list was drawn up in advance: a problem with an ad account shows up before an employee leaves, not after.

If you want the access order of your accounts and ad accounts reviewed, [request a free audit](/en/request/).

## An employee leaves: checklist

On the day they leave:

| Step | What to do |
|---|---|
| 1 | Remove their access from the Bitwarden organisation (official roles page) |
| 2 | Change every password in the folders they could see: they may have copied them |
| 3 | Remove their roles in Meta Business, Instagram and Telegram groups |
| 4 | End active sessions in Instagram and Telegram, replace the two-step login device |
| 5 | Take back the work phone, SIM card and email access |
| 6 | Review the event log (available in Teams) for the last week |
| 7 | Record the date of the password changes |

Step 2 is the one most often forgotten: removing access does not erase a password the person has already seen. It is safe only after it has been changed.

## Bitwarden and artificial intelligence

The official pricing page lists no AI feature for the core password vault; only Enterprise mentions a risk-remediation tool called "Access Intelligence", and the page gives no detail on it. So do not expect AI features from Bitwarden.

ChatGPT, Claude or Gemini can still help you prepare a document **without passwords**. A ready prompt:

`I run a company of 5 people (owner, SMM, media buyer, sales, accountant). Write a one-page internal guide to our password manager: what is stored in the vault, who sees which folder, what to do when an employee leaves. Format it as a table.`

Never type real passwords, login codes or card data into an AI tool: only organisational information goes into the prompt.

## Bitwarden, a browser manager, 1Password and KeePass

The table shows only criteria checked on official pages; for the other cells, see the official site.

| Criterion | Bitwarden | Browser manager (Chrome) | 1Password | KeePass |
|---|---|---|---|---|
| Open source | yes, on GitHub | check the official page | check the official page | check the official page |
| Where data is stored | Bitwarden cloud or your own server | Google Account or the device | check the official page | check the official page |
| Team sharing | permissioned folders in Teams | in Google, family group only | check the official page | check the official page |
| Free plan | yes (personal) | yes | check the official page | check the official page |
| Team price | $4 per user a month | none | pricing page shows price on request | check the official page |

About Chrome: passwords can be stored in a Google Account and shared only with a member of your family group ([support.google.com/chrome/answer/95606](https://support.google.com/chrome/answer/95606)). That is not enough for roles and permissions in a team.

## Who Bitwarden is for

- **A fit:** a team where 2–3 or more people use business accounts; an owner who works with an agency; any shop, centre or clinic with Instagram and an ad account.
- **The free plan is enough:** a solo entrepreneur with personal accounts only.
- **One condition:** if an Uzbek interface is a must, note that it is not on the official list.

A password manager and remote-access tools are links in one security chain: for computer access read [AnyDesk explained: safe setup for business and fraud warning](/en/blog/anydesk-for-business/) and [TeamViewer for business: free use, QuickSupport and safety](/en/blog/teamviewer-for-business/), and for business data on Apple devices see the article on [iCloud](/en/blog/icloud-for-business/).

## Questions and answers

### Is Bitwarden free?

Yes, there is a free plan for personal use: unlimited devices and passwords, sharing with one other user. For a team the Teams plan is paid: $4 per user a month billed annually on the official page.

### Will Bitwarden recover a forgotten master password?

No. The official help says Bitwarden cannot access or reset the master password. The routes are a hint, emergency access or, on a corporate plan, an administrator reset. Keep the master password and recovery code somewhere safe.

### Why do I need the Bitwarden Chrome extension?

The extension fills in logins and passwords on sites and offers to save a new password. There is an app for the phone too. Download only from the official page, bitwarden.com/download.

### How does the Bitwarden password generator work?

It creates a random password of the length and character set you choose. For business accounts pick a long one (16 characters or more) and a new one each time.

## Conclusion

Business passwords in a notebook or chat are a common and costly mistake. A password manager for a team of 5 costs about $20 a month, and an employee leaving becomes a one-minute task. The tool matters less than the order: folders by function, two-step login for everyone, passwords changed when someone leaves. If you want the access order of your accounts and ad accounts reviewed together, ask Level Marketing for a free audit.

## More on this topic

- [Business account security: protecting Instagram and Telegram](/en/blog/business-account-security/)
- [AnyDesk explained: safe setup for business and fraud warning](/en/blog/anydesk-for-business/)
- [TeamViewer for business: free use, QuickSupport and safety](/en/blog/teamviewer-for-business/)
