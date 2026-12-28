---
title: Tahrirchi: checking Uzbek text, and why it leads to Tilmoch
description: What Tahrirchi is, why tahrirchi.uz now redirects to Tilmoch, and a routine, table and ChatGPT prompt for checking Uzbek ad copy before you publish it.
date: 2026-12-12
slug: tahrirchi-for-business
type: article
tags: tahrirchi, Uzbek spell check, Tilmoch, Uzbek translation, ad copy
key: tahrirchi-biznes-uchun
rubric: biznes
---

Tahrirchi is the name of an Uzbekistan company (Tahrirchi MCHJ) that builds AI tools for the Uzbek language. As of December 2026 the address tahrirchi.uz redirects to the service Tilmoch (tilmoch.ai), so the customer-facing product now lives under the Tilmoch name. Below: what it does according to public sources, how to check Uzbek text for a business in Tashkent, and where a human is still required.

## Tahrirchi and Tilmoch: what exists today

The name Tahrirchi is tied to editing Uzbek text; later the same team launched the translator Tilmoch. That is why people search "tahrirchi uz", "tahrirchi translator" and "tahrirchi bot" and land in the same place.

What we checked ourselves: opening tahrirchi.uz returns a permanent redirect (301) to tilmoch.ai. The tilmoch.ai site itself blocks automated requests, so we could not read its plans from there. The App Store page of the Tilmoch app (copyright holder: Tahrirchi MCHJ) lists:

- text translation with history;
- translation of PDF and DOCX files up to 10 MB with layout kept, exported as DOCX;
- "Sayqal", a polishing step that makes a translation sound more natural;
- a keyboard for Uzbek (old Latin, Cyrillic, new Latin), Russian and English, with autocorrect that works offline;
- voice input.

The app is shown as free in the App Store. We could not confirm a Word add-in, a Telegram bot, an API or a separate spell-check page: ask on tilmoch.ai or the team before you rely on them. Take prices from there too; we have no official figure.

