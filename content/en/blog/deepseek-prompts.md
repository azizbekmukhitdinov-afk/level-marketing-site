---
title: DeepSeek prompts: 30 ready-made templates for work and study
description: DeepSeek prompts: when the reasoning mode helps, 30 copy-paste templates for business and study in Uzbekistan, how to test Uzbek and what never to paste.
date: 2026-12-13
slug: deepseek-prompts
type: article
tags: deepseek prompts, deepseek prompt guide, ready prompts, ai prompts for business, prompt templates
key: deepseek-uchun-promptlar
rubric: biznes
---

A DeepSeek prompt is a precise instruction to the chat assistant: who it answers as, what data it works with and what the result must look like. In DeepSeek, as in any chat, the clarity of the task decides the quality. Below you will find when to switch on the reasoning mode, 30 copy-paste templates and the privacy limit for business use.

## What a good DeepSeek prompt contains

A good prompt has five parts: role, context, task, format and limits. The general rules are in [How to write prompts: role, context, task and format](/en/blog/how-to-write-prompts/); this article covers what is specific to DeepSeek.

DeepSeek's official documentation describes two ways its models work: a normal answer mode and a thinking (reasoning) mode, in which the model builds intermediate reasoning before it answers. This costs more time and money, so switch it on for hard tasks rather than every task. The API documentation is on the [Thinking Mode](https://api-docs.deepseek.com/guides/thinking_mode) page. In the chat app the name and position of the switch can change, so check the current interface.

The five-part template:

| Part | Question | Example |
|---|---|---|
| Role | Who answers? | "You are a marketing analyst at a trading company in Tashkent" |
| Context | What is the situation? | "60 leads come in per month, 12 turn into sales" |
| Task | What exactly to do? | "Name 3 likely reasons for the low conversion" |
| Format | How to deliver? | "Table: reason, how to check, how long it takes" |
| Limits | What not to do? | "If it is a guess, say so; do not invent numbers" |

## When to use reasoning mode and when not to

Reasoning mode helps with multi-step calculations, logic checks, finding a bug in code and comparing conditions that conflict. For plain text, translation, shortening and changing tone it is overkill: slower answers with almost the same quality.

Decision table:

| Task | Mode | Why |
|---|---|---|
| Rewrite a post | Normal | Little logic, speed matters |
| Calculate an ad budget in 3 scenarios | Reasoning | Multi-step arithmetic |
| Draft a reply to a customer | Normal | Short, tone matters |
| Compare two offers by benefit | Reasoning | Many conditions |
| Solve a maths problem | Reasoning | Step-by-step check |
| Headline variants | Normal | Creative, many options |

Rule: ask in normal mode first; if the answer is shallow or the arithmetic is wrong, repeat the same request in reasoning mode.

## Ready-made prompts for DeepSeek: 30 templates

Replace the bracketed parts with your own data. Start each template in a new chat so old context does not leak in.

### Sales and customers (1–5)

1. "You are a head of sales. Here is the text of an enquiry: [text, no names]. Write a reply of at most 3 sentences, polite and precise. Do not name a price; offer a call."
2. "The customer objected: [objection]. Give 5 reply options: 2 with a question, 2 with an argument, 1 short and friendly. Each up to 25 words."
3. "Here are 10 customer questions: [list]. Group them into 4 groups and draft an FAQ answer for each group."
4. "A customer has been silent for 3 days. [situation]. Write 3 follow-ups: a soft reminder, a new benefit, a last offer. No pressure."
5. "Review this sales script: [script]. Where might the customer end the conversation? Name 3 risky spots and how to fix them."

### Advertising and content (6–10)

6. "Give 8 Instagram post ideas for [product]. Audience: women aged 25–40 living in Tashkent. For each: a headline, a one-sentence idea, a frame idea."
7. "Here is an ad text: [text]. Rewrite it in three tones: confident, friendly, short and exact. Do not promise the impossible; do not invent prices or deadlines."
8. "Here is a Reels script: [script]. Suggest 5 hooks for the first 3 seconds. Each up to 12 words and natural to say aloud."
9. "Build a 30-day content plan for [business] with 4 pillars: useful, trust, sales, personal. Table: day, pillar, topic, format (Reels/post/Stories)."
10. "A Telegram channel post about [topic]. Up to 600 characters, one concrete benefit, a closing call to use the enquiry link. Do not ask readers to write a code word in comments."

