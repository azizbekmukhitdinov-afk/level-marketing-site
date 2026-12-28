---
title: Fish Audio explained: text to speech, cloning, price, consent
description: What Fish Audio is, plans as of December 2026, Russian and Uzbek quality, consent for voice cloning and 3 business uses: ad voice-over, training, IVR.
date: 2026-12-11
slug: fish-audio-for-business
type: article
tags: Fish Audio, text to speech, voice cloning, AI voice, ad voice-over
key: fish-audio-biznes-uchun
rubric: video
---

Fish Audio is an AI service that turns text into speech (text-to-speech) and can clone a voice: it has a library of ready voices, uploading your own voice and an API. For a business it is useful as a quick draft voice-over for ads and training videos. The weak spot is Uzbek: we found no confirming language list in the official documents, so you will have to test it yourself.

## What Fish Audio is

Fish Audio (fish.audio) is a voice-generation platform: a web app, a voice library and an API for developers (docs.fish.audio). You write text, pick a voice or clone your own from a short sample, and the service returns an audio file. People often search "fish audio ai": it is the same service.

According to the official documentation as of December 2026, the recommended main TTS model is s3-pro; s3-pro-free, s2.1-pro, s2-pro and drama-3 are also listed. The older s1 model is marked deprecated and will be retired on 31 December 2026. If you have an integration, the model needs updating.

Also look at the alternatives: [ElevenLabs](/en/blog/elevenlabs-for-business/) and [Murf AI](/en/blog/murf-ai-for-business/). General rules for ads are in [AI voice-over and dubbing in ads](/en/blog/ai-voiceover-ads/).

## Fish Audio pricing as of December 2026

Fish Audio pricing is tied to monthly credits. Data from fish.audio/pricing:

| Plan | Price | Credits per month | Generation time | Characters per generation |
|---|---|---|---|---|
| Free | $0 | 8,000 | up to ≈ 7 minutes | 500 |
| Plus | $11/month ($132/year) | 250,000 | up to 200 minutes | 15,000 |
| Pro | $75/month ($900/year) | 2,000,000 | up to 1,620 minutes | 30,000 |
| Max | $749/month ($8,988/year) | 25,000,000 | up to 20,000 minutes | not listed |

According to the page, a minute of generation costs about 1,250 credits, and counting is by UTF-8 bytes: 1 byte = 1 credit. The API is paid separately on a pay-as-you-go basis, with prices in docs.fish.audio.

**Commercial-use warning.** The plan table lists "Commercial use" even for Free, but the FAQ says free users may use the output only for personal, non-commercial projects. The page contradicts itself, so read the terms before publishing an ad, and for peace of mind take Plus or higher.

## How to count the cost of Fish Audio

Credits are counted in bytes, so language matters: Uzbek text in Latin script (a letter is 1 byte, the apostrophes ‘ and ’ are 3 bytes each) and Russian text in Cyrillic (a letter is 2 bytes) spend different numbers of credits at the same length. This is our own inference from the rule on the official page; test it on your own text.

An illustrative calculation (using the 1,250 credits per minute rule, approximate):

| Task | Volume | Credits |
|---|---|---|
| 30-second ad draft | 0.5 minute | ≈ 625 |
| 5 versions of one video | 2.5 minutes | ≈ 3,125 |
| Free plan (8,000 credits) | ≈ 6 minutes | 2 videos × 5 versions plus a reserve |
| Plus plan (250,000 credits) | ≈ 200 minutes | ≈ 60 videos of 30 s × 5 versions a month |

Conclusion: the free plan is enough to test, while a team making videos every week needs Plus. Count only the price of a "usable version": the first attempt rarely fits.

## Fish Audio in Russian and Uzbek

For the old s1 model the official documentation names 13 languages, including Russian (English, Chinese, Japanese, German, French, Spanish, Korean, Arabic, Russian, Dutch, Italian, Polish, Portuguese). Judge Russian quality by ear: in the voice library you can search for ready options such as a calm female voice.

About Uzbek: it is not on the s1 list. For the newer models (s2.1-pro, s3-pro) we found no full language list in the official documents. The library has voices labelled Uzbek, but they were uploaded by users, which is not official confirmation. So we do not guarantee Uzbek quality: voice your own text (with numbers, names and the letters o‘ and g‘) for 20–30 seconds and let a native speaker listen.

A quick checklist:

- are numbers and prices read correctly ("1 250 000 so‘m");
- do o‘, g‘, sh, ch, ng sound clear;
- are stress and pauses natural;
- are the company name and personal names intact.

## Voice cloning and consent

Fish Audio clones a voice from a short sample (instant clone), and the documentation separately lists a "Professional Voice Clone" (cloning a real, verified voice at studio quality). For the exact sample length and verification steps read the docs.fish.audio pages.

The business rule is simple: **clone only your own voice or the voice of a person who gave written consent.** So:

