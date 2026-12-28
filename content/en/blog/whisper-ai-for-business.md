---
title: Whisper AI: speech to text, API price and Uzbek caveats
description: What Whisper AI is, how to use OpenAI's speech-to-text model through the API or free on your own computer, a 10-minute Uzbek accuracy test and a sales-call example.
date: 2026-12-10
slug: whisper-ai-for-business
type: article
tags: Whisper AI, speech to text, transcription, OpenAI, sales calls
key: whisper-ai-biznes-uchun
rubric: biznes
---

Whisper AI is OpenAI's speech recognition model: it turns audio or video into text. You can use it in two ways: through the OpenAI API for about $0.006 per minute, or free by running the open model on your own computer. For a business in Uzbekistan the key question is how well it handles Uzbek, and below is a 10-minute test to find out.

## What is Whisper AI and who makes it

Whisper is a speech-to-text model from OpenAI. Its code and model weights are published under the MIT licence, so you can download and run it yourself ([official GitHub page](https://github.com/openai/whisper)).

It is an engine, not a finished app. There is no chat window as in ChatGPT: you give it an audio file and get text back. That is why many transcription apps run Whisper or a similar model inside. People searching for a "whisper ai app" usually land on such ready-made products.

## How to use Whisper AI: 3 routes

The routes differ in price, privacy and convenience.

| Route | Price | Best for | Privacy |
|---|---|---|---|
| OpenAI API | $0.006 per minute (whisper-1) | a team with a developer, automated flow | the file goes to OpenAI servers |
| Open model on your computer | free (electricity and time) | a technical person, many files, confidential audio | the file never leaves the machine |
| Ready app built on Whisper | the app's own plan | a small business without a developer | depends on the app's policy |

On OpenAI's pricing page (as of December 2026) whisper-1 costs $0.006 per minute, gpt-4o-transcribe about $0.006, gpt-4o-mini-transcribe about $0.003, and the newer gpt-transcribe $0.0045 ([OpenAI pricing](https://developers.openai.com/api/docs/pricing)). Models change fast, so re-check the page before you connect anything.

## Whisper AI download: installing it on a computer

The official route is the Python package `openai-whisper` plus the `ffmpeg` tool. According to the README you install it with `pip install -U openai-whisper`.

Model sizes: tiny (~1 GB of video memory), base (~1 GB), small (~2 GB), medium (~5 GB), large (~10 GB), turbo (~6 GB). A bigger model is more accurate but slower and needs a stronger graphics card. A normal office laptop usually copes with small or base, at lower accuracy.

If these words mean nothing to you, hand the job to a developer or a technical colleague: setup normally takes no more than a working day.

The workflow is simple: audio files land in a folder, a script transcribes each one, and the result is saved as `.txt` or a subtitle `.srt` file. You can then attach the text to the client card in your CRM or send it to an AI for analysis. One setting matters: set the language by hand (Russian or Uzbek). If the model detects the language itself, it can guess wrong on short or noisy clips.

## How Whisper AI handles Uzbek and Russian

The README says performance varies widely by language and points to a separate per-language error table. There is no guarantee for Uzbek. Independent tests disagree with each other, so neither "Whisper understands Uzbek perfectly" nor "it does not understand it at all" should be taken on trust.

Russian is usually noticeably better, but errors grow on names, brands, phone numbers and mixed Uzbek-Russian speech.

So test it yourself. No programming is needed for the test.

## A 10-minute test for Uzbek accuracy

We suggest this test because advertised figures like "95% accuracy" say nothing about your voices, noise and accent.

1. Take 3 of your own real recordings: clean speech, a phone call, a noisy place. 2–3 minutes each.
2. Transcribe each and pick the same 100-word excerpt.
3. Listen and type the correct text yourself.
4. Count the errors: wrong, missing and extra words.
5. Formula: **error rate = wrong words ÷ 100 × 100%**.

Decision rule (illustrative, set your own thresholds):

| Error rate | Decision |
|---|---|
| up to 10% | enough for notes and search, skim it quickly |
| 10–25% | fine for the general meaning, check numbers and names by hand |
| above 25% | do not rely on the text; try another model or Russian-language recordings |

In silent stretches models sometimes "invent" text that was never said, so spot-check the quiet segments too.

## Transcribing sales calls: a filled example

The goal is to review managers' calls from text without listening to each one. More on controlling a sales team is in [AI call analysis: how to keep your sales team on track](/en/blog/ai-call-analysis/).

Illustrative example: 3 managers, 20 calls a day each, 6 minutes on average, 22 working days.

- Minutes: 3 × 20 × 6 × 22 = 7,920 minutes.
- API cost (whisper-1, $0.006): 7,920 × 0.006 ≈ $47.5 per month.
- At 12,500 soums to the dollar, that is about 594,000 soums.

So transcription itself is cheap; the real cost is the time of the person reading the output. Send the text straight to analysis with a prompt like this:

> Below is the text of a sales call. 1) What did the customer ask? 2) At which minute did the manager state the price? 3) Was there an objection and how did the manager answer? 4) Is the next step agreed (date, time)? 5) Give the manager 2 recommendations. Rely only on the text and invent nothing. If a passage is unclear, write "unclear".