### Analysis and calculations (11–15)

11. "Here are ad results: [table]. Calculate the cost per lead for each campaign and find the most and least expensive. Show the calculation step by step."
12. "Conversion: [leads] leads, [sales] sales. At which stage is the biggest loss likely? Give 3 hypotheses and how to test each."
13. "Compare two offers: A — [terms], B — [terms]. Table by benefit, risk and monthly payment. At the end give not a recommendation but the questions to decide."
14. "Here are 30 customer reviews: [reviews]. Pick out 5 recurring complaints and 3 compliments, with one quote for each."
15. "Here are the numbers of a monthly report: [numbers]. Write a 5-line conclusion for the manager: what grew, what fell, what to do. Do not change any number."

### Text, translation, editing (16–20)

16. "Simplify this Uzbek text (Latin script): [text]. Sentences up to 18 words; find phrases copied from Russian and replace them."
17. "Translate the Russian text into Uzbek, then re-read your own translation and list suffix and apostrophe mistakes: [text]."
18. "Here is a meeting transcript: [text, no confidential data]. Give a 5-point summary and a table of tasks with owner and deadline."
19. "Here is a long email: [text]. Cut it to 4 sentences and finish with one clear question."
20. "Here is a text: [text]. List the facts and mark each one: 'in the text' or 'not in the text, needs checking'."

### Code and spreadsheets (21–25)

21. "In Google Sheets column A has dates and column B has amounts. Write a formula for monthly totals and explain in 3 sentences how it works."
22. "This formula returns an error: [formula]. Find the cause and give the corrected version. If it is a guess, say so."
23. "Here is code: [code, no keys]. Explain in plain words what it does and name 3 risky places."
24. "Give 3 ways to find duplicate phone numbers in Excel, starting with the simplest."
25. "I want to automate a repeated task: [task]. Before writing code, ask 5 clarifying questions."

### Study and calculation (26–30)

26. "Here is a problem: [problem]. Show the solution step by step, then check the answer by working backwards."
27. "Explain [topic] to a ten-year-old, then give 5 test questions with an answer key."
28. "Here is my answer: [answer]. Find the mistakes but do not write the correct answer, only hints."
29. "Build a 7-day plan to learn [topic]: 30 minutes a day, one exercise each day."
30. "Here are hard terms: [list]. Give each a one-sentence explanation and an everyday example."

Role-play and "bypass the limits" prompts are not on this list: they do not improve results and can break the service's rules.

## DeepSeek prompt generator: build your own

You do not need a separate "prompt generator"; DeepSeek can do it. Write: "I want to [task]. Ask me 6 questions to build a prompt, then write the finished prompt from my answers." The model asks for the role, audience, format and limits, you answer, and a personal template appears. Save it once and change only the context.

Three steps are enough for a good result: a first draft, a precise correction ("shorten, add 3 numbers") and a final check. If the result is still weak after the second try, the problem is the task or the context, not the number of attempts.

## From Level Marketing's experience: a prompt rule from video

Level Marketing is a marketing agency in Tashkent: 3 years old, trusted by 30+ brands, with more than 200 projects and over $700 000 of ad budgets managed in Meta ad accounts. Our 25+ specialists cover targeting, SMM, video and analytics.

The fact closest to text prompts comes from video: we transcribed about 3 000 of our own ad videos and compared hook rate, hold rate and cost per lead. Two rules follow for you. First, if you ask a model for a hook, read it aloud, because a phrase that looks good on paper may not sound natural. Second, judge each AI draft by a number, such as the hold rate and cost per lead in the ad account, not by whether you like it.

Another fact: our CRM has an AI assistant that checks the quality of sales calls and reminds the team about leads with no call. The lesson is that AI works best on repeatable, checkable work. The rule for you: turn a prompt that worked into a template and compare its result with your report.

| Our figure | Rule for the reader |
|---|---|
| About 3 000 ad videos analysed | Test hooks and video length with numbers |
| Reply to a lead within 30 minutes | AI drafts the reply fast; a person sends it |
| Reels in 48 hours | AI drafts the script; a person decides the shot |

