---
title: AI hallucinations: why AI invents facts and how to check them
description: What AI hallucinations are, why AI invents laws, numbers and quotes, the typical business errors they cause and a 5-step fact-check routine for your team.
date: 2026-12-01
slug: ai-hallucinations
type: article
tags: AI, hallucinations, fact-checking, ChatGPT, mistakes
key: ai-gallyutsinatsiyalari
rubric: biznes
---

Almost everyone who works with AI has seen it: a polished, confident and completely wrong answer. A law article that doesn't exist, made-up statistics, a quote nobody ever said. This is called a "hallucination", and it is not a glitch but a consequence of how language models work. This article explains why it happens, where it costs businesses most, and a 5-step check any employee can run.

## What a hallucination is

A hallucination is information AI states confidently that doesn't match reality. The key point: instead of saying "I don't know", the model gives a plausible-looking answer. The text is grammatically perfect and the tone is sure — which is why the error is hard to spot.

A language model doesn't look facts up in a knowledge base. It continues the text in the most probable way. If the question is about a common topic, the probable answer is usually right. If the fact is rare — say, an exact tax rate in Uzbekistan or the history of a small company — the model assembles a "similar" answer.

OpenAI researchers pointed to another cause in a 2025 paper: the way models are trained and evaluated rewards guessing more than admitting uncertainty — like a student on a test who gains more by guessing than by leaving a blank ([Why language models hallucinate](https://openai.com/index/why-language-models-hallucinate/)). The takeaway: newer models make fewer errors, but the rate does not fall to zero.

## Typical business errors

| Error type | Example | Why it is dangerous |
|---|---|---|
| Law and tax | A non-existent article, an outdated rate | Fines, wrong reporting |
| Numbers and statistics | "The market grows 23% a year" with no source | Wrong decisions, reputation |
| Quotes and sources | An invented study or expert quote | Public embarrassment, lost trust |
| Links | A URL that doesn't work or leads elsewhere | Errors in articles and decks |
| Product and price | Made-up features of your own or another product | A wrong promise to a customer |
| Local facts | About organisations, platforms or rules in Uzbekistan | Little data online, so a higher risk |

The last row matters most. There is less information online about Uzbekistan than about English-language topics, so treat AI answers about local taxes, licences and advertising rules with extra care. On legislation, see [AI and the law in Uzbekistan](/en/blog/ai-law-uzbekistan-business/).

## A real case: fake cases in court

The best-known example is Mata v. Avianca in the US. In June 2023 a federal court in New York fined two lawyers and their firm $5,000: they had filed a brief citing non-existent court decisions prepared with ChatGPT, and kept standing by them after the court raised questions ([court opinion, Justia](https://law.justia.com/cases/federal/district-courts/new-york/nysdce/1:2022cv01461/575368/54)). The main failure was not the AI but the lack of checking.

## A rule by risk level

You don't need to check every AI answer the same way. The rule is simple: **the more an error costs, the deeper the check.**

| Level | Tasks | Check |
|---|---|---|
| Low | Ideas, headline options, shortening text | Read it through |
| Medium | Blog article, post, letter to a client | Verify every fact and number against a source |
| High | Contracts, tax, prices, ad claims, health | Specialist review; AI writes only a draft |

More on high-risk tasks in [what not to delegate to AI](/en/blog/what-not-to-delegate-to-ai/).

## A 5-step fact-check routine

1. **Extract the facts.** List every checkable claim in the answer: numbers, dates, names, laws, quotes, links.
2. **Ask for a source.** Ask the AI for a source for each claim. If there is none, or it is vague, mark the fact "unverified".
3. **Open the original source.** Open the link yourself and confirm the claim is actually there. For laws use lex.uz, for taxes soliq.uz, for platforms their official help centres.
4. **Recalculate the numbers.** Redo percentages, totals and currency conversions in a calculator or spreadsheet. AI makes arithmetic mistakes too.
5. **Remove what isn't confirmed.** Don't keep an unverified fact as "roughly" — delete it, or advise readers to check the current rule.

Write this routine down as a one-page rule for the team; it fits into a [plan for training your team on AI](/en/blog/train-team-on-ai/).

## How to spot a hallucination: 6 signs

Before checking every fact, scan the answer for these signs. If even one is present, the check is mandatory:

- **a very precise number with no source** — figures like "47.3%" inspire trust but are often invented;
- **an article, clause or resolution number** — always check legal references on lex.uz;
- **a quote in quotation marks** — if it is unclear who said it, when and where, remove it;
- **"research shows", "experts believe"** — with no study or expert named;
- **a long, "neat" link address** — don't trust it until you open it;
- **a suspiciously convenient answer** — if AI gives exactly the number you hoped for, that is a warning sign too.

## Internal rule: who checks what

| Material | Who prepares it | Who checks it |
|---|---|---|
| Social media post | SMM specialist | The author, using the 5 steps |
| Blog article | Content manager | A second employee, all facts |
| Ad copy and claims | Marketer | A manager, prices and terms |
| Contracts and tax questions | AI writes a draft only | A lawyer or accountant |

## Prompts that reduce errors

A prompt doesn't eliminate errors, but it noticeably lowers the odds. Lines that work:

- **"If you don't know, say 'I don't know'."** For the model this is permission — the pressure to guess goes away.
- **"Use only the attached document."** The model answers from your file, not its memory.
- **"After each fact, give the source in brackets."** This makes checking easier.
- **"Mark the places where you are unsure."** The model highlights doubtful points itself.
- **"Give a short answer first, then re-check it and fix errors."** Self-review catches some mistakes.

Prompts to avoid: "give me 10 statistics", "find a quote from a famous person", "what does research say about this" — they push the model to fill the list at any cost. Tools with web search show sources, but those need checking too: a link may exist while the claim in it does not. For a comparison of tools, see [ChatGPT or Gemini](/en/blog/chatgpt-or-gemini-for-business/).

## The maths: what checking costs (illustrative example)

Illustrative example. A marketer used AI to prepare a 1,500-word blog article containing 14 checkable claims.

| Step | Time |
|---|---|
| AI draft | 15 minutes |
| Extracting 14 facts | 5 minutes |
| Opening and comparing sources | 25 minutes |
| Recalculating numbers | 5 minutes |
| Total | 50 minutes |

The check found 3 wrong claims: an outdated rate, a "market growth" figure with no source and a broken link. Removing or fixing them took 10 minutes. Checking doubled the time spent on the article, but the alternative is an error that customers see and screenshot. Writing from scratch would take 3–4 hours, so AI pays off even with checking.

## Common mistakes

- **Trusting a confident tone.** The model writes right and wrong answers in the same confident voice.
- **Asking AI to "check itself".** Asked "is this true?", the model often says yes. Checking means an external source.
- **Facts changing in translation.** A number or name can shift during translation — see [AI translation for business](/en/blog/ai-translation-for-business/).
- **Trusting it on recent news.** A model's knowledge stops at a certain date; it may not know about changes in recent months.

## Questions and answers

### Do paid plans have no hallucinations?

They still have them. Stronger models and web search reduce errors but don't remove them. You need the checking routine on any plan.

### For which tasks can AI be trusted?

Tasks that don't need facts: ideas, shortening text, structure, changing tone, summarising your own document. Even then, compare the summary with the original.

### Can AI be used for competitor and market analysis?

Yes, but take the data from real sources and use AI for the analysis. The process is in [competitor and market analysis with AI](/en/blog/ai-competitor-analysis/).

### Who is responsible if an employee gets it wrong?

The company and the employee who sent the text. AI is a tool, and responsibility doesn't pass to it. So your internal rule should say who checks what.

## Conclusion

Hallucinations are part of how AI works; you can't remove them entirely, but you can manage them with a risk-level rule, a 5-step check and the right prompts. AI writes the draft; a person answers for the facts. If you want to use AI safely in your marketing materials, book a free audit with Level Marketing.

## More on this topic

- [What not to delegate to AI: 7 costly business mistakes](/en/blog/what-not-to-delegate-to-ai/)
- [How to use ChatGPT for business: a starter guide for owners](/en/blog/how-to-use-chatgpt-for-business/)
- [AI and the law in Uzbekistan: what business owners need to know](/en/blog/ai-law-uzbekistan-business/)
