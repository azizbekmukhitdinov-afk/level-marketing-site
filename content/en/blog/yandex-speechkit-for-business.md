---
title: Yandex SpeechKit explained: Uzbek speech, pricing and 3 uses
description: What Yandex SpeechKit is, whether it recognises and speaks Uzbek, billing units, a 500-call cost example and call-recording consent rules for a business.
date: 2026-12-12
slug: yandex-speechkit-for-business
type: article
tags: yandex speechkit, speech to text, text to speech, call analysis, uzbek language
key: yandex-speechkit-biznes-uchun
rubric: video
---

Yandex SpeechKit is Yandex's speech recognition (speech to text) and speech synthesis (text to speech) service, delivered through an API. According to the official documentation, Uzbek (uz-UZ) is supported for both recognition and synthesis. Billing is counted in seconds of audio and in characters of text.

Below: what SpeechKit does according to the docs, how the price is counted, a 500-call cost example and the question of consent to record a conversation.

## What Yandex SpeechKit is

SpeechKit is two services you connect by API. The first turns speech into text (STT): a call recording goes in, text comes out. The second turns text into voice (TTS): text goes in, audio comes out. It is not a finished app: usually a developer or integrator connects it to a CRM, an IVR or a bot.

The documentation now lives in Yandex AI Studio (aistudio.yandex.ru/docs); the old yandex.cloud addresses redirect there.

Recognition modes: synchronous (short audio), streaming (live conversation) and asynchronous (long recordings). In asynchronous mode the file must sit in Yandex Object Storage and the result is kept for 3 days, as the docs state.

## Does Yandex SpeechKit support Uzbek

Yes. The official recognition language list includes "Uzbek (Latin script)" with the code uz-UZ. The language table does not say which model or mode supports Uzbek, so testing on your own recordings is mandatory.

For synthesis, the general model lists 6 languages: German, English (US), Hebrew, Kazakh, Russian and Uzbek. Uzbek voices: nigora (API v1, v3 and Realtime), zamira and yulduz (API v3 and Realtime). LiveTTS voices are Russian only.

A limit: the documentation says nothing about quality on dialects, mixed Russian–Uzbek speech or noise. You can only check that yourself. The test method is in our article on [Uzbek language AI services](/en/blog/uzbek-language-ai-services/).

## Yandex SpeechKit pricing: units and a free option

On the official page, December 2026 prices are as follows (excluding VAT, the US dollar variant):

| Service | Unit | Price |
|---|---|---|
| Recognition: synchronous and streaming | 15 seconds | $0.00133 |
| Recognition: asynchronous | 15 seconds | $0.00124 |
| Recognition: asynchronous deferred | 15 seconds | $0.00031 |
| Synthesis API v3 | 250 characters | $0.00133 |
| Synthesis API v1 | 1 million characters | about $11 |

Important details on the page itself: the price depends on the legal entity you contract with. Dollar prices are for customers of Iron Hive doo Beograd or Direct Cursus Technology L.L.C.; rouble prices are for customers of Yandex.Cloud LLC. In multichannel audio the channel count is rounded up to an even number. We found no mention of a free tier on the pricing page: check the calculator.

Whether your company in Uzbekistan can sign up, under which contract and by what payment method, we could not confirm on the official pages. Ask Yandex or its partners before buying; we promise nothing.

## Cost example: 500 calls

Illustrative example: 500 calls a month, 4 minutes each, single-channel recordings. That is 2,000 minutes = 8,000 units of 15 seconds.

- Deferred asynchronous: 8,000 × $0.000312 ≈ $2.5.
- Regular asynchronous: 8,000 × $0.00124 ≈ $9.9.
- Synchronous: 8,000 × $0.00133 ≈ $10.7.

If the recording is two-channel (customer and operator separately), count roughly double. Synthesis: a 1,500-character ad script on API v3 is 6 units, about $0.008. Use the official calculator for exact sums: prices and terms can change.

## 3 business uses

### 1. Analysing call recordings

Goal: see in text what managers tell customers. Steps:

1. Record calls (with the other party informed).
2. Turn them into text through SpeechKit.
3. Check the text with AI or by hand: greeting, needs discovery, objection handling, next step.

Prompt for the finished text:

> Below is the text of a sales call. Score it against the list: did the manager greet, ask about the customer's need, name the price, answer the objection, agree on a next step. For each item give yes/no and one quote as evidence. Do not invent anything that is not in the text.

Finding out which ad produced a call is a separate task and needs [call tracking](/en/blog/call-tracking/).

