---
title: Are Uzbek voice bots good enough for sales?
description: Are Uzbek voice bots good enough for sales? Which platforms support Uzbek, what recognition accuracy to expect and how to test one on your own calls.
date: 2026-12-27
slug: are-uzbek-voice-bots-good-enough-for-sales
type: article
tags: voice bot, Uzbek language, sales, AI
key: ozbek-tilida-ovozli-robot-sotuvlarga-yaraydimi
rubric: biznes
cohort: biz3
---

Are Uzbek voice bots good enough for sales? For simple, repetitive conversations they are worth testing, while complex deals still need human control. Major services support uz-UZ, but quality depends on dialect, noise and mixed Uzbek and Russian speech, so decide after testing on your own calls.

## Which services support Uzbek

According to official documentation (as of December 2026):

| Service | Speech recognition | Voice output |
|---|---|---|
| Microsoft Azure Speech | uz-UZ supported | Madina and Sardor voices |
| Google Cloud Speech-to-Text | uz-UZ supported | not checked here |
| ElevenLabs | Uzbek supported | Uzbek supported |

Sources: [Azure languages](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/language-support), [Google Cloud language list](https://docs.cloud.google.com/speech-to-text/docs/speech-to-text-supported-languages), [ElevenLabs transcription docs](https://elevenlabs.io/docs/overview/capabilities/speech-to-text). A language on a list does not guarantee good performance in a voice agent, so check in a trial that Uzbek can actually be selected.

## What is known about accuracy

ElevenLabs places Uzbek in its "Good" group: word error rate above 10% and up to 20%. That means roughly 10 to 20 words in 100 may be wrong. The figure is given for the transcription model (Scribe v2) and does not guarantee the same result in a voice agent. Phone lines, street noise and fast speech can make it worse. In sales the riskiest errors are in numbers, addresses and product names. The bot should repeat key facts and get confirmation: "So, Chilonzor district, tomorrow at eleven, correct?"

## What to give the bot and what not

| Task | Give to bot | Why |
|---|---|---|
| Hours, address, price range | yes, after testing | short fixed answers |
| Booking, callback request | yes, with confirmation | structured questions |
| Order status | if linked to your system | data must be exact |
| Price objection | no, a person | tone and flexibility |
| Complaint | no, a person | customers want to be heard |

The bot must understand a request for an operator and hand over.

## A test scenario

Give every candidate platform the same 30 calls, spoken by different people: fast, with a dialect, mixing in Russian words, from noisy places. For example: "Hello, how much is the course and do you have a branch in Sergeli?" or "My order is late, give me an operator." Score each call:

- were name, number and address captured correctly;
- did the answer match the facts;
- did it avoid inventing what it did not know;
- did it hand over to a person;
- did it interrupt or pause too long.

Illustrative example: if 24 of 30 calls capture everything correctly, success is 24 ÷ 30 × 100 = 80%. Note why the other six failed and set your acceptance threshold in advance.

## From Level Marketing's experience: script first, bot second

Level Marketing is a three-year-old marketing agency in Tashkent that has run more than 200 projects. The AI assistant in our CRM checks sales call quality and reminds us about leads with no call. In education, the average lead in our ad accounts costs $1.59, $1.27 in Tashkent and $2.13 in the regions, and each muddled or missed conversation wastes that money. Before a bot, record a strong operator's calls, turn the questions and answers into a script and test the bot only within it. We can review lead handling and advertising together [in a free audit](/en/request/).

Listen to the test results with your salespeople: they notice irritation in a caller's voice faster than a spreadsheet does.

## Disclosure and data

At the start of a call, say that a bot is speaking and that the call is recorded. Check storage location and retention with a lawyer and do not collect more than you need. See [Voice messages in sales: when they help and when they hurt](/en/blog/voice-messages-in-sales/) on voice messages and [A sales script and objection handling with AI](/en/blog/ai-sales-script/) for preparing a script.

## Preparing the bot's knowledge base

A bot only says correctly what you give it. Write short, non-repeating entries: hours, branches, price range, payment, delivery, returns, each with an update date and an owner. Prepare Uzbek and Russian answers separately, as word-for-word translation sounds odd on the phone.

| Question | Good answer pattern | The bot must not say |
|---|---|---|
| How much is it? | "From … so‘m a month, the exact sum depends on the group" | an invented discount |
| When does it start? | the date in the timetable | a vague promise |
| Can I speak to a manager? | "Connecting you" or a callback time | stalling |

Listen to how names and product terms are pronounced. In the first month, check calls daily and track the share resolved, handed over and hung up. If hang-ups rise, a long greeting or a looping question is often the cause.

## Deciding

Write the pass mark before testing, for example "name and number correct in at least 27 of 30 calls". If it is missed, limit the bot to greeting and taking callback requests, and test again after any platform or script update. Ask salespeople which questions come up most and where callers switch languages.

Keep every test result in one table so platforms and script versions can be compared.

## Questions and answers

### Does it understand mixed Russian and Uzbek?
Sometimes yes, sometimes no. Always include mixed sentences in test calls.

### Does the voice sound natural?
Voices have improved, but check how names and numbers are pronounced.

### Can it make cold calls?
First confirm consent requirements with a lawyer. Starting with inbound calls is safer.

## Conclusion

A bot can take simple tasks in Uzbek, but do not trust it unmeasured. Thirty test calls tell you more than any presentation.

## More on this topic

- [A sales script and objection handling with AI](/en/blog/ai-sales-script/)
- [Voice messages in sales: when they help and when they hurt](/en/blog/voice-messages-in-sales/)
- [What is a voice assistant? How it works and business uses](/en/blog/what-is-a-voice-assistant/)
