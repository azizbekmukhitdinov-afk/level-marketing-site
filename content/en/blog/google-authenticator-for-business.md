---
title: Google Authenticator explained: codes, moving phones, team rules
description: What Google Authenticator is, how to connect it to Instagram and Meta, move it to a new phone and decide who holds 2FA for the ad account: tables and an example.
date: 2026-12-13
slug: google-authenticator-for-business
type: article
tags: google authenticator, 2fa, two-step verification, account security, meta business
key: google-authenticator-biznes-uchun
rubric: biznes
---

Google Authenticator is a phone app that generates a one-time code (usually 6 digits) asked for after your password. The code works without internet and refreshes after a short time. For a business the main question is not technical but organisational: whose phone holds the codes for the ad account, Instagram and the domain.

## What Google Authenticator is and why it beats SMS

Google Authenticator is a code generator for two-step verification (2FA, 2-Step Verification). Even if a password is stolen, a stranger cannot enter the account, because the app with the codes is on your device. Google's official help says the app can generate codes without internet or mobile service: [Google Authenticator help](https://support.google.com/accounts/answer/1066447).

SMS codes depend on a phone number: change the number, lose the SIM or get a delayed message, and sign-in stops. An app code is tied to the device and (if enabled) to a Google account. A table below compares the three methods.

## How to set up Google Authenticator and connect it to accounts

The official help describes the app for Android and iPhone; Android needs version 6.0 or newer. Download only from Google Play or the App Store.

For a Google account the steps follow the official page:

1. Open the 2-Step Verification settings of your Google Account.
2. Tap "Set up authenticator".
3. Scan the QR code with the app.
4. Enter the 6-digit code from the app on the page.

According to the official page, it can take up to 7 days for Authenticator to appear as a sign-in option. The same logic works for Instagram and Facebook: in Accounts Center open "Password and security" → "Two-factor authentication", choose "Authentication app", scan the QR code in Authenticator and enter the code. Menu names change over time, so follow the wording on your own screen.

Telegram is a separate case: Telegram's two-step verification does not use a code generator, it relies on a password you invent and a recovery email. So Telegram is not added to Authenticator; keep that password and email in the team password manager.

## Google Authenticator for PC, online and extension: do they exist

In Google's official help the app is described only for Android and iPhone/iPad. Browser extensions and online sites called "Google Authenticator" for a computer belong to other companies and have nothing to do with Google. Entering the secret key from a QR code into them hands the key to a third party.

If you need codes on a computer, a password manager is safer (it can store codes; check the plan and price on its official site), or read the code from the phone screen. About password managers: [1Password](/en/blog/1password-for-business/) and [Bitwarden](/en/blog/bitwarden-for-business/).

## Codes sync to the cloud: benefit and risk

According to the official page, you can sign in with your Google Account in the app and synchronise codes across all your devices (version 6.0 or above on Android, 4.0 or above on iOS). Google says the codes are encrypted both in transit and at rest. When you change phones this is convenient: sign in and the codes appear.

The app also has a "Use without an account" mode: codes stay only on this device and are not available on others. The official text adds that if you move codes already saved in your account to this mode, they are removed from your Google Accounts.

The company risk: if an employee syncs ad account codes with a personal Google account, the account's 2FA is tied to that person's account. When they leave, the codes leave with them. That is why codes should sit in a company account or a tool controlled by the owner.

## How to move codes to a new phone

Most access is lost when a phone is replaced. Before handing in the old one:

1. Install Google Authenticator on the new phone and tap "Get Started".
2. Sign in to your Google Account: if sync was on, the codes arrive by themselves.
3. If you used the no-account mode, on the old phone open Menu → Transfer codes → Export codes and create a QR (the device asks you to unlock).
4. On the new phone open Menu → Transfer codes → Import codes and scan the QR.
5. Sign in to each important service (Meta, Google, domain) from the new phone and check the code works.
6. Only then wipe the old phone.