Sources: [tahrirchi.uz redirect](https://tahrirchi.uz), [Tilmoch App Store page](https://apps.apple.com/uy/app/tilmoch/id6739621237).

## Tahrirchi bot and Word: how to check they exist

People often search "tahrirchi word" and "tahrirchi bot". A three-step check:

1. Open the official site and look for an "Integrations" or "API" section.
2. Open a Telegram bot only through a link from that site; look-alike bots may belong to someone else.
3. A Word add-in should be listed in Microsoft AppSource under the developer's name.

If no such link exists, assume the feature does not exist and use the free app or the method below.

## How to check Uzbek ad copy before publishing

The job has two parts: spelling and style. A tool finds a misspelling but cannot tell whether a sentence sells. The routine:

1. Write the text (or draft it with AI; how to ask is in [How to write prompts: role, context, task and format](/en/blog/how-to-write-prompts/)).
2. Run spelling and punctuation through an automatic tool.
3. Check prices, phone numbers, addresses, dates and the brand name by hand against the source document.
4. Read the text aloud: wherever you stumble, the style is off.

### A proofreading prompt for ChatGPT or Gemini

```
You are a proofreader of Uzbek. Check the ad text below in Latin script.
Fix only spelling, punctuation and grammar. Do not change meaning, prices,
numbers, brand names or personal names. Answer as a table:
"error — correction — reason". Then output the corrected text in full.
Text: ...
```

The line "do not change prices and numbers" matters: models sometimes "improve" a deadline or an amount.

## Tilmoch, general AI and a human editor: which for what

The table shows a general principle by task, not the result of a head-to-head test. Try it on your own texts.

| Task | Dedicated Uzbek tool | ChatGPT / Gemini | Human editor |
|---|---|---|---|
| Spelling, punctuation | Fast, one rule set | Good, but may differ from run to run | Most reliable |
| Cyrillic and Latin | Keyboard and file translation exist | In a long file some text may be dropped | Only for hard cases |
| Russian to Uzbek | The service's main task | Works, style must be specified | Needed for a commercial offer |
| Style and tone | Limited | Controlled by the prompt | Strongest |
| Terms and names | Good with a glossary | You list them in the prompt | Knows the brand rules |
| Confidential text | Read the policy | Read the policy | NDA |

## Illustrative example: one post, three errors

Illustrative example. A learning centre prepares a post: "The English course starts on 1 March. The first lesson is free. Tap the link to enrol." In the Uzbek version the check found three things:

| Error | What it looked like | Fix |
|---|---|---|
| Suffix | A stray apostrophe in "1 mart’dan" | "1 martdan" |
| Price | The post says 350,000, the price list says 390,000 soums | One number, taken from the source document |
| Mixed script | One word typed with a Cyrillic letter, so search cannot find it | Latin only |

A program catches the first and third; only you catch the second. In advertising the second one costs the most: a person arrives expecting 350,000 soums and hears 390,000.

## From Level Marketing's experience: ad copy and trust

Level Marketing is a marketing agency in Tashkent: we are 3 years old, with 25+ specialists, more than 200 projects and over $700,000 of ad budgets managed in Meta accounts. Average figures across our ad accounts: in education a lead-form lead costs about $1.59 (Tashkent $1.27, regions $2.13), and language schools usually see $2-4.

A practical rule follows. Illustrative arithmetic: at $2 per lead, 100 leads cost $200; if an error or a wrong price in the copy makes every tenth person lose trust, that is roughly $20 lost per 100 leads. So before publishing we advise checking three things: the numbers, the link and the first sentence. Read ad copy aloud and show it to two people.

We have also studied about 3,000 of our own ad videos, transcribed them and compared hook rate, hold rate and lead cost, which is why we pay particular attention to the first line of an ad. In education a free first step (a trial lesson or master class) makes leads several times cheaper, so open the post with that offer.

We have a separate article on choosing the ad language: [Which language should your ads use: Uzbek, Russian or both](/en/blog/ad-language-uzbek-or-russian/). If you want a free audit of your copy and ads, [leave a request](/en/request/): we reply to a lead within 30 minutes.

## Tahrirchi translate: moving a document from Cyrillic to Latin

Many companies keep old contracts, price lists and charters in Cyrillic. The routine for converting to Latin:

1. Copy the document and leave the original untouched.
2. Convert the text to Latin and check that the letters o‘, g‘ and the glottal stop came through correctly.
3. Compare personal names, company names and tax ID numbers with the original.
4. Before saving as PDF, make sure tables and page numbers did not break.

How Latin and Cyrillic queries differ in search is covered in [Uzbek search: Latin, Cyrillic and Russian-language queries](/en/blog/uzbek-search-latin-cyrillic/).

## Checking a commercial offer

In a commercial offer an error damages trust more than price. Checklist:

- the client company name and the manager's name are spelt correctly;
- price, VAT and deadline are given in one format;
- the amount in figures and in words match;
- the form of address is consistent through the whole document;
- abbreviations are spelt out at first use.

On splitting the work between machine and human see [Will AI replace copywriters? What changes and what to pay](/en/blog/will-ai-replace-copywriters/): a machine may draft, but responsibility for the result stays with a person.

## Limits and privacy

- Brand names, terms and personal names may be "corrected" wrongly: review the list of changes.
- Dialect and colloquial words you left on purpose may be replaced by rule.
- If the text contains a contract, a customer database or personal data, read the service's privacy policy before uploading it. Safer: temporarily replace names with "Client-1" and "Price-A".
- The App Store listing of Tilmoch says the developer collects user content and identifiers (Apple has not verified these labels).

For a general method of testing other AI services in Uzbek, see [Uzbek language AI services: what works and how to test it](/en/blog/uzbek-language-ai-services/).

## Questions and answers

### Is Tahrirchi free?

The Tilmoch app is shown as free in the App Store. We found no public price for corporate solutions or the API: ask on tilmoch.ai or the team.

### What is the Tahrirchi translator?

The translator from the Tahrirchi team is called Tilmoch. According to its App Store description it translates text as well as PDF and DOCX files.

### Is there a Tahrirchi bot or a Word add-in?

We could not confirm either. Use only links from the official site and do not send text to look-alike bots.

### Is checking in ChatGPT enough?

For an ordinary post, yes, if the prompt forbids changing meaning and you compare the numbers yourself. For a contract or medical text you need a human editor.

## Conclusion

The Tahrirchi name is now tied to Tilmoch, so check the current features and plans on tilmoch.ai before deciding. For ad copy the routine matters more than the tool: a program checks spelling, you check numbers and meaning. If you want your copy and ads reviewed, book a free audit with Level Marketing.

## More on this topic

- [Uzbek language AI services: what works and how to test it](/en/blog/uzbek-language-ai-services/)
- [How to write prompts: role, context, task and format](/en/blog/how-to-write-prompts/)
- [Will AI replace copywriters? What changes and what to pay](/en/blog/will-ai-replace-copywriters/)