The line "rely only on the text" lowers the risk of [AI hallucinations](/en/blog/ai-hallucinations/) but does not remove it, so spot-check results against the recording.

## From Level Marketing's experience: after transcribing 3,000 videos

Level Marketing is a marketing agency in Tashkent, three years old, with more than 25 specialists (targeting, SMM, video, analytics), over 200 projects and more than $700,000 of ad budgets managed.

Transcription is a working tool for us. We transcribed about 3,000 of our own ad videos and compared hook rate, hold rate and lead cost. The takeaway: once the texts are in front of you, you can lay the opening lines of hundreds of videos side by side, which is impossible by ear. Our rules on hooks and video length grew out of that work.

The second side is sales. What happens to a lead after the ad is decided on the client's side, so our own CRM has an AI assistant that checks the quality of sales calls and reminds the team about leads with no call. We advise clients to answer a lead within 30 minutes, and without texts and recordings that rule cannot be monitored.

Practical rules from this:

- Pick one question first (for example, "was the price named?"), then switch transcription on.
- Decide who sees the texts and how long they are kept before you store anything.
- For experts and personal brands, an interview turned into text gives raw material for posts and Reels; our public material on that: [Personal brand cases: lawyers, doctors and experts](/en/blog/case-personal-brand/).

If you want a free audit of your calls and ads, [leave a request](/en/request/).

## Privacy: where the recordings go

Audio sent through the API goes to a third-party server. If a recording contains a customer's passport or card number, read OpenAI's terms and your agreements with customers before sending it. For confidential audio the open model on your own computer is safer: the file stays inside.

Tell customers that a call is recorded ("this call is recorded for quality control"). Check legal requirements with a lawyer. General rules are in [AI and data privacy: what never to paste and which plan to use](/en/blog/ai-data-privacy/).

## Who needs Whisper AI and who does not

| Situation | Is Whisper right |
|---|---|
| 50+ calls a day, a developer on staff | yes, API or local model |
| 2–3 interviews a week, no technical person | a ready service or app is easier |
| Uzbek only, error rate above 25% | compare with other tools |
| Very confidential audio | local model only |
| Subtitles for video | a ready editor like [CapCut AI](/en/blog/capcut-ai-for-business/) is simpler |

If you need the opposite, generating a voice from text, read [ElevenLabs for business](/en/blog/elevenlabs-for-business/).

## Questions and answers

### Is Whisper AI free?

The model itself is free and open (MIT): on your own computer you pay only for machine resources. Through the OpenAI API you pay per minute.

### Is there a Whisper AI online version?

Officially it is your computer or the API. "Whisper online" sites are third-party services with their own prices, privacy and limits.

### Does Whisper AI understand Uzbek?

The README admits quality differs by language and gives no guarantee for Uzbek. Run the 100-word test on your own recordings.

### Are Whisper and ChatGPT the same thing?

No. Whisper turns speech into text; ChatGPT writes and analyses text. They are often used one after the other: transcription first, analysis second.

## Conclusion

Whisper AI is a cheap and strong engine, but Uzbek quality can be trusted only after it passes a test on your own recordings. Start with the 10-minute test, then one clear task and a privacy rule. After transcription come the decisions about sales and ads, and Level Marketing's free audit can help you put those steps in order.

## More on this topic

- [AI call analysis: how to keep your sales team on track](/en/blog/ai-call-analysis/)
- [AI meeting notes: consent, transcription and a minutes template](/en/blog/ai-meeting-notes/)
- [AI tools comparison for business: which tool for which task](/en/blog/ai-tools-comparison/)
