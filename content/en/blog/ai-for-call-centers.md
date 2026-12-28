---
title: AI for call centers: what an AI operator can really do today
description: AI operators and voice agents in Uzbek and Russian: what is realistic, call transcription, QA scoring, operator hints, and an illustrative cost comparison with humans.
date: 2026-12-11
slug: ai-for-call-centers
type: article
tags: AI for call centers, AI operator, voice agent, call QA, sales
key: call-markaz-uchun-suniy-intellekt
rubric: sotuv
---

AI for a call center means four different tools: call transcription, quality scoring (QA), hints for the operator and automatic replies in chat. An "AI operator" (voice agent) is the hardest of them: on mixed Uzbek and Russian speech its quality must be tested on your own recordings. Below: what is realistic, what needs a test, and a cost calculation.

## What an AI operator is and how it differs from IVR

An AI operator (voice agent) is software that, when a customer calls, recognises speech, builds a reply and speaks it. It has three parts: speech recognition, a language model and voice synthesis. The weakest link is usually the first: hearing the speech correctly.

Unlike an ordinary IVR ("press 1"), AI tries to understand free speech instead of a menu. But free speech also means more errors. For the general idea of agents, see [AI agents for business](/en/blog/ai-agent-for-business/).

## AI operator in Uzbek and Russian: what is realistic today

Only what we could verify (as of December 2026):

