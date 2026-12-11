---
title: Prompts for translation: 25 ready prompts for uz, ru, en texts
description: Prompts for translation between Uzbek, Russian and English: 25 copyable prompts for ads, menus, product cards, subtitles and checks, plus an Uzbek AI error table.
date: 2026-12-12
slug: prompts-for-translation
type: article
tags: prompts, translation, ChatGPT, Uzbek language, localisation
key: tarjima-uchun-promptlar
rubric: biznes
---

A translation prompt is an instruction that tells an AI which language to translate into, in what tone, with which terms and in what format. A good prompt fixes four things: who reads it, which tone, which terms must not change and how the result should look. Below are 25 ready prompts.

## How to write a prompt for translation

A bare "translate" command usually gives a word-for-word result. A good prompt has five parts: role, reader, tone, locked terms, format. The general rules are in [How to write prompts: role, context, task and format](/en/blog/how-to-write-prompts/); here we apply them to translation.

In the prompts, replace the text in `[brackets]` with your own details. All prompts work for any pair of uz, ru and en: just swap the languages.

## Prompts for translating text: plain and tone-adapted

- **1.** Translate the text from [Russian] into [Uzbek] (Latin script). Keep the meaning and write natural spoken language. Output only the translation.
- **2.** Translate the text and keep the structure of the original: paragraphs, lists, headings. Do not change numbers, dates or prices.
- **3.** Translate in a formal tone, using the polite form of address. Reader: [client / partner / government body]. Avoid calques from Russian.
- **4.** Translate in a friendly tone with short sentences. Reader: [young customer]. No unnecessary formality.
- **5.** Make the translation about 20 percent shorter than the original, but keep the price, terms and conditions.

## Prompts for terms and brand tone

- **6.** Use this glossary strictly: [source term = target term, ...]. Do not change terms outside the glossary and list them at the end.
- **7.** Write to this brand tone: [3 qualities, for example: simple, warm, precise]. Banned words: [list]. Check the translation against this description.
- **8.** Do not translate or alter brand, product or person names. Translate only the explanatory text.
- **9.** Write units and money in the local form: so‘m, kg, m². Do not convert anything, only adapt the notation.
- **10.** Before translating, ask me up to 3 clarifying questions (who reads, tone, terms). Wait for my answer and only then translate.

For a one-page description of your tone see [Brand tone of voice: a one-page guide for small businesses](/en/blog/brand-tone-of-voice/): it supplies the input for prompt 7.

## Prompts for localising ad copy

An ad is not translated, it is localised: the meaning and feeling stay, but the phrasing sounds natural in the new language.

- **11.** Localise this ad copy from [Russian] into Uzbek, not word for word. Keep the meaning and the offer, restructure the sentences for Uzbek.
- **12.** Write 3 headline options for this ad in Uzbek: short, as a question, with a number. Each up to 45 characters.
- **13.** For the final call to action use only a phrase like "go to the link" or "leave a request". Do not ask people to write a code word in the comments.
- **14.** Translate the Instagram caption into [Uzbek]: the main benefit in the first line, the link and 3 hashtags at the end.
- **15.** Translate the Telegram post into Uzbek: bold headline, 4 short paragraphs, contact at the end.

Choosing the ad language is a separate question: [Which language should your ads use: Uzbek, Russian or both](/en/blog/ad-language-uzbek-or-russian/).

## Business texts: product card, menu, email, contract

- **16.** Translate the product card into [Uzbek]: name, 5 features, packaging, warranty. Do not change technical parameters.
- **17.** Translate the menu: keep dish names, add one short note in brackets. Do not add anything about allergens yourself.
- **18.** Translate into Uzbek my reply to a client, written in [Russian], politely and clearly. Do not add promises or prices.
- **19.** Translate the price list as a table. Do not change column order, numbers or units.
- **20.** Translate the contract text into plain language for understanding only and mark the difficult places. This is a draft: a lawyer will review it.

## Prompts for checking a translation

- **21.** Translate the translation back into the source language (back-translation) and list the differences: meaning, numbers, tone.
- **22.** Find translation errors in 4 categories: meaning, term, grammar, tone. Give a corrected version for each.
- **23.** Check the text for Cyrillic letters, mixed scripts and inconsistent apostrophes. Latin script only, and o‘ and g‘ with one and the same character.
- **24.** Compare the two translation variants. Which is more natural and why? Rate each out of 10 as a text a client will read.
- **25.** Translate the video subtitles into [Uzbek]: up to 42 characters per line, no more than 2 lines per subtitle, keep the timecodes.

