---
title: What is a passkey? Signing in without a password
description: What is a passkey: how password-free sign-in works, how it differs from a password, turning it on in Google, Microsoft, Telegram and losing your phone.
date: 2026-12-27
slug: what-is-a-passkey
type: article
tags: passkey, passwordless, security, accounts
key: passkey-nima
rubric: biznes
cohort: biz3
---

A passkey is a way to sign in without a password: you confirm with a fingerprint, face or device screen lock, and the site recognises you through a pair of cryptographic keys. Nothing is typed, so it is very hard to steal or to hand to a fake website.

## How a passkey works

At registration your device creates two keys for that particular site: the public key is stored on the server and the private key stays with you. According to [Apple's explanation](https://support.apple.com/en-us/102195), the server never learns the private key, and your fingerprint or face is not sent to the site. At sign-in the site sends a challenge and the device signs it with the private key.

Passkeys follow [FIDO Alliance](https://fidoalliance.org/passkeys/) standards and are tied to the site's address, so they simply do not work on a lookalike page.

## Passkey vs password

The main difference: a person knows a password and can tell it to someone, while a passkey cannot be told.

| Criterion | Password | Password + SMS code | Passkey |
|---|---|---|---|
| Typing it into a fake site | possible | possible | very hard |
| Needs remembering | yes | yes | no |
| Site database is stolen | risky | partly risky | no private key there |
| SMS does not arrive | no effect | cannot sign in | no effect |
| Phone is lost | password remains | number needed | backup method needed |

For SMS and app codes see [two-factor authentication](/en/blog/what-is-two-factor-authentication/).

## How to set up a passkey

You create it in the security settings of each service. Make sure your phone has a screen lock.

- **Google:** add a passkey in account security. [Google Help](https://support.google.com/accounts/answer/13548313?hl=en) asks for a computer with Windows 10, macOS Ventura or ChromeOS 109 or later, or a phone with Android 9 or iOS 16 or later.
- **Microsoft:** add it in the advanced security options of a personal account ([help page](https://support.microsoft.com/en-us/windows/signing-in-with-a-passkey-09a49a86-ca47-406c-8acc-ed0e3c852c6d)).
- **Telegram:** Settings > Privacy and Security > Passkeys ([Telegram announcement](https://telegram.org/blog/passkeys-and-gift-offers)).
- **Apple devices:** passkeys sync between them through iCloud Keychain.

Telegram advises keeping the account on an active phone number you control even after adding a passkey.

## From Level Marketing's experience: tidy up access

Level Marketing is a marketing agency in Tashkent with more than 25 specialists and more than 200 projects. In marketing work several people enter the ad account, page and spreadsheets, and the riskiest habit is dropping a password into a chat.

Start with a list: who owns the Google account, the Telegram channel and the advertising page. Replace the shared password with personal logins and roles, and turn on passkeys for owner accounts. When someone leaves, remove the role the same day. If you want to review access in your ad account together, [request a free audit](/en/request/).

Think about ownership too: if the ad page hangs on an employee's personal profile, a passkey protects the sign-in but the access leaves with the person. The business owner should own it.

## What happens if you lose your phone

A synced passkey returns once your account is restored on a new device; a passkey that only lived on the handset needs another way in. Google states that adding a passkey does not remove your existing recovery factors.

So check three things: recovery phone and email are current, backup codes are stored on paper, and important accounts have a passkey on a second device. Delete the lost phone's passkey in account settings.

## Where a business should start

Begin with accounts holding money and customers: the owner's email, the ad account owner, the Telegram administrator. Do not create a passkey on a borrowed or shared computer.

An illustrative rollout: week one owners, week two administrators, week three everyone else plus a recovery test.

## Checklist before you turn it on

| Check | Why |
|---|---|
| Phone has a screen lock | it confirms the passkey |
| Recovery email and number are current | sign-in if the device is lost |
| Backup codes are saved | when the phone is not at hand |
| The device is yours alone | others must not unlock it |

An illustrative example: a three-person shop on one shared Google password. The owner keeps the account and adds a passkey, gives the seller separate access to the spreadsheet and the SMM specialist a role on the ad page. Nobody sends passwords around any more.

## Questions and answers

### Does a passkey cost money?

No. It is a feature of the device and service and needs no separate subscription.

### Is my fingerprint sent to the website?

No. Biometric data stays on the device; the site receives only the signature.

### Can I drop passwords completely?

It depends on the service. A password often remains as a backup, so keep it strong.

### Does it stop every scam?

It will not work on a fake site, but a fraudster can still ask you for another code or for money ([social engineering](/en/blog/what-is-social-engineering/)).

## Conclusion

A passkey is a fast, phishing-resistant way to sign in. Turn it on for your most important account first, test recovery, then move the team over.

## More on this topic

- [What is two-factor authentication and how to enable it](/en/blog/what-is-two-factor-authentication/)
- [Business account security: protecting Instagram and Telegram](/en/blog/business-account-security/)
- [What is phishing: types, warning signs and protection](/en/blog/what-is-phishing/)