- Uzbek speech recognition services exist: Aisha says on its site it offers an app and an API for transcribing Uzbek calls and audio, and itself notes that for mixed Uzbek-Russian speech quality depends on audio clarity, terminology and how often the language switches ([Aisha](https://aisha.group/en/uzbek-speech-to-text)).
- Muxlisa AI is described in a UZINFOCOM announcement as a speech recognition and voice platform for Uzbek ([UZINFOCOM](https://uzinfocom.uz/news/481)).
- Whisper (OpenAI's open model) lists Uzbek among its languages, but the project page says quality differs sharply by language ([Whisper](https://github.com/openai/whisper)).
- ElevenLabs offers Uzbek text-to-speech ([ElevenLabs](https://elevenlabs.io/text-to-speech/uzbek)).

What we could not verify: how reliable a ready product is that joins these parts and holds a full phone conversation with a customer who mixes Uzbek and Russian. So do not believe "we have an AI operator that solves everything": test on your own recordings. For local services see [Uzbek language AI services](/en/blog/uzbek-language-ai-services/), and for Whisper [Whisper AI for business](/en/blog/whisper-ai-for-business/).

### A 50-call test: how to check

1. Take 50 real call recordings (different customers, noisy ones, uz/ru mixed).
2. Transcribe them with each service.
3. In every recording check 5 key spots: name, phone number, price, date, product name.
4. Count the errors: how many of 50 x 5 = 250 key spots are wrong.
5. If errors are common in numbers and names, use AI as an assistant, not as a standalone operator.

## AI in a call center: task, tool, human check

| Task | Tool type | What a human still checks |
|---|---|---|
| Call transcription | speech recognition | name, number, price, date |
| Quality scoring (QA) | chat assistant + criteria | listens to low-scoring calls themselves |
| Call summary and next step | chat assistant | before it goes into the CRM |
| Hints for the operator (agent assist) | chat assistant | if a hint is wrong, the operator decides |
| Replies to repeat questions in chat | chatbot | hands a hard question to a person |
| Map of customer objections | chat assistant | scope of analysis and examples |
| Voice agent (AI operator) | speech + language model + voice | test, rules for handing over to a human |

## Quality scoring: transcription and criteria

A manager typically listens to 3-5% of calls. AI can transcribe all of them, score them against criteria and hand only the low-scoring ones for listening. That is the clearest benefit of AI for a call center. Criteria and workflow are in [AI call analysis](/en/blog/ai-call-analysis/).

**QA prompt (copy it):**

> You are a call center quality controller. Score the call transcript on 6 criteria from 0 to 2: greeting, finding the need, offer, objection handling, next step, polite tone. For each score, quote the text. Do not assume anything that is not in the text. At the end: what the customer wanted, the next step and its date, 2 tips for the operator. Text: [transcript]

Note: a transcription error affects the score. "The operator did not state the price" may be a recognition error, so a human confirms a low score by listening. On warning customers and consent to recording see [call recording consent](/en/blog/call-recording-consent/).

## Hints for the operator during a call

During a call the operator gets questions: "is this item in stock", "what are the installment terms". AI finds the answers in your knowledge base. The condition: AI answers only from the text you gave it (prices, terms, FAQ).

**Hint prompt:**

> You are an operator assistant. Below is the company knowledge base: [prices, terms, FAQ]. Customer question: [question]. Answer in 2 sentences using only the knowledge base. If the answer is not there, write "not in the base, pass to the manager". Do not invent a price.

The operator's daily work and script: [what a call center agent does](/en/blog/what-does-a-call-center-agent-do/) and [sales script](/en/blog/sales-script/).

## Chat first, voice later

A voice agent is riskier because of mixed Uzbek-Russian speech, noise and speed. Chat is simpler: the customer types, an error is visible, a person fixes the reply quickly. So the order is:

1. Automatic replies in Telegram/Instagram to the 10 most frequent questions.
2. Hard questions and "I want to talk to a person" go to an operator.
3. Transcribe and analyse calls.
4. Last: test a voice agent on simple topics (opening hours, address).

Collecting leads via Telegram: [Telegram bot for leads](/en/blog/telegram-bot-for-leads/).

## From Level Marketing's experience: the call is half of an ad's result

Level Marketing is a marketing agency in Tashkent: three years in business, 25+ specialists, 30+ brands, more than 200 projects, and more than $700,000 of ad budgets managed in Meta ad accounts. Ads bring the enquiry, but the sale is decided on the phone, so we watch call quality too.

Our own CRM has an AI assistant that checks the quality of sales calls and reminds the team about leads that were not called. The logic is simple: a lead with no call is also a lost lead. That is why we have a rule to reply to an enquiry within 30 minutes. Start the same way in your call center: first find leads without a call, then score quality.

A second observation, from B2B and production: across our ad accounts the average lead cost is about $1.89 (roughly 20,000 leads on a budget of about $37,000). In this niche a "call" button often works better than a form, because the call goes straight to a person. So for B2B, call center readiness directly affects ad results. Our public case on wholesale tools: [TEH case: a power tools wholesaler goes online — 18,661 enquiries at $0.51 each](/en/blog/case-teh-power-tools/).

These figures are average lead costs across our ad accounts, not sales results. To review your calls and ads together, [leave a request for a free audit](/en/request/).

## Cost logic: human or AI

Illustrative example (numbers are made up, use your own). A call center gets 3,000 incoming calls a month, average length 3 minutes. Total: 3,000 x 3 = 9,000 minutes = 150 hours. Of 160 hours, an operator spends about 120 in conversations (the rest is waiting and notes).

| Measure | Now | After chat and auto-replies |
|---|---|---|
| Repeat questions (price, address, hours) | 40% = 1,200 | 50% moved to chat = 600 |
| Calls to operators | 3,000 | 2,400 |
| Operator hours | 150 h | 120 h |
| Operators needed | 150 / 120 = 1.25 | 120 / 120 = 1.0 |

If one operator's full monthly cost is illustratively 5,500,000 soums, the saving is 0.25 x 5,500,000 = 1,375,000 soums, minus the AI service's price. Conclusion: at small volume an AI operator hardly "replaces" a human; the saving is a fraction of one position. At hundreds of calls a day and with a night shift, the sum changes.

The quality-control sum is clearer: listening to 5% of 150 hours is 7.5 hours. AI transcribes everything and hands the 10% with low scores (15 hours) for listening: you listen twice as much but 100% of calls are checked. For the wider cost picture see [what AI costs a small business](/en/blog/ai-costs-for-business/).

## What not to give AI

- **Complaints and conflict.** Pass a conversation with an upset customer to a person.
- **Payment details.** Card numbers, codes and passwords must not end up in text sent to AI.
- **Final price and discount.** A person, or an approved list in the knowledge base, sets the price.
- **Consent and confidentiality.** A call recording and its text are personal data ([lex.uz, Law ZRU-547](https://lex.uz/docs/4396419)). Warn the customer about recording and restrict access to recordings.
- **A way to a person.** In any automatic reply the customer must be able to choose "talk to an operator".

## A 2-week start plan

| Day | What you do |
|---|---|
| 1-2 | Count all incoming calls and leads with no call |
| 3-5 | Run the transcription test on 50 recordings |
| 6-7 | Write a 6-criteria QA form, score 10 calls by hand and compare with AI's scores |
| 8-9 | Build a knowledge base for the 10 frequent questions (prices, terms, address) |
| 10-11 | Test chat auto-replies and a hand-to-human button |
| 12-13 | Try the operator hint prompt |
| 14 | Count the outcome: reply speed, missed leads, QA score |

## Questions and answers

### What is an AI call center operator?
Software that understands the customer's speech on a call and answers by voice. On mixed Uzbek-Russian speech, test its quality on your own recordings.

### Will an AI operator replace people?
Partly, on repeated simple questions. Complaints, price negotiation and complex sales stay with a person. At small volume the saving is a fraction of one position.

### Does AI understand Uzbek calls?
Uzbek speech recognition services exist, but quality depends on audio clarity and language mixing. Errors in names, numbers and prices are possible: test on 50 recordings.

### Can AI replace listening to calls?
It transcribes every call and surfaces weak ones. But a person must confirm a low score by listening to the recording.

## Conclusion

AI for a call center is most reliable in call transcription, quality scoring, operator hints and answers to repeat questions in chat. Do not launch a voice AI operator on Uzbek-Russian speech before testing it on your own recordings. First stop losing leads that were never called, then improve quality, and add automation last. You can review your ad and call process together in Level Marketing's free audit.

## More on this topic

- [AI call analysis: how to keep your sales team on track](/en/blog/ai-call-analysis/)
- [What does a call center agent do: duties, KPIs and script](/en/blog/what-does-a-call-center-agent-do/)
- [AI for sales managers: 6 tasks, prompts and a worked example](/en/blog/ai-for-sales-managers/)