## Typical AI mistakes in Uzbek translation

| Mistake | Example | How to fix |
|---|---|---|
| Mixed scripts | Cyrillic letters left inside a Latin text | prompt 23, or a text search |
| Apostrophe variants | o‘, o', oʻ are different characters | pick one and demand it at the end of the prompt |
| Calque from Russian | skidka, zakaz, dostavka instead of chegirma, buyurtma, yetkazib berish | glossary |
| Formal vs informal "you" | siz and sen mixed in one text | fix the address form in prompt 3 |
| Numbers and units | a price or date shifts | prompts 2 and 9, then a human check |
| Word-for-word ads | grammatical but unnatural | prompt 11 and a native speaker |

Comparing services: [Google Translate for Uzbek: quality, errors and a check routine](/en/blog/google-translate-uzbek-language/) and [DeepL for business: Uzbek support, pricing and file translation](/en/blog/deepl-for-business/).

## Three layers of checking (illustrative example)

An illustrative example for a product card with 120 words and 8 numbers.

1. The AI translates: a few minutes.
2. Back-translation with prompt 21: a few more minutes, and the 8 numbers are compared.
3. A native speaker reads the 120 words: about 10 minutes.

In total 15–20 minutes. The cost of a mistake counts too: a wrong price or size that reaches a customer costs more than the translation. That is why checking numbers and terms is mandatory.

## From Level Marketing's experience: translation is reply speed and trust

We are a marketing agency in Tashkent: 3 years in business, 25+ specialists, 30+ brands that trust us, and more than $600,000 of ad budgets managed in Meta ad accounts. We have also studied ad videos at scale: we transcribed about 3,000 of our own and compared hook rate, hold rate and lead cost.

Two rules for translation follow:

- **Judge ad language by numbers.** For the same offer in Uzbek and Russian, change only the language and keep everything else identical. Then compare hook rate, hold rate and cost per lead. The argument "which one looks nicer" settles nothing here.
- **Reply to a client in the client's language.** Our standard is to reply to a lead within 30 minutes. If a reply has to be translated, use prompt 18 as a draft, but let a person read it before sending: the AI must not add prices or promises.

| Situation | Role of AI | Role of the human |
|---|---|---|
| Ad headline | 3 variants | choice and number check |
| Reply to a client | draft | reading, price and promise check |
| Menu, product card | translation | term and unit check |

If you want a second look at your ad copy, [request a free audit](/en/request/): we will show how to compare the Uzbek and Russian versions by numbers.

## Privacy and reliability

Texts you paste into a translator go to an outside service. Hide or replace contracts, price terms, personal data and phone numbers with [brackets]. The rules: [AI and data privacy: what never to paste and which plan to use](/en/blog/ai-data-privacy/). AI sometimes invents meaning to fill a gap: see [AI hallucinations: why AI invents facts and how to check them](/en/blog/ai-hallucinations/).

## When a human translator or notary is mandatory

- Contracts, court and government documents: the receiving organisation may require a certified or notarised translation; ask it first.
- Medical, legal and safety instructions: a mistake is expensive.
- A major ad campaign or a brand slogan: have a native speaker and a copywriter review it.
- Documents that must be certified with a stamp.

AI helps with drafts and urgent tasks: internal emails, a draft product card, a first version of subtitles.

## Questions and answers

### Which AI translates best?

There is no single answer: general chat assistants, DeepL and Google Translate handle Uzbek at different levels. Before choosing, run one paragraph through all three and show the results to a native speaker.

### Can I translate with ChatGPT?

Yes, as a draft. Give the reader, tone and terms in the prompt, then check with prompts 21 and 23. An important document should not go out on AI translation alone.

### Does the language of the prompt matter?

Usually not; clarity matters. Whatever the prompt language, state the script (Latin) and tone you need.

### How do I check an AI translation?

Three steps: back-translation, comparing numbers and terms, reading by a native speaker. For ads, add a test by numbers.

## Conclusion

Translation prompts save time but do not remove responsibility. Save the 25 prompts, prepare a glossary and a tone guide, and let a person check the numbers. For ad copy, use Level Marketing's free audit.

## More on this topic

- [AI translation for business: Uzbek, Russian and English texts](/en/blog/ai-translation-for-business/)
- [DeepL for business: Uzbek support, pricing and file translation](/en/blog/deepl-for-business/)
- [Google Translate for Uzbek: quality, errors and a check routine](/en/blog/google-translate-uzbek-language/)
