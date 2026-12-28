---
title: Uzbek text to speech: which services read Uzbek, and a test
description: Uzbek text to speech as of December 2026: Narakeet, ElevenLabs, Muxlisa, Azure and TTSMaker, how to prepare the text, and a 60-word test script to try.
date: 2026-12-12
slug: uzbek-text-to-speech
type: article
tags: uzbek text to speech, uzbek tts, narakeet, elevenlabs, voice-over
key: ozbekcha-matnni-ovozga-aylantirish
rubric: video
---

Uzbek text to speech (TTS) turns written text into a synthetic voice that reads it in Uzbek. As of December 2026, services that read Uzbek include Narakeet (five voices for Latin script), ElevenLabs (Eleven v4, five Uzbek voices), the local Muxlisa AI and Microsoft Azure. Quality varies with the text, so run the 60-word test script below yourself.

## Which services read Uzbek

We opened each service's official page and write only what we confirmed. Voice quality (naturalness, stress) cannot be judged from a page; your own listening test decides it.

| Service | Uzbek voices | Script | Free part |
|---|---|---|---|
| Narakeet | 5 Latin voices: Shavkat, Zulfiya, Dilnoza, Odina, Gulnora; plus multilingual ones | Latin only | 20 conversions, 1 KB audio script; no commercial use |
| ElevenLabs | 5 voices: Davronbek, Mirzaev, Asilbek, Sarhad Siz, Mirjalol (Eleven v4) | Latin | 10,000 credits a month, about 10 minutes |
| Muxlisa AI (UZINFOCOM) | Uzbek speech synthesis and recognition platform | check on the site | check on the site |
| Microsoft Azure Speech | language list shows "Uzbek (Latin, Uzbekistan)", code uz-UZ | Latin | check the voice list on the official page |
| TTSMaker | we could not confirm an Uzbek voice from the official page | — | try it |

