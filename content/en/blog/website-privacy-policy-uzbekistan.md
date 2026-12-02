---
title: Website and bot privacy policy in Uzbekistan: what to include
description: A privacy policy for a website, lead form or Telegram bot in Uzbekistan: what the law requires, consent checkbox, pixels and cookies, retention and where to publish it.
date: 2026-12-02
slug: website-privacy-policy-uzbekistan
type: article
tags: privacy policy, personal data, lead form, Telegram bot, website
key: maxfiylik-siyosati-sayt
rubric: biznes
---

Plenty of websites have a "Privacy policy" link, and behind it sits text copied from the internet that refers to another country's law. Customers never read it, but in a dispute or an inspection that page becomes your first piece of evidence. This guide shows how to build a privacy policy for a website, lead form and Telegram bot under Uzbek law: which sections you need, how to collect consent, and what to do about pixels and retention.

> This article is not legal advice. We explain the text of the law in plain language, and rules change. For your specific case, talk to a lawyer and check the current version on [lex.uz](https://lex.uz/docs/4396419).

We covered running a customer database in general, including the register and liability, in a separate guide: [customer database and personal data](/en/blog/customer-database-personal-data-uzbekistan/). Here we focus on one document: the policy on your site and the consent tied to it.

## What the law requires and how a policy answers it

The core document is the Law "On Personal Data" (No. ZRU-547 of 2 July 2019, [lex.uz](https://lex.uz/docs/4396419)). It has no article that says "publish a privacy policy on your website". But it does set several duties, and an open policy page is the easiest way to meet them:

- **Article 23.** When data enters a database, the person must be told in writing about the purposes of processing and their rights. If data is passed to a third party, the person must be notified in writing within three days.
- **Article 21.** Consent can be given in any form that lets you confirm it was obtained. Special categories of data need written consent, including in electronic form.
- **Article 31.** The operator must, on request, explain how data is processed, be able to prove that consent was obtained, give the person an electronic way to ask for processing to stop or for data to be destroyed, and appoint a person or unit responsible for personal data.
- **Articles 10 and 17.** Data is kept until its purpose is achieved. It must be destroyed once the purpose is achieved, consent is withdrawn or the period stated in the consent ends.

So a policy is not legal decoration. It tells customers in advance what the law says they should know: what you collect, why, who you share it with, how long you keep it and how they can ask you to delete it.

## The 9 sections of a policy

This structure is enough for a small business. Keep each section short: two to five sentences.

| Section | What to write | Basis in the law |
|---|---|---|
| Who the operator is | Company name, TIN, address, contacts | Art. 31 (responsible person) |
| What data | Name, phone, city, order history, and so on: only what you actually collect | Art. 31 (necessary and sufficient) |
| For what purpose | Calling back about a request, delivery, promotional messages | Art. 23 |
| Where it comes from | Website form, Meta lead form, bot, phone call | Art. 23 |
| Who receives it | Courier service, CRM, ad platform, agency | Arts. 23 and 31 |
| Where it is stored | The country where the server or service sits | Art. 27-1 |
| How long it is kept | A clear period or condition ("24 months after last contact") | Arts. 10 and 17 |
| Customer rights | To know, correct, withdraw consent, delete | Art. 30 |
| How to contact you | Email, bot command or form, response time | Art. 31 (electronic means) |

The most commonly forgotten section is "Who receives it". If leads go to Google Sheets, then to a CRM, then to an agency or call centre, all of those are third parties. You can list them by category ("CRM provider", "delivery service"), but you should not hide them.

## The consent checkbox: how to do it right

The law requires you to be able to prove consent. On a website that means three things:

1. **The box is unticked by default.** "I have read the privacy policy and agree to my data being used to contact me about my request." A pre-ticked box proves nothing.
2. **Two kinds of consent are separate.** A call about the request is one purpose. Sending promotions and news is another. Give the second its own optional checkbox.
3. **There is a record.** Your CRM stores the date, time, form source and policy version. Then you can answer "when did this customer agree, and to what?" in a minute.

Every extra field on a form also raises a question: do you really need that data? Article 31 requires the operator to confirm that the data is necessary and sufficient. How to choose fields is covered in [lead form questions](/en/blog/lead-form-questions/).

### Health data is a special case

Article 25 puts information about physical and mental health in the special category. Processing it is generally banned; one of the exceptions is the person's written consent, including electronic. If a clinic's form asks "describe your symptoms", it is already collecting health data. That form needs a separate, explicit consent text, or the symptoms should be clarified on the phone rather than in the form. Other limits for clinics are in our guide to [medical advertising rules](/en/blog/medical-advertising-rules-uzbekistan/).

## Pixels, cookies and analytics

The personal data law has no separate article on cookies. That is no reason to stay silent about pixels. Meta Pixel, the Conversions API and Google Analytics collect browser and device data, and the Conversions API can send a hashed phone number or email to the ad platform. From the customer's point of view, that is sharing with a third party.

So write a separate section in your policy:

- which analytics and advertising tools run on the site;
- why you use them: to measure ad performance and to show ads to people who did not buy;
- what data is sent;
- how the user can limit this through browser or platform settings.

If your site also serves customers abroad, their laws may require a cookie banner with prior consent. That is outside Uzbek law, so settle it separately with a lawyer. The technical side of setting up the pixel and server events is in [Meta Pixel and Conversions API](/en/blog/meta-pixel-and-conversions-api/).

## Where the data is stored

Article 27-1 requires biometric and genetic data, and data on people who use the services of telecom operators working in Uzbekistan, to be stored only within the country. Other personal data may be stored abroad if one condition is met: the country is recognised as offering equivalent protection; the operator has adopted standard contractual terms or binding corporate rules that meet the authorised body's requirements; or it follows international standards from an approved list ([lex.uz](https://lex.uz/docs/4396419)).

In practice: if you use Google Sheets, a foreign CRM or a foreign bot builder, this applies to you. State in the policy which countries your services are in, and ask a lawyer to check whether your situation meets one of the conditions. A face-recognition terminal or fingerprint system handles biometric data, which stays in Uzbekistan.

## A policy for a Telegram bot

Telegram has a standard privacy policy for bots. Telegram applies it by default to all third-party bots and mini apps until the developer publishes their own, and still encourages developers to write one ([telegram.org](https://telegram.org/privacy-tpa)). Note that this is a platform rule: it does not cover your duties under Uzbek law.

Practical rules for a bot:

- before the bot asks for a name and phone, show one line explaining why and linking to the policy;
- pressing "Share phone number" is a consent record, so store it with a date;
- put the policy link in the bot's menu or description;
- leave a simple way to request deletion: a command or a "contact an operator" button.

The lead collection process itself is covered in [collecting leads with a Telegram bot](/en/blog/telegram-bot-for-leads/).

## Retention period: an illustrative example

The law does not set a number of days; it sets the rule "until the purpose is achieved". So you choose the period and justify it yourself.

**Illustrative example.** A furniture shop gets 800 enquiries a month, and 12% of them become sales.

| Group | Per month | Sensible retention | Why |
|---|---|---|---|
| Buyers | 96 | Warranty period + 12 months | Warranty, repeat sales |
| Did not buy, agreed to promotions | 250 | 12 months after last contact | A new offer later |
| Did not buy, no promotion consent | 454 | 3 months | Handling the request only |

Without such a rule, a year later the database holds 9,600 records, most with no remaining purpose. With the rule, the cold part is cleaned every quarter, which lowers both risk and CRM cost. The figures and periods in the table are illustrative: set your own with a lawyer.

## Where to publish the policy

- in the site footer, on every page;
- next to every form, inside the consent checkbox text;
- in Meta lead forms: the form editor has a privacy section where you add a link to the page on your site (check Meta's Help Centre for the current requirements);
- in the Telegram bot's menu and description;
- on the link page in your Instagram profile, if it contains a form.

Give the policy a version number and date. When you change it, keep the old version in an archive: you will need it to prove which text someone agreed to.

## 6 common mistakes

1. **A template written for another country's law.** References to GDPR or Russian law are the wrong basis for a customer in Uzbekistan.
2. **"Your data is never shared with anyone"**, while you actually use a CRM, a courier and an ad platform.
3. **One checkbox for everything:** callbacks, promotions and sharing with partners.
4. **A policy in only one language** that not every customer reads. Publish it in every language your site uses.
5. **No way to request deletion.** Article 31 requires an electronic means.
6. **No responsible person appointed.** In a small business it can be the director or a manager, but name them in an internal order.

## Questions and answers

### Does a small shop need a privacy policy?

If your website or bot collects names and phone numbers, yes. The law has no exemption based on business size. A simple one-page policy beats having none.

### Can I use a template from the internet?

For the structure, yes. But the text must reflect your real process: which services, which periods, who is responsible. Copied text can end up as evidence against you.

### What should I do if a customer asks me to delete their data?

Confirm who they are, delete the data everywhere (CRM, spreadsheets, bot database) and reply in writing. The law gives people the right to demand destruction, and data must be destroyed once its purpose is achieved or consent is withdrawn.

### Does an advertising agency see the data?

If the agency has access to your lead forms or CRM, yes. Put data-handling rules in your contract with them, and list "partners providing marketing services" as a category in the policy.

## Conclusion

A good privacy policy is short and honest: what you collect, why, who receives it, how long you keep it and how a customer can ask for deletion. Add a separate consent checkbox, a consent record in your CRM and a retention rule, and you move closer to both the law and your customers' trust. In Level Marketing's free audit we review your lead forms and funnel and show where data gets lost or over-collected; finalise the legal wording with a lawyer.

## More on this topic

- [Customer database and personal data in Uzbekistan: a guide](/en/blog/customer-database-personal-data-uzbekistan/)
- [Meta Pixel and Conversions API: 2026 setup guide and changes](/en/blog/meta-pixel-and-conversions-api/)
- [Collecting leads with a Telegram bot: a guide for business](/en/blog/telegram-bot-for-leads/)