You can request a free audit of your ads and content on the [request page](/en/request/).

## How DeepSeek handles Uzbek

DeepSeek accepts Uzbek requests, but its quality should be tested: the official pages do not guarantee Uzbek quality separately. Run 3 tests: (1) an ad text of 5 sentences; (2) a Russian-to-Uzbek translation; (3) a check of suffixes, apostrophes (o‘, g‘) and Latin/Cyrillic mixing.

Typical errors are wrong suffixes, phrases copied from Russian and changed apostrophes, so an Uzbek speaker should edit the text. A fuller comparison: [Uzbek language AI services: what works and how to test it](/en/blog/uzbek-language-ai-services/). A prompt in Russian or English is sometimes more stable, but the final text still needs editing.

## Privacy: what never to write into DeepSeek

DeepSeek's privacy policy (last updated 10 February 2026) says personal data is collected, processed and stored in the People's Republic of China, that the text and files you enter may be used to improve the service and its models, and it mentions a right to opt out of using your data for model training. Source: [DeepSeek Privacy Policy](https://cdn.deepseek.com/policies/en-US/deepseek-privacy-policy.html). The policy can change; this is the position as of December 2026.

So do not enter client names, phone numbers, contracts, price structure, passwords or API keys. Generalise: "client A", "amount X". More rules: [AI and data privacy: what never to paste and which plan to use](/en/blog/ai-data-privacy/). Costs and safety for companies: [DeepSeek for business: API prices, privacy and 3 uses](/en/blog/deepseek-for-business/).

Check availability from Uzbekistan and the current plans on the official page; do not use someone else's phone number, a VPN or an unofficial bot to sign up.

## Example: checking a weekly report (illustrative example)

A trading company compares two ads. A: 1 200 000 UZS spent, 80 leads. B: 900 000 UZS, 50 leads. Prompt 11 asks for the cost per lead.

The model answers: A — 15 000 UZS, B — 18 000 UZS. The human check: 1 200 000 / 80 = 15 000; 900 000 / 50 = 18 000. Correct. But cost per lead is not cost per sale: if 6 of A's 80 leads buy, a sale costs 200 000 UZS; if 5 of B's 50 buy, 180 000 UZS. A "cheap lead" can lose. DeepSeek shows the calculation step by step, but you check the final number on a calculator. Time saved: 8 minutes instead of 25, illustrative.

## Task → mode → what a human checks

| Task | Mode | A human checks |
|---|---|---|
| Customer reply | Normal | Tone, price, promises |
| Calculation | Reasoning | Numbers on a calculator |
| Uzbek text | Normal | Suffixes, calques |
| Code and formulas | Reasoning | Run on test data |
| Analysis | Reasoning | Source figures |

On facts AI invents: [AI hallucinations: why AI invents facts and how to check them](/en/blog/ai-hallucinations/). On what not to hand to AI at all: [What not to delegate to AI: 7 costly business mistakes](/en/blog/what-not-to-delegate-to-ai/).

## Questions and answers

### What is the best DeepSeek prompt?

A precise one: role, context, task, format and limits are set, and the result can be measured. Instead of "write well" write "120 words, 3 points, formal tone".

### Is reasoning mode always better?

No. It is strong at calculation and logic, but only slows simple text. Try normal mode first.

### Can I send customer data to DeepSeek?

No. The policy states storage in China, so do not enter personal or commercial secrets; generalise the data.

### Do ready prompts work in Uzbek?

Yes, but edit the result: suffix errors and calques occur.

## Conclusion

In DeepSeek, the result is set by role, context, format and the right mode. Adapt the 30 templates to your field, check the numbers yourself and keep confidential data out. To see how AI fits into your marketing, use Level Marketing's free audit.

## More on this topic

- [DeepSeek for business: API prices, privacy and 3 uses](/en/blog/deepseek-for-business/)
- [How to write prompts: role, context, task and format](/en/blog/how-to-write-prompts/)
- [Prompts for Reels: 25 templates for ideas, hooks and scripts](/en/blog/prompts-for-reels/)