Sources: [Narakeet](https://narakeet.com/languages/uzbek-text-to-speech), [ElevenLabs](https://elevenlabs.io/text-to-speech/uzbek), [Narakeet free-plan limits](https://www.narakeet.com/docs/pricing/), [Microsoft language list](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/language-support?tabs=tts), [UZINFOCOM: Muxlisa AI](https://uzinfocom.uz/news/481). We did not check Google Cloud or Yandex SpeechKit for this article, so we promise nothing about them.

## TTSMaker Uzbek: what we can say

"TTSMaker Uzbek" is searched often. We could not open ttsmaker.com's official page with an automated request, so we cannot confirm that an Uzbek voice exists. Third-party reviews call the service free and usable commercially, but that is a secondary source. Rule: look for "Uzbek" in the site's voice list, read the commercial-use terms yourself, and run the 60-word text before paying anything.

## Narakeet Uzbek: price and commercial rights

Narakeet sells minute packages rather than a subscription: 30, 300, 1,000, 2,500 and 10,000 minutes. In its official FAQ a $6 package is listed as 30 minutes, which is $0.20 per minute (as of December 2026). Audio made on a free account cannot be used commercially; buying any paid package makes the account commercial ([Narakeet rights page](https://www.narakeet.com/docs/usage-rights-copyright/)). Important: Narakeet's Uzbek voices read only Latin script, so transliterate any Cyrillic first.

### Worked example: voice-over for 12 Reels

Illustrative example: 12 Reels a month, each with 40 seconds of voice. 12 × 40 = 480 seconds = 8 minutes. At Narakeet's $0.20 per minute: 8 × 0.20 = **$1.60**, about 20,000 soums (exchange rate assumed at 12,500). Redo each clip twice and it is $3.20. Compared with a voice actor this is very cheap, but the naturalness differs: see the section below.

## How to prepare text for synthesis

Synthesis most often fails on numbers, abbreviations and Russian words. So convert the text into a "readable" form.

| In the text | Write for the voice |
|---|---|
| 6 000 so‘m | olti ming so‘m |
| 25% | yigirma besh foiz |
| 14:30 | o‘n to‘rt o‘ttiz |
| the year 2026 | ikki ming yigirma oltinchi yil |
| +998 90 123 45 67 | to‘qqiz yuz to‘qson sakkiz, to‘qson, bir yuz yigirma uch, qirq besh, oltmish yetti |
| CRM, SMM | spell as pronounced (si-ar-em, es-em-em) |

Use commas and full stops for pauses and keep sentences to 12–15 words. Write the mark in o‘ and g‘ with one and the same character: some services cannot read the other apostrophe, so pick one and convert the whole text to it. Check Russian and English names (brands, personal names) separately: models often read them by Uzbek rules.

## A 60-word test script

This text is built for a like-for-like test: it has numbers, a time, a price, a phone number and a long sentence. Give it to 2–3 services and judge the results by ear.

`Assalomu alaykum! Bizning o‘quv markazimizda yangi guruh yigirma beshinchi dekabrda ochiladi. Dars har kuni o‘n to‘rt o‘ttizda boshlanadi. Bir oylik to‘lov olti yuz ming so‘m, birinchi dars esa bepul. Joylar cheklangan, shuning uchun hoziroq ariza qoldiring. Savollar bo‘lsa, to‘qqiz yuz to‘qson sakkiz, to‘qson, bir yuz yigirma uch, qirq besh, oltmish yetti raqamiga qo‘ng‘iroq qiling. Sizni kutamiz!`

Scoring table (1 to 5):

| Criterion | Narakeet | ElevenLabs | Other |
|---|---|---|---|
| Numbers read correctly | | | |
| "o‘n to‘rt o‘ttiz" sounds natural | | | |
| Pauses | | | |
| Stress and intonation | | | |
| Fit for advertising | | | |

Fill in the table yourself: we do not name a "best", because voice quality is judged by ear.

## From Level Marketing's experience: check the Uzbek voice before the ad goes live

Level Marketing is a marketing agency in Tashkent: 3 years, more than 25 specialists (targeting, SMM, video, analytics), more than 200 projects, and over $700,000 of ad budgets managed in Meta ad accounts.

We transcribed about 3,000 of our own ad videos and compared them by hook rate, hold rate and lead cost. Our advice on voice: the most valuable part of an ad is its first seconds, so record the hook with a live, natural voice as well, and start using a synthetic voice in the proof and explanation parts. Test a hook spoken by a person (a presenter or the specialist themselves) against a synthetic one.

Second rule: let someone who knows Uzbek well listen to the voiced text. A voice that misreads a number or a price lowers trust in the ad. Also: the call to action in an ad is a lead form or a link, not "write a code word in the comments". We produce Reels in 48 hours, so this check has to be built into the working schedule.

Average lead cost across our ad accounts (Meta lead-form ads): education $1.59, medicine $0.49. A voice alone produces no separate result: lead cost is set by the offer, the hook and honest reporting. If you want us to look at the voice and text of your ads for free, [request an audit](/en/request/). On choosing a language: [Which language should your ads use: Uzbek, Russian or both](/en/blog/ad-language-uzbek-or-russian/).

## Use 1: voice-over for Reels

Steps: (1) write a 40-second script (about 90–100 words); (2) write numbers as words; (3) voice it in two services; (4) pick the more natural one and place it in CapCut. Add subtitles: many people watch without sound. On voice and dubbing in ads: [AI voice-over and dubbing in ads: what works in Uzbek](/en/blog/ai-voiceover-ads/).

## Use 2: auto-informer and on-hold voice (IVR)

For a phone greeting the text is short and permanent: "Assalomu alaykum, siz Level markaziga qo‘ng‘iroq qildingiz. Savdo bo‘limi uchun bir ni bosing, o‘qituvchi bilan bog‘lanish uchun ikki ni bosing". The voice never changes here, so doing it well once is enough. UZINFOCOM says Muxlisa AI can run in the cloud or on the customer's own infrastructure; that matters for strict data requirements such as banks and state bodies. Ask in advance what file format your phone exchange needs (usually WAV) and what the commercial terms are. On monitoring calls: [AI call analysis](/en/blog/ai-call-analysis/).

## Use 3: audio version of an article or training

Split a long text into 2–3 minute parts, each with its own title. Synthetic voice tires on long text: listening to one voice for more than 10 minutes is hard, so shorten the audio version and keep the key points. For staff training, voice the text and add 3 questions at the end of each lesson.

## When to hire a voice actor

| Situation | Decision |
|---|---|
| The main voice of an ad (the hook), TV, a big campaign | voice actor or the specialist |
| Internal training, IVR, short Reels | synthetic voice is enough |
| Emotional or humorous text | voice actor |
| Testing many fast variants | synthetic voice |

Rule: test with synthetic voice, and once a script wins, re-record it with an actor if you wish. That saves money.

## Voice cloning and consent

Do not clone another person's voice without their written consent: a voice is close to personal data and carries a risk of deception (deepfake). Cloning your own voice is your own decision, but read the service's terms and find out where the data is stored. On cloning services: [Fish Audio explained: text to speech, cloning, price, consent](/en/blog/fish-audio-for-business/) and [ElevenLabs for business: voiceover, dubbing and voice cloning](/en/blog/elevenlabs-for-business/). Do not upload confidential texts (contracts, client data) to cloud services.

## Questions and answers

### Does Narakeet read Uzbek?

Yes: the official page lists 5 Latin voices (Shavkat, Zulfiya, Dilnoza, Odina, Gulnora) and only Latin script is read. A free account is not for commercial use.

### Does TTSMaker have Uzbek?

We could not confirm it from the official page. Check the voice list on the site and the commercial-use terms.

### What is Muxlisa AI?

A platform for recognising and synthesising Uzbek speech, developed by UZINFOCOM. In January 2026 it reported 27,409 users and more than 1,000,000 requests. See muxlisa.uz for voices and prices.

### What if numbers are read wrongly?

Write numbers as words: "olti ming" instead of "6 000".

## Conclusion

Uzbek text to speech exists now, but it is not "perfect with one button". Write numbers as words, run the 60-word test in 2–3 services, read the commercial terms and compare the hook with a human voice. If you want to strengthen the voice and text of your ad videos, use Level Marketing's free audit.

## More on this topic

- [AI voice-over and dubbing in ads: what works in Uzbek](/en/blog/ai-voiceover-ads/)
- [ElevenLabs for business: voiceover, dubbing and voice cloning](/en/blog/elevenlabs-for-business/)
- [Uzbek language AI services: what works and how to test it](/en/blog/uzbek-language-ai-services/)
