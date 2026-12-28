---
title: Deepgram explained: pricing, Uzbek support and call transcription
description: What Deepgram is, December 2026 prices, whether it supports Uzbek and Russian, a 1,000-minute call cost calculation and consent rules for call recordings.
date: 2026-12-12
slug: deepgram-for-business
type: article
tags: deepgram, speech to text, call analysis, deepgram api, ai
key: deepgram-biznes-uchun
rubric: sotuv
---

Deepgram is an API from the US company Deepgram that turns speech into text, text into speech, and powers voice agents. It is not a ready-made app: a developer or an automation tool connects to it, sends audio and receives text. For a sales team in Tashkent the main value is checking hundreds of calls as text instead of listening to each one.

## What Deepgram is and who it suits

Deepgram has three layers: speech-to-text (Nova-3 models and Whisper Large), text-to-speech (Aura and Flux TTS) and a voice agent that listens, thinks and answers. For a business owner the first layer matters most.

We took prices and languages from the official pages (as of December 2026): [deepgram.com/pricing](https://deepgram.com/pricing) and the [language list](https://developers.deepgram.com/docs/models-languages-overview). The product changes fast, so reopen them before you set a budget.

Fits: a sales department with 30–50 or more calls a day, a training centre, a clinic call centre, a team producing a lot of video. Does not fit: a small shop with 20–30 calls a month, where the manager can listen to the conversation personally.

## How much Deepgram costs (as of December 2026)

Billing is per minute. The pricing page lists Pay as you go, Growth and Enterprise plans.

| Service | Price |
|---|---|
| Pre-recorded speech-to-text, Nova-3 monolingual | $0.0043 / min |
| Pre-recorded speech-to-text, Nova-3 multilingual | $0.0052 / min |
| Pre-recorded speech-to-text, Whisper Large | $0.0048 / min |
| Streaming, Nova-3 monolingual | $0.0048 / min |
| Text-to-speech, Aura-2 | $0.030 / 1,000 characters |
| Voice agent (Standard) | $0.075 / min |

A new account gets a $200 free credit; the page says it does not expire and needs no card. At the Nova-3 monolingual price that is roughly 46,000 minutes.

The official pages do not say how to pay from Uzbekistan or whether the service opens reliably here. Test everything on the free credit first and check the payment method separately with your own card.

## Does Deepgram understand Uzbek and Russian

According to the official language table, Uzbek (`uz`, `uz-UZ`) is listed only for the **monolingual** Nova-3 model. It is absent from the multilingual Nova-3 list, and from Nova-2 and older models. Russian (`ru`) is in both Nova-3 variants.

Important: a language on the list does not mean good quality. Mixed Uzbek-Russian speech, city dialect, phone noise and client names can break the text. So test only on your own recordings (plan below).

## 3 business uses

### 1. Transcribing sales calls

You send recordings to the API and write the text into a spreadsheet or a CRM card. An AI such as ChatGPT, Claude or Gemini then analyses the text. Deepgram itself analyses nothing: it only listens. For analysis ideas see [AI call analysis](/en/blog/ai-call-analysis/).

A ready prompt (paste it under the transcript):

```
Below is the transcript of a sales call. Answer in 5 points:
1) what the client asked; 2) did the manager state the price;
3) was there an objection and how it was answered;
4) was a next step agreed (date, time);
5) a score out of 10 and one piece of advice.
```

### 2. Subtitles for videos

You convert the audio of a Reel or a training video into text, fix it by hand and use it as subtitles. In Russian videos this usually works well. In Uzbek videos check every word: names and brand names almost always need fixing.

### 3. Voice bot

A voice agent starts at $0.075 per minute (Standard), so 1,000 minutes cost $75. Speech recognition, a language model and a voice work together to answer calls. We do not promise a fully reliable Uzbek bot: understanding and voice must be tested first.

## What 1,000 call minutes cost (calculation)

Illustrative example: a sales department transcribes 1,000 minutes of recordings a month, at an assumed rate of 12,500 soums per $1.

| Option | Calculation | Result |
|---|---|---|
| Nova-3 monolingual | 1,000 × $0.0043 | $4.30 ≈ 53,750 soums |
| Nova-3 multilingual | 1,000 × $0.0052 | $5.20 ≈ 65,000 soums |
| Whisper Large on Deepgram | 1,000 × $0.0048 | $4.80 ≈ 60,000 soums |

For comparison: listening to 1,000 minutes takes over 16 hours of a manager's time. With text, the words "price", "expensive" and "we'll think about it" are found by search in seconds. Transcription is cheap; the expensive part is the person who reads the result and acts on it.

Note that AI analysis of the text (ChatGPT or Claude API) is billed separately. Add it to the estimate.

## From Level Marketing's experience: what text gives you that audio does not

We are a marketing agency in Tashkent: 3 years in business, more than 200 projects and over $700,000 of ad budgets managed. We have seen the value of transcription in our own data: we transcribed about 3,000 of our own ad videos and compared hook rate, hold rate and lead cost. Our rules for hooks and video length come from that comparison.

The takeaway for a sales team: once you have text, you can compare instead of guessing. Put phrases in a table and count which ones keep the client on the line.

A second experience: our own CRM has an AI assistant that checks the quality of sales calls and reminds the team about leads with no call. Our rule of replying to a lead within 30 minutes exists for the same reason: a cold lead disappears fast.

Practical rule: transcribe 20 calls, find the common reason leads are lost, and only then automate. The same applies to ad numbers. Across our ad accounts the average lead cost is $1.59 in education and $0.49 in clinics (these are lead-form ad numbers, not sales). If a cheap lead does not turn into a sale, the reason is most often in the call.

Want your sales calls and your ad flow reviewed together? [Request a free audit](/en/request/).

## Deepgram, Whisper, Yandex SpeechKit and Muxlisa compared

The criteria are neutral. For verified details on the other services see our articles, and recheck exact prices and languages on each official page.

| Criterion | Deepgram | Whisper | Yandex SpeechKit | Muxlisa |
|---|---|---|---|---|
| How it works | cloud API | open model, own server or API | cloud API | service focused on Uzbek |
| Uzbek language | in monolingual Nova-3 | [article](/en/blog/whisper-ai-for-business/) | [article](/en/blog/yandex-speechkit-for-business/) | [article](/en/blog/muxlisa-ai-for-business/) |
| Price model | per minute | model free, server or API paid | see article | see article |
| Trial | $200 credit | can run locally | official page | official page |

Deepgram itself also offers Whisper Large at $0.0048 per minute, so you can compare both models through one API.

## Call recordings: privacy and consent

A voice in a recording can be personal data: a name, phone number, address, sometimes card details. Before sending it to a foreign server, do the following.

- Tell the client the call is recorded and get consent. We covered the legal expectations in [call recording consent](/en/blog/call-recording-consent/).
- Do not transcribe card numbers, passwords or passport data: train managers to take such data outside the recording.
- Read the official documentation on how Deepgram stores and deletes data; do not rely on unverified claims.
- Keep transcripts in a closed spreadsheet, not a shared chat, and restrict access.

## A one-hour test plan

1. Create an account and take the $200 credit.
2. Pick 20 short and 10 long calls (Uzbek, Russian, mixed).
3. Transcribe them with Nova-3 monolingual (`uz`) and `ru`.
4. Listen and check 10 names and 10 prices or dates.
5. Count the share that is right: if prices and dates are wrong, you cannot trust the analysis.

## Questions and answers

### Is a Deepgram API key free?

An API key is created at sign-up and $200 of free credit is added to the account. The key is free; the minutes you use are deducted from the credit. Never put the key in a website or public code: keep it on the server only.

### What is Deepgram Nova-3?

Nova-3 is Deepgram's current speech-to-text model. The pricing page lists it in monolingual and multilingual variants. Uzbek is available only in the monolingual one.

### Does Deepgram work in Uzbekistan?

The official materials mention no restriction or permission for Uzbekistan, so we promise nothing. Test it yourself on the free credit and check the payment method in advance.

### What to choose instead of Deepgram?

If your main language is Uzbek, also test [Muxlisa AI](/en/blog/muxlisa-ai-for-business/) and [Yandex SpeechKit](/en/blog/yandex-speechkit-for-business/) on your own recordings. Only your calls settle the quality question.

## Conclusion: who it is for

Deepgram suits teams with a large call flow who have a developer or an automation tool. The price is low and Uzbek is in the monolingual model, but quality and payment under Uzbek conditions stay unclear until you test them. If ads bring you [leads](/en/blog/what-is-a-lead/) but few sales, we will look at the whole path of an enquiry: [request a free audit](/en/request/).

## More on this topic

- [AI call analysis: how to keep your sales team on track](/en/blog/ai-call-analysis/)
- [Whisper AI: speech to text, API price and Uzbek caveats](/en/blog/whisper-ai-for-business/)
- [Muxlisa AI: Uzbek speech to text and voice-over for business](/en/blog/muxlisa-ai-for-business/)
