---
title: Types of authentication: password, SMS, app, passkey
description: Types of authentication: password, SMS code, app code, push, passkey, biometrics and e-signature, with a security table and a setup plan for teams.
date: 2026-12-27
slug: types-of-authentication
type: article
tags: authentication, passwords, passkeys, two-factor, security
key: autentifikatsiya-turlari
rubric: biznes
cohort: biz3
---

Types of authentication rest on three factors: something you know (password, PIN), something you have (phone, key) and something you are (fingerprint, face). In practice that means passwords, SMS or email codes, app codes, push approval, passkeys, hardware keys, biometrics and digital signatures. Two different factors together raise protection considerably.

Authentication answers "who are you?". The next question, "what may you do?", is authorisation.

## Three factors and multi-factor sign-in

| Factor | Example | Weak point |
|---|---|---|
| Knowledge | password, PIN | guessing, theft, being talked out of it |
| Possession | phone, hardware key | loss, SIM swap |
| Biometrics | fingerprint, face | cannot be replaced, tied to a device |

Using two or more **different** factors is multi-factor authentication. A password plus a second password is just one factor twice.

## Comparing sign-in methods

| Method | Phishing resistance | Convenience | Where it fits |
|---|---|---|---|
| Password only | low | medium | unimportant services |
| Password + SMS | below medium | high | when nothing else is offered |
| Password + app code | medium | medium | email, CRM, ad account |
| Push approval | medium | high | company systems |
| Passkey | high | high | services that support it |
| Hardware key | high | medium | administrators, finance |

"Phishing resistance" means how hard it is for a fake page to take the password or code. Read the ratings as relative.

## Passwords are still the base

The current [NIST SP 800-63B guideline](https://pages.nist.gov/800-63-4/sp800-63b.html) (US) requires a password used as the only factor to be at least 15 characters, and at least 8 when it is part of multi-factor sign-in. It also says services must not force periodic changes, only a change when there is evidence of compromise. A long, unique password helps more than a "new one every month" rule.

## SMS, app codes and push

SMS is convenient but exposed to SIM swapping and to callers who coax the code out of you. NIST treats that channel as restricted and does not allow email as a separate confirmation channel. A code app such as [Google Authenticator](/en/blog/google-authenticator-for-business/) works offline, though the code can still be typed into a fake page. With push, the danger is pressing "yes" without thinking.

## Passkeys and hardware keys

A passkey is a cryptographic key on your device that replaces the password; you approve with a fingerprint or PIN. The [FIDO Alliance](https://fidoalliance.org/passkeys/) promotes it as phishing-resistant because the key is bound to the site's address. A hardware key is a small separate device, so keep a spare in case of loss.

## E-signature and OneID in Uzbekistan

Government services often use the [OneID](https://id.egov.uz/) single sign-on and the [E-imzo](https://e-imzo.uz/) digital signature. Do not hand the signature file and its password to an accountant or acquaintance: whoever has them can sign documents in your name. Check on each service's official page which method it accepts.

## From Level Marketing's experience: access lists matter

Level Marketing is a Tashkent marketing agency with more than 25 specialists; we have worked on over 200 projects and managed more than $700,000 of Meta ad budgets. That is why we advise owners to treat access as part of marketing, not only an IT concern.

Practical advice: everyone should reach the ad account, page and CRM through their own login, with no shared credentials. Turn on a second factor and keep recovery codes where the manager can get them. When an employee or contractor finishes, remove access that day. Give a newcomer only the rights the task needs: a copywriter has no use for payment settings.

To check how your advertising setup is organised, [request a free audit](/en/request/).

## What a team should choose

| Who | Recommendation |
|---|---|
| Owner and finance | passkey or hardware key, plus a spare |
| Marketer and seller | password manager and app codes |
| Temporary contractor | separate account with a time limit |
| Customer on your site | simple method plus a recovery route |

Share team passwords through a [password manager](/en/blog/1password-for-business/), never a chat.

## How to switch it on

1. Start with the most important account, your main email. Lose it and the others can be reset away from you.
2. Open the security settings and choose a passkey or app code.
3. Print or store the backup codes separately.
4. Add a second device or a spare key.
5. When changing phone number, add the new one before deleting the old.

Step-by-step instructions are in [two-factor authentication](/en/blog/what-is-two-factor-authentication/).

## Recovery: the part most often forgotten

A strong sign-in loses its value if recovery is weak. Fill in this note for every important account:

| Account | Main method | Backup | Whose recovery number | Owner |
|---|---|---|---|---|
| Work email | passkey | backup codes | the company's | manager |
| Ad account | app code | second administrator | each administrator's | marketer |
| CRM | password and code | administrator reset | the employee's | sales lead |

The table is illustrative. The main risk is that a recovery number stays on the personal phone of someone who has left, so add "replace recovery details" to your leaving routine.

## Customer sign-in on your site

If you have a customer area, the strictest method may put people off registering. Raise the check with the risk: no sign-in to browse the catalogue, a phone code to order, and an extra confirmation to change payment details. Do not store passwords as plain text, forbid staff from asking customers for codes, and remind customers that a real service does not ask for a code over the phone.

## Questions and answers

### Do biometrics fully replace passwords?

Usually they unlock a key on the device and are not sent to the server. If the device fails you need a backup method.

### Which method is safest?

Phishing-resistant ones: passkeys and hardware keys. A weak recovery route still undoes the protection.

### Should SMS be turned off?

Move to another method if one exists. SMS is still far better than nothing.

### Authentication or authorisation?

The first confirms identity, the second decides what that identity may do.

## Conclusion

Three steps give most of the benefit: a long unique password, a second factor or passkey on important accounts, and a recovery route prepared in advance.

## More on this topic

- [What is two-factor authentication and how to enable it](/en/blog/what-is-two-factor-authentication/)
- [Google Authenticator explained: codes, moving phones, team rules](/en/blog/google-authenticator-for-business/)
- [What is 1Password: team password manager, pricing and access](/en/blog/1password-for-business/)