The order matches the official help: [transferring codes](https://support.google.com/accounts/answer/1066447).

## Google Authenticator code not working: what to do

The most common cause is the phone's time. According to the official help, version 7.0 removed the time-correction setting: the app uses the operating system's time. So there is one fix: set date and time to automatic on the phone and enter a fresh code.

The second cause is a late entry: the code changed, wait for the next one. The third is multiple accounts: if the app has two entries with the same name you can take a code from the wrong service. Give entries clear names ("Meta ads — Level", "Domain — registrar"). You can edit the name in the app; the official page describes it.

## Backup codes and what to do if the phone is lost

For a Google Account, the official help offers backup codes: each has 8 digits, each works only once, and creating a new set deactivates the old one. You can print or download them: [backup codes](https://support.google.com/accounts/answer/1187538). Other services usually issue recovery codes too; save them as well.

If the phone is lost: sign in to your Google Account from another device and, if sync was on, bring the codes to a new phone; if not, use backup codes; for a Meta ad account another administrator of the business portfolio can restore access. That is why an account needs at least two administrators: roles are covered in [Meta business portfolio](/en/blog/meta-business-portfolio-setup/).

## Who holds 2FA for the ad account: a company rule

"Whose phone has the code" should not be decided on the fly; it should be a written rule. Below is a template for a company of 5–10 people.

| Asset | 2FA owner | Backup | Check |
|---|---|---|---|
| Meta business portfolio (administrator) | Owner and a second administrator | Recovery codes in a safe | Monthly |
| Ad account (employee role) | Employee's own login, invited without sharing a password | Administrator restores | Immediately when they leave |
| Instagram business account | Owner's phone | Recovery codes | Quarterly |
| Domain / registrar | Owner | Backup codes | Twice a year |
| Company Google account | Owner + second administrator | Backup codes | Monthly |

The rule: instead of giving an employee the password and code, add them to the business portfolio with a separate role. When they leave you remove the role and do not need to change the password.

## Illustrative example: moving codes in a team of 8

Illustrative example: a company has 8 employees and 6 important logins (Meta Business, two ad accounts, Instagram, a Google account, the domain). All codes are on one employee's phone, and that employee leaves.

| Situation | Steps | Time (illustrative) |
|---|---|---|
| No rule, codes on the employee's phone | Recovery request in each service, documents, waiting | 3–7 days |
| Rule in place, 2 administrators | Second administrator restores the role, a new code is linked | 1–2 hours |

If a $40/day ad budget stands idle for 3 days, that is $120 of ad opportunity (days when no leads arrived because the account was unreachable). What costs more than money is that the campaign's learning phase restarts. So 30 minutes of work in advance, listing the codes and naming a second administrator, pays off.

The list looks like this: service name, which email/phone is linked, which device holds the code, where backup codes are, date of the last check. Do not write passwords or codes in the table: it should say only "where it is kept".

## SMS, app and password-manager codes: a neutral comparison

| Criterion | SMS code | Authenticator app | Code in a password manager |
|---|---|---|---|
| Internet needed | Signal needed | No | Usually yes, for sync |
| Phone number changes | Sign-in is lost | No effect | No effect |
| Sharing in a team | Hard | Hard (one phone) | Possible, with permissions |
| Employee leaves | Number is replaced | Codes are set up again | Permission is removed |
| Risk | SIM swap, delay | Phone loss | Manager account compromise |

Conclusion: for one user the app is enough; for ad accounts several people work in, role-based access (business portfolio) and a team password manager are more practical.

## From Level Marketing's experience: who should hold the ad account key

We are a marketing agency in Tashkent, 3 years old, trusted by 30+ brands, and we have managed more than $600,000 of ad budgets in Meta ad accounts. At that volume one thing is clear: access directly affects advertising results.

On the day you cannot sign in to the account, both ads and leads stop. Across our ad accounts the average lead cost (lead-form ads) is $1.59 in education, $0.49 in clinics and medicine, and $1.89 in B2B and production. These are ad numbers, not sales. Illustrative math: with a $30 daily budget, one day of downtime means roughly this many lost leads.

| Niche | Average lead cost | Illustrative: leads in 1 day at $30/day |
|---|---|---|
| Education | $1.59 | ≈ 19 |
| Medicine | $0.49 | ≈ 61 |
| B2B and production | $1.89 | ≈ 16 |

Practical rules that follow:

- Before ads start, at the brief stage, write down who administers the account and where 2FA is kept. That is work for step one of our process (brief, "point A").
- Give a contractor a role in the business portfolio, not a password and code: a role can be removed at any moment.
- The rule of replying to a lead within 30 minutes works only while the account is open; with a locked account it has no meaning.

Let us review your access structure and the safety of your ad accounts together: [request a free audit](/en/request/).

## Questions and answers

### Is there a Google Authenticator for PC?

The official help describes the app only for Android and iPhone/iPad. A browser extension or online site called "Google Authenticator" for a computer is not Google's: do not enter the secret key into them.

### What if Google Authenticator says the code is wrong?

Set date and time to automatic on the phone: in version 7.0 the app uses the operating system's time. Then enter a fresh code.

### If I lose the phone, are the codes gone?

If the codes are synced to a Google Account, no: you sign in on the new phone. In no-account mode the codes exist only on the device, so save backup codes in advance.

### Can Telegram be added to Authenticator?

No: Telegram's two-step verification relies on a password and a recovery email. Keep them in the team password manager.

## Conclusion

Authenticator is free and simple protection, but it works only together with an organisational rule: codes under company control, backup codes saved, and at least two administrators on the account. Move the codes before changing phones and remove a departed employee's role at once. If you need help checking security, ask for Level Marketing's free audit. General rules: [Business account security](/en/blog/business-account-security/).

## More on this topic

- [What is 1Password: team password manager, pricing and access](/en/blog/1password-for-business/)
- [What is Bitwarden: a team password manager, pricing and rules](/en/blog/bitwarden-for-business/)
- [Business account security: protecting Instagram and Telegram](/en/blog/business-account-security/)
