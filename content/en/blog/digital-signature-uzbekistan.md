---
title: Digital signature (ERI) in Uzbekistan: getting and securing it
description: Why a business needs an electronic digital signature (ERI), how to get one, director and accountant keys, validity, security rules and what to do if a key is lost.
date: 2026-12-02
slug: digital-signature-uzbekistan
type: article
tags: digital signature, E-IMZO, e-signature, security, accounting
key: elektron-raqamli-imzo
rubric: biznes
---

An electronic digital signature (ERI in Uzbek, often called E-IMZO) is today a business's "electronic seal": tax reports, e-invoices, contracts and public service applications are signed with it. That makes the ERI key as important as the key to the cash box, yet it often sits on a flash drive on the accountant's desk with the password on a sticky note. Let's look at what an ERI means legally, how to get one, who should hold keys and how to protect them.

Important: this is not legal advice. Fees and procedures can change, so before applying check the current information on the [tax authorities' official page](https://gov.uz/oz/soliq/sections/view/11769) (in Uzbek) and at [e-imzo.soliq.uz](https://e-imzo.soliq.uz).

## What an ERI means under the law

The core document is Law No. ZRU-793 of 12 October 2022 "[On electronic digital signature](https://lex.uz/ru/docs/6234904)", in force since 14 January 2023. The rules that matter to a business:

- **Legal force.** If the signature's validity is confirmed, the certificate was valid at the time of signing and other conditions are met, an ERI on an electronic document has the same force as a handwritten signature on paper (Article 4). According to the tax authorities' page, a document signed with a legal entity's ERI is treated as equal to a paper document bearing its seal.
- **Validity.** A key certificate is issued for no more than twenty-four months from the date the key is registered (Article 22).
- **Head's responsibility.** The head of a legal entity is responsible for the use of its private key; when an employee's contract ends, the key is handed back in the established manner (Article 27).
- **Owner's duties.** The owner takes all possible measures to keep the private key secure and, if others are found using it, promptly notifies the registration centre (Article 27). Certificates can be suspended and cancelled on the owner's application, among other grounds (Article 25).

The last two rules lead to a practical conclusion: an ERI is a personal key, and using it as a "shared password for everyone" goes against both the logic of the law and basic security.

## How to get an ERI

According to the tax authorities' [official page](https://gov.uz/oz/soliq/sections/view/11769), keys are registered by the "Yangi texnologiyalar" research and information centre (the Registration Centre) under the Tax Committee. There are two routes:

| Route | How | Who it suits |
|---|---|---|
| Public Services Centre | ID document plus Face-ID; staff fill in the form | Everyone, including a company's representatives who are not its head |
| Online | Unified Interactive Public Services Portal or e-imzo.soliq.uz, confirmed via Face-ID | Individuals and the head of a legal entity |

The page states that only the head can apply online on behalf of a legal entity; other representatives go to a Public Services Centre in person. Under Article 22 of the law, an employee of a legal entity needs a power of attorney to obtain a certificate.

**Fee.** According to the page, the service costs 10% of the base calculation value (BCV) for legal entities and unincorporated businesses, and 7% for individuals; some categories get it free. The BCV is revised from time to time, so check the current amount in soums before paying.

**Password.** The private key password is sent by SMS to the phone number in the application form and can be recovered through e-imzo.soliq.uz. Centre staff are prohibited from asking applicants for their password. So if someone "from the centre" asks for your password, treat it as a fraud signal.

## Who gets which key: director, accountant, manager

The most common mistake in small companies: the director's only key is kept by the accountant, who then "shares" it with an assistant. As a result nobody knows who signed what, and when an employee leaves, the key "leaves" with them. A better setup:

| Role | Key | Signs | Rule |
|---|---|---|---|
| Director | Own key | Contracts, important applications | Key stays with the director, password shared with nobody |
| Chief accountant | Own key under a power of attorney | Reports, e-invoices | Authority written in the power of attorney |
| Sales or office manager | A separate key if needed | A limited set of documents | Key suspended immediately on departure |

Personal keys are not only safer, they also help in disputes: each document clearly shows who signed it.

## Security rules

Handling an ERI key is like handling a bank card. The basics:

1. **The key file stays on the owner's device.** Do not copy it to a shared computer, to Telegram "Saved Messages" or send it by email.
2. **Keep the password separate.** A sticker on the flash drive or a message in the office chat is the most common leak.
3. **Never share the password.** Not with callers "from the tax office", "from the bank" or "from the director". We covered calls with a faked director's voice in [Deepfake fraud against businesses: fake director calls](/en/blog/deepfake-fraud-business/).
4. **A key register.** Keep one table: who holds which key and when it expires.
5. **When an employee leaves.** Handing back the key and, if needed, suspending the certificate belong on the offboarding checklist.
6. **Suspicion means immediate suspension.** If you notice someone else using the key, notify the registration centre and ask to suspend the certificate.
7. **Keep it away from AI tools.** Key files, passwords and confidential data from signed documents do not go into chatbots; for safe AI use in accounting, see [AI in accounting: what is safe, what is risky and a checklist](/en/blog/ai-in-accounting/).

Social media account protection follows the same logic: personal logins, two-factor protection, limited roles. More in [Business account security: protecting Instagram and Telegram](/en/blog/business-account-security/).

## Illustrative example: what an expired key costs

Illustrative example. A wholesale company issues 60 e-invoices a month, averaging 15 million soums each. The director's key expired at month-end, nobody was tracking it, and getting a new key took three working days.

| Metric | Value |
|---|---|
| Delayed e-invoices | 12 |
| Their total | 12 × 15M = 180M soums |
| Payment delay | 3–5 days |
| Cash gap covered by a short-term loan (24% a year, 5 days) | 180M × 24% × 5 / 365 ≈ 0.6M soums |

The direct loss is small, but client relationships and the accountant's time suffer. A reminder in the key register one month before expiry removes the problem entirely.

## Managing keys: 10 minutes a month

Most key problems are organisational, not technical: nobody tracked the expiry date, nobody asked a departing employee for their key. A simple monthly routine fixes this:

- **One owner.** One person is responsible for the key register, usually the chief accountant or office manager, and the director can see it too.
- **Register columns.** Holder's name, position, key type, what they may sign, power of attorney number and expiry, certificate expiry, where the device is kept.
- **Monthly check.** On the first working day of each month, flag keys expiring within 60 days and schedule renewal.
- **Staff changes.** Hiring and offboarding checklists include an "ERI" line: who received a key, when it was returned or suspended.
- **Backup plan.** If the director is travelling or ill, it is agreed in advance who signs which documents and under what authority.

The routine takes a few minutes, but it almost eliminates the risk of stalled e-invoices and documents signed with an old key.

## Where an ERI is used

- electronic reporting and correspondence with the tax authorities;
- e-invoices and other primary documents;
- applications on the public services portal, including registration and [closing a business](/en/blog/closing-business-uzbekistan/);
- electronic contracts with counterparties: the Civil Code allows a contract to be concluded by exchanging documents electronically, as we explained in [service contract key clauses](/en/blog/service-contract-key-clauses/).

Check which key type a particular system accepts in that system's official instructions.

## Questions and answers

### How long is an ERI key valid?

Under the law, a certificate is valid for no more than twenty-four months from registration. Check the exact date in your certificate and plan renewal in advance.

### Can the accountant use the director's key?

The law makes key security the owner's duty and holds the head responsible for the use of the company's key. A separate key for the accountant under a power of attorney is much safer and clearer in a dispute.

### What if I forget the password?

According to the tax authorities' page, the password can be recovered through e-imzo.soliq.uz using the phone number from the application form. To change that number, you apply in person at a Public Services Centre.

### What if the key is stolen?

Notify the registration centre at once and ask to suspend the certificate (Articles 25 and 27 of the law). Then review the documents signed during that period.

## Conclusion

An ERI is one of a company's most powerful keys: contracts, e-invoices and government applications are signed with it. A separate key for each role, an expiry register, password discipline and handing keys back on departure protect the business from both fraud and sudden stoppages. If you want the same order in your marketing and sales, book a free audit with Level Marketing.

## More on this topic

- [Business account security: protecting Instagram and Telegram](/en/blog/business-account-security/)
- [Deepfake fraud against businesses: fake director calls](/en/blog/deepfake-fraud-business/)
- [Reviewing contracts with AI: risky clauses and lawyer questions](/en/blog/ai-contract-review/)