- for a presenter's or employee's voice, draw up a written agreement stating term, platforms and purpose;
- do not use the voice of a celebrity, blogger or competitor;
- a "call" in the voice of a director or bank employee is fraud: [Deepfake fraud against businesses: fake director calls](/en/blog/deepfake-fraud-business/).

In Uzbekistan a voice also counts as personal data, and processing it requires consent ([lex.uz](https://lex.uz/docs/4396419)). For a specific case consult a lawyer; more in [AI and the law in Uzbekistan](/en/blog/ai-law-uzbekistan-business/).

## Fish Audio workflow in 5 steps

1. Create a free account and check that login works.
2. Prepare the text: write numbers and abbreviations in words, keep sentences short.
3. Pick 3–4 voices, make 20–30 second tests, and listen to Uzbek text separately.
4. Save the good version and record the settings (voice, speed) so the next video sounds the same.
5. For ads and commercial work move to a paid plan and re-read the terms.

## 3 business uses with ready examples

### 1. Draft voice-over for an ad

Goal: hear how the text sounds before filming and agree it with the client. Sample text (illustrative): "A new coffee shop opened in Tashkent. The first 50 guests get a free latte. Address and time in the link." Voice it with three voices and time it in seconds. For the final video a real announcer's voice is better than the draft, especially in Uzbek.

### 2. Voicing a training video

A five-minute instruction for staff: a separate text per slide, one voice. Rule: one generation, one thought (200–400 characters); spell out numbers and abbreviations ("so‘m", not "UZS"). The cost of a mistake is low here, so an AI voice makes sense.

### 3. IVR greeting

A 15–20 second greeting for the company phone. It is made once and works for a long time, so check quality strictly and listen to the Russian and Uzbek versions separately. For call analysis see [AI call analysis](/en/blog/ai-call-analysis/).

A universal template: "[Text]. Tone: warm, confident. Pace: medium. Numbers in words."

## From Level Marketing's experience: how voice works in ads

Level Marketing is a marketing agency in Tashkent: 3 years in the market, 25+ specialists (targeting, SMM, video, analytics), more than 200 projects and over $700,000 of ad budgets managed in Meta accounts. We transcribed about 3,000 of our own ad videos and compared hook rate, hold rate and lead cost. Our advice follows: the viewer leaves in the first seconds, so a clear voice and a strong first sentence matter more than whether the voice is "expensive" or "cheap".

How this applies to an AI voice (our suggestions):

- for a draft, an AI voice is fast and cheap: you hear the script before filming;
- in the final ad, live natural speech probably raises trust, especially in the local language; test it on your own audience;
- compare versions in an A/B test: the same offer, two voices, the same budget;
- to ship fast, approve the text and voice on day one. We produce Reels in 48 hours.

We present the report to the client in person at their office, and our specialists' bonus depends on the client renewing, so we work for results, not for a "new tool".

| Task | Voice recommendation |
|---|---|
| Internal training | AI voice |
| Ad draft | AI voice |
| Mass ad in Uzbek | announcer or a carefully tested AI voice |
| Expert or doctor | their own real voice |

Our organic video experience: [iTOPS case: 6 million organic views in 3 months](/en/blog/case-itops/). We can choose the voice that fits your ads together: [leave a request](/en/request/) for a free audit.

## Privacy and limits

Text and the voice sample are sent to Fish Audio's servers. Do not enter confidential contracts, price lists or personal data: [AI and data privacy](/en/blog/ai-data-privacy/).

Limits: on Free you get 500 characters at a time, so long text must be split; intonation may drift in long text; local names and abbreviations get misread; and we found no confirmation on official pages that sign-up and payment work from Uzbekistan, so test on Free first.

## Questions and answers

### Is Fish Audio free?

There is a Free plan: 8,000 credits a month (up to ≈ 7 minutes) and 500 characters at a time. But per the FAQ the free output is for non-commercial use only, so take a paid plan for ads.

### Does Fish Audio know Uzbek?

We found no official confirmation. The library has voices labelled Uzbek, but test the quality yourself and let a native speaker listen.

### Is voice cloning legal?

Only for your own voice or a person's voice with written consent. Cloning someone else's voice without permission leads to fraud and rights violations.

### Which is better: Fish Audio or ElevenLabs?

Voice the same text in both, compare by ear and calculate the price of a usable version. There is no universal winner.

## Conclusion

Fish Audio is handy for ad drafts, training and IVR, but you must test Uzbek quality yourself, and cloning is acceptable only with consent. Start with a small test: one text, three voices, the price of a usable version. To choose the right voice and ad format, use Level Marketing's free audit.

## More on this topic

- [ElevenLabs for business: voiceover, dubbing and voice cloning](/en/blog/elevenlabs-for-business/)
- [Murf AI review: voice-overs, languages and ElevenLabs](/en/blog/murf-ai-for-business/)
- [AI voice-over and dubbing in ads: what works in Uzbek](/en/blog/ai-voiceover-ads/)
