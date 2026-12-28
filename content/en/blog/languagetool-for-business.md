---
title: LanguageTool explained: free vs Premium, languages and privacy
description: What LanguageTool is, whether Uzbek is supported, free vs Premium limits, the Chrome extension, self-hosting and a worked example for an 18-page proposal.
date: 2026-12-13
slug: languagetool-for-business
type: article
tags: LanguageTool, grammar checker, spelling, AI tools, business
key: languagetool-biznes-uchun
rubric: biznes
---

LanguageTool is a service that finds spelling, grammar, punctuation and style mistakes in text. It runs as a browser extension, a Word and Google Docs add-on, a desktop app and a simple online editor. As of December 2026 its official language list includes Russian and English, and does not include Uzbek.

## What LanguageTool is and who makes it

The core of LanguageTool is an open-source project. The [home page](https://languagetool.org/) calls it an AI-based grammar checker and says it covers more than 30 languages. The code sits on GitHub under the [LGPL 2.1 licence](https://github.com/languagetool-org/languagetool), so it can be studied and run on your own machine.

Checking happens while you type: a mistake is underlined and a fix is suggested next to it. That resembles Grammarly, but the language set differs. LanguageTool is stronger in European languages, Russian included.

## Does LanguageTool support Uzbek

The official [supported languages page](https://dev.languagetool.org/languages) does not list Uzbek. The footer of the home page names English, German, Spanish, Dutch, French, Russian, Italian, Catalan, Portuguese, Ukrainian and Polish.

Russian appears with spell checking, 892 XML rules and 20 Java rules. For a business in Uzbekistan the result is:

| Language | In the official list | Use it for |
|---|---|---|
| Russian | yes | ad copy, commercial proposals, letters to clients |
| English | yes | letters to suppliers, website text |
| Uzbek | not listed | needs another way of checking |

For Uzbek text do not rely on the service: an extension may underline Uzbek words as errors or stay silent. How to check Uzbek with AI is covered in [ChatGPT in Uzbek](/en/blog/chatgpt-in-uzbek/) and [AI translation for business](/en/blog/ai-translation-for-business/).

## LanguageTool price: free and Premium

The official [Premium page](https://languagetool.org/premium) as of December 2026 shows no amounts. It lists only billing periods (1, 3, 12 and 24 months), prices including VAT, and payment by PayPal or credit card. Check the sums on that page; no invented numbers are given here. Whether payment works from Uzbekistan cannot be promised, so read the official terms before buying.

The differences between plans are clear:

| Feature | Free | Premium |
|---|---|---|
| Limit per text field | 2,000 characters | 150,000 characters |
| AI rephrasing | 3 per day | unlimited |
| Extra checks | none | 20,000+ (English, German, French, Spanish, Dutch, Polish, Portuguese) |
| Style Guide | no | yes |

A separate Teams plan adds user management, a shared style guide and a shared dictionary; its price is not shown. Subscriptions renew automatically, can be cancelled at any time, and a 14-day money-back guarantee is stated.

One detail: Russian is not among the languages named for the 20,000+ extra checks. For Russian the free version covers basic spelling and grammar, while Premium raises the text size and the rephrasing limit.

## LanguageTool Chrome extension: where it works

There are extensions for [Chrome](https://chromewebstore.google.com/detail/ai-grammar-checker-paraph/oldceeleldhonbafppcapldpdifcinji) and Edge, add-ons for Gmail and Apple Mail, plugins for Google Docs and Word, apps for Windows and Mac, and an iOS app. Once installed, the extension checks text in Gmail, CRM comment boxes, a website admin panel and social network fields.

Setup:

1. Install the extension from the Chrome Web Store.
2. Leave language detection on automatic: it tells Russian from English by itself.
3. Write, then click the underlined spots: red is spelling, blue is style.
4. Add brand names, product models and prices to the dictionary, or the tool flags them every time.

## Three business uses

### 1. Russian ad copy

Write a Russian ad text for Instagram or Telegram directly in the browser with the extension. A short text of 500–700 characters fits the free limit. For ad formulas see [how to write ad copy](/en/blog/how-to-write-ad-copy/). Write first, check second: a mistake in a price or address erodes trust.

### 2. A letter to a supplier in English

Grammar slips in a letter to a Chinese or Turkish supplier do not change the meaning, but they make the company look careless. Run the letter through LanguageTool, then adjust the tone with an AI assistant. Ready phrasings: [prompts for translation](/en/blog/prompts-for-translation/).

### 3. Checking a proposal before sending

An 18-page commercial proposal needs a full check, and the free limit is 2,000 characters per field. Here is the arithmetic.

## Worked example: an 18-page proposal

Illustrative example: 18 pages, about 1,800 characters per page.

| Item | Value |
|---|---|
| Total characters | 18 × 1,800 = 32,400 |
| Free limit per field | 2,000 |
| Chunks | 32,400 / 2,000 = 16.2, so 17 chunks |
| Premium limit | 150,000, the proposal fits at once |

With a Word or Google Docs plug-in the whole document is checked and this calculation may not be needed: read the limits of each add-on on its own page. If you send 3–4 proposals a year, checking in 17 chunks costs less than a subscription. If you send 5 proposals a week, Premium or Teams makes sense.

## From Level Marketing's experience: copy that gets read to the end

Level Marketing is a marketing agency in Tashkent: three years in business, more than 200 projects, 25+ specialists, and more than $700,000 in ad budgets managed in Meta ad accounts. Ad copy and replies to leads are part of that work, and the rule is simple: a spell checker removes errors but does not make an offer strong.

Averages across our ad accounts (lead-form ads, not sales):

| Niche | Average cost per lead |
|---|---|
| Education | $1.59 |
| Clinics and medicine | $0.49 |
| B2B and production | $1.89 |

In language schools a lead usually costs $2–4, and a free first step (a trial lesson, a master class) makes leads several times cheaper. The practical rule for a copywriter: the result is decided not by missing commas but by the offer itself, such as a free trial lesson. Run the spell check as the last step, not the first.

The second rule is about leads. We reply to a lead within 30 minutes, and that reply should be free of mistakes too. Prepare reply templates, check them once, and add your brand and plan names to the dictionary.

For an education example see the [Express School driving school case](/en/blog/case-express-school-driving-school/). For a free audit of your ads and copy, [leave a request](/en/request/).

## Privacy: where your text goes

Under the [privacy policy](https://languagetool.org/privacy/) the browser extension may collect the content and metadata of the websites you visit, and the desktop app the text in the applications you connect. The home page says the browser add-on does not store text, while text typed in the online editor is saved and available on all your devices. The company states it does not use user text to train its language models. Where the text is processed is not specified in the policy.

Practical rule: do not send a client's passport data, deal amounts, contract text or passwords to a cloud checker. If you must check such text, replace the values with "XXX".

## Self-hosting

Because the core is open source, LanguageTool can run on your own server. The [official guide](https://dev.languagetool.org/http-server) needs Java 8 or newer: you unpack the archive and start the server on port 8081. Limits: AI-based rules do not work on a self-hosted server, they are cloud-only, and the Windows app does not work with one. For a small business without an IT person this is hard, but with many confidential texts it is worth considering.

## LanguageTool vs Grammarly: a neutral comparison

| Criterion | LanguageTool | Grammarly |
|---|---|---|
| Open source | core is open (LGPL 2.1) | check the official page |
| Self-hosting | possible (without AI rules) | check the official page |
| Languages | 30+, Russian included | see the official list |
| Uzbek | not in the official list | see the official list |

Details on Grammarly plans and limits: [Grammarly for business](/en/blog/grammarly-for-business/). Choose by your working languages, not by Uzbek: with mostly Russian text start with LanguageTool, with mostly English test both on the same text. If you need translation, read [DeepL for business](/en/blog/deepl-for-business/).

## LanguageTool desktop and GitHub

People searching "LanguageTool desktop" mean two things. One is the official app for Windows and Mac, which checks text in other programs such as Word and mail clients. The other is the open code on GitHub, for developers who connect checking to a server or to LibreOffice. A business owner usually needs the first.

## Questions and answers

### Is LanguageTool free?

Yes, basic checking is free: up to 2,000 characters per field and 3 AI rephrasings a day. Large texts and unlimited rephrasing need Premium; see the official page for the price.

### Does LanguageTool check Uzbek text?

Uzbek is not in the official language list, so do not count on it. Have an Uzbek text checked by a person or with AI, starting with a short sample.

### LanguageTool or Grammarly: which is better?

There is no single answer: Russian is officially listed for LanguageTool. The choice depends on your working languages, budget and privacy needs.

### Is it safe to paste client text into LanguageTool?

Do not paste confidential data such as deal amounts, passports or passwords. The policy does not say exactly where text is processed, so replace sensitive parts before checking.

## Conclusion

LanguageTool is a useful second pair of eyes for Russian and English ads, letters and proposals. The official list does not show Uzbek, and confidential text should be sent with care. To see how strong your ad copy really is, use Level Marketing's free audit.

## More on this topic

- [Grammarly for business: plans, AI detector and limits](/en/blog/grammarly-for-business/)
- [DeepL for business: Uzbek support, pricing and file translation](/en/blog/deepl-for-business/)
- [AI translation for business: Uzbek, Russian and English texts](/en/blog/ai-translation-for-business/)