### 2. A voice for IVR or an auto-reply

Short phrases ("Please hold, an operator will answer") are made with the Uzbek voices. Before launch, listen to names, numbers and addresses. Other options are in the article on [Uzbek text to speech](/en/blog/uzbek-text-to-speech/).

### 3. Voice-over for video

A voice-over for Reels or a review video. Test: take one 20-second text, listen to it in nigora, zamira and yulduz and pick the one that fits the brand tone. For cloning and dubbing see the rules in the [ElevenLabs](/en/blog/elevenlabs-for-business/) article.

## From Level Marketing's experience: why turn speech into text

We are a marketing agency in Tashkent, three years old, with more than 30 brands and more than 200 projects. In that time we transcribed about 3,000 of our own ad videos and compared hook rate, hold rate and lead cost. The lesson: once speech becomes text, you can count it, compare it and derive rules from it. For sales calls the logic is the same.

Our rule: we reply to a lead within 30 minutes. So the first benefit of transcribing calls is visibility: how fast each lead was answered and what was said in the conversation.

Practical advice for an owner:

- listen to 20 calls by hand first and write 5–6 checklist items, and only then add automatic transcription;
- reduce each item to yes/no, not a "good conversation" score;
- the biggest losses are usually in unanswered calls, not in conversation subtleties: close that gap first.

One more observation: a call transcript is much faster to read than a recording is to listen to, so a manager can review more calls per day. But a transcript is not yet a conclusion: if the checklist items are not written in advance, 500 transcripts just become a new archive. The AI assistant in our own CRM checks the quality of sales calls and reminds the team about leads with no call. If you want to look at your calls and advertising together, [leave a request for a free audit](/en/request/).

## Test plan: one hour with 10 recordings

Before wiring in SpeechKit, run this plan; no developer is needed:

1. Pick 10 real call recordings: 3 quiet, 3 noisy, 2 with mixed Russian and Uzbek, 2 with a dialect.
2. Transcribe 1 minute of each by hand (the reference).
3. Compare with the service's text and sort errors into two groups: minor (particles, punctuation) and serious (price, number, name, address).
4. If serious errors appear in more than 2 of 10 recordings, the text cannot be used without a manual check.
5. Check numbers and prices separately: did "two hundred fifty thousand" come out as "250,000".

Record the result in a table: recording, noise level, number of serious errors. Decide from that table, not from advertising promises.

## Call recording and consent

A voice can be personal data. Practice:

- warn at the start of the call: "this call is recorded for quality control";
- limit who can listen to recordings;
- before sending recordings to a foreign server, check the current rules on personal data and its storage on lex.uz; we give no legal advice;
- if a customer reads out card details or passwords, do not send those fragments to analysis.

## SpeechKit and other options: criteria table

We do not name other services' prices here. Compare them yourself by criteria:

| Criterion | SpeechKit (per the docs) | Whisper, ElevenLabs and local services |
|---|---|---|
| Uzbek recognition | uz-UZ listed | check the official documentation |
| Uzbek voice | nigora, zamira, yulduz | check the official documentation |
| Price unit | 15 seconds / 250 characters | check the pricing page |
| Contract and payment | depends on legal entity | find out yourself |
| Dialects and mixed languages | not in the docs, needs a test | test on your own recording |

More in our [Whisper AI](/en/blog/whisper-ai-for-business/) article.

## Questions and answers

### Is Yandex SpeechKit free?

We found no free-tier limit on the pricing page. Check the calculator and the contracting side.

### Does SpeechKit speak Uzbek?

Yes, the docs list uz-UZ voices: nigora, zamira and yulduz. Check pronunciation on your own text.

### Does SpeechKit have an online demo or playground?

We could not confirm a try-it feature in the console from the docs. Look in your own Yandex AI Studio account.

### Do I need permission to record a call?

Warning the other party is good practice. For exact requirements read the current law on lex.uz or ask a lawyer.

## Conclusion

SpeechKit is a developer-oriented service: Uzbek is supported and the price looks low, but the contract and payment side must be settled in advance. Test it on 10 of your own recordings first. And if you want to go through losses in calls and ads together, Level Marketing has a free audit.

## More on this topic

- [Whisper AI: speech to text, API price and Uzbek caveats](/en/blog/whisper-ai-for-business/)
- [Uzbek text to speech: which services read Uzbek, and a test](/en/blog/uzbek-text-to-speech/)
- [ElevenLabs for business: voiceover, dubbing and voice cloning](/en/blog/elevenlabs-for-business/)
