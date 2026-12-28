---
title: LMArena explained: choose an AI model with your prompts
description: LMArena (now arena.ai) is a free blind comparison site for AI models. How to read the leaderboard, a 30-minute test table for Uzbek and Russian business tasks, privacy risks.
date: 2026-12-12
slug: lmarena-for-business
type: article
tags: lmarena, arena ai, ai model leaderboard, chatbot arena, choosing ai
key: lmarena-biznes-uchun
rubric: biznes
---

LMArena is a free site that shows the answers of two anonymous AI models side by side, lets you pick the winner, and turns the votes into a public leaderboard. It used to live at lmarena.ai, which now redirects to arena.ai. For a business owner the value is choosing a model by its result on your own prompts rather than by advertising.

## What LMArena is and how it works

LMArena is an open platform started by researchers at UC Berkeley, where users try leading AI models and compare them ([official post](https://arena.ai/blog/hello-from-lmarena)). Its earlier name was Chatbot Arena, a project of the LMSYS team.

The main mode is Battle. You write a prompt, two randomly chosen models answer, and their names are hidden. You pick the better one, a tie or "both bad", and only then are the names revealed. Other modes:

| Mode | What it does | Affects the leaderboard |
|---|---|---|
| Battle | Two anonymous models, you vote | Yes |
| Side by Side | You pick two models yourself | No |
| Direct | Chat with one model | No |

The ranking is built on human votes, not on benchmarks or automatic checks. Only publicly released models are ranked, and new or highly voted models appear in battles more often.

## How to read the LMArena leaderboard

The ranking uses the Bradley-Terry model; the FAQ compares it to the Elo system ([arena.ai/faq](https://arena.ai/faq)). A score means "people choose this model over another more often", not "this model is more accurate". The FAQ currently lists these leaderboards: Overall, Agent, Text, WebDev, Image-to-WebDev, Text to Image, Image Edit, Text to Video, Image to Video, Video Edit, Vision, Document, Search (as of December 2026, the list changes).

Reading rules:

1. If the score gap is small (say 5–10 points), the models are practically equal. There is statistical uncertainty, so 1st and 3rd place can be indistinguishable.
2. Look at the vote count: a new model has few votes and an unstable score.
3. Style control exists: it corrects for the effect of answer format and style on votes. Even so, the ranking measures preference, not correctness.
4. The ranking shows what the majority likes, not what is best for your task.

There is also criticism: the 2025 paper "The Leaderboard Illusion" shows that over-reliance on leaderboards can lead to wrong conclusions ([arXiv](https://arxiv.org/abs/2504.20879)). So use the ranking to shortlist candidates, not for the final choice.

## Why #1 may not be best for Uzbek

The ranking is a sum of votes from all over the world, and many prompts are in English. Uzbek in Latin script, mixed Russian-Uzbek phrases and local prices are rare. We found no separate Uzbek-language leaderboard on the official pages, so we cannot confirm one. There is one reliable path: compare models on your own prompts.

## A 30-minute test protocol for business

Goal: pick the best of 3–4 models for one task. Preparation: 8 real prompts from your work, such as a reply to a client complaint, a price text, an Instagram post, an objection.

The table (illustrative example, scores 1 to 5):

| Prompt | Accuracy | Uzbek quality | Tone | Total |
|---|---|---|---|---|
| 1. Reply to a complaint | 4 | 3 | 5 | 12 |
| 2. A 3-paragraph post | 5 | 4 | 4 | 13 |
| 3. Price offer text | 4 | 4 | 4 | 12 |
| 4. Instagram headlines | 3 | 4 | 5 | 12 |
| 5. Russian commercial offer | 5 | 5 | 4 | 14 |
| 6. Sales script | 4 | 3 | 4 | 11 |
| 7. Shortening an FAQ | 5 | 4 | 4 | 13 |
| 8. Translation UZ to RU | 4 | 4 | 4 | 12 |

This is a sample: your numbers will differ. Add up the totals over the 8 prompts for each model (maximum 8 × 15 = 120) and compare the models.

Time plan:

| Minutes | What you do |
|---|---|
| 0–5 | Prepare 8 prompts, remove anything confidential |
| 5–20 | Run each prompt in Side by Side on 2 models |
| 20–27 | Enter scores in the table |
| 27–30 | Mark the winner and a runner-up |

Try the prompts in Battle mode as well: when the model name is hidden, brand influence disappears. That is the main advantage of blind scoring.

## Which leaderboard to open for your task

Looking at Overall for every task is wrong. Open the section that matches your task:

| Task | Which leaderboard | What to watch |
|---|---|---|
| Text, replies, translation | Text | Shortlist 3–4 |
| Website or calculator code | WebDev | Open the result in a browser |
| Product image | Text to Image | Test text inside images separately |
| Image editing | Image Edit | Does the product shape survive |
| Short video | Text to Video, Image to Video | The first 3 seconds |
| Document and table | Document, Vision | Are the numbers on the screenshot right |

Decision rule: the top 3–4 models are candidates; from them pick the one with the highest score in your table and a fair price. If two models tie, take the cheaper one or the one with fewer errors in Uzbek text. After choosing, write down the test date and repeat in three months, because leaderboard positions change fast.

## From Level Marketing's experience: how to choose an AI tool

Level Marketing is a marketing agency in Tashkent: 3 years of work, 25+ specialists (target, SMM, video, analytics), 30+ brands, 200+ projects, more than $700,000 of ad budgets managed in Meta accounts.

We transcribed about 3,000 of our own ad videos and compared hook rate, hold rate and lead cost. One lesson: the result on your own data decides, not a ranking or a pretty demo. That is why we advise checking an AI model on your own prompts too.

Practical rules:

- build the test from real tasks, not from examples found online;
- give every model the same prompt and the same context;
- let two people score: the author of the texts and the manager who talks to clients;
- pick a winner for one month only: models update fast, so repeat the test every quarter;
- keep personal data, client phone numbers and contracts out of the test.

Our process has 6 steps: brief and point A, strategy (plan vs actual), content, launch, optimisation, report and point B. Choosing an AI model belongs to step three, content production, so write the test result into one document for the team. Our own CRM has an AI assistant that checks the quality of sales calls; it is the same principle of checking first and using after.

If you want your lead flow and content put in order together, [leave a request](/en/request/) and we will give you a free audit.

## Privacy: what not to type into LMArena

In LMArena, prompts and votes are collected for research and may be published: in Side by Side and Direct modes all prompts are collected too (as the official post says). Per the FAQ, data that is shared publicly is de-identified: prompt text, voting outcomes and model pairings; full conversation logs are not released.

So:

1. Do not type clients' names, phones, contracts or prices.
2. Do not paste internal reports or financial figures.
3. Replace prompts with an invented or generalised sample.
4. For confidential tasks, test the model on a business plan of the official service.

## After the leaderboard: where to get the model

Once you have a winner, you can use it via its own app, an aggregator or an API. Options: [OpenRouter explained: one API, many AI models, fees, setup](/en/blog/openrouter-for-business/) and [Poe AI explained: many models in one subscription, points, price](/en/blog/poe-ai-for-business/). A general map by task: [AI tools comparison for business: which tool for which task](/en/blog/ai-tools-comparison/).

A simple choice between two popular models: [ChatGPT or Gemini: which AI should your business use?](/en/blog/chatgpt-or-gemini-for-business/).

## Questions and answers

### What is LMArena AI for?

For checking a model blind on your own prompts. The leaderboard shortlists candidates and your own table makes the final choice.

### Is LMArena free, and do I need to log in?

Testing is presented as free, but the FAQ does not state the login conditions. Open the site and check yourself.

### Can I write in Uzbek on LMArena?

You can write the prompt, but there is no separate Uzbek leaderboard. Have a native speaker judge the result quality.

### Can I fully trust the LMArena leaderboard?

No. It shows human votes, not correctness. Use it to pick candidates and confirm with your own test.

## Conclusion

LMArena is a good place to choose a model blind on your own prompts rather than by advertising. Treat the leaderboard as a guide, confirm it with a 30-minute table and never type confidential data into it. If you need help bringing AI into your marketing, ask for Level Marketing's free audit.

## More on this topic

- [AI tools comparison for business: which tool for which task](/en/blog/ai-tools-comparison/)
- [ChatGPT or Gemini: which AI should your business use?](/en/blog/chatgpt-or-gemini-for-business/)
- [OpenRouter explained: one API, many AI models, fees, setup](/en/blog/openrouter-for-business/)
