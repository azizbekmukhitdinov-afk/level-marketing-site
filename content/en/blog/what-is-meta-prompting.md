---
title: What is meta prompting? When AI writes prompts
description: What is meta prompting: asking a model to write or improve a prompt, a ready meta-prompt template, a worked example, how to test it and what to watch.
date: 2026-12-27
slug: what-is-meta-prompting
type: article
tags: meta prompting, prompts, artificial intelligence, prompt engineering
key: meta-prompting-nima
rubric: biznes
cohort: biz3
---

Meta prompting means asking an AI model to write or improve a prompt before asking for the answer itself. You describe the task, the reader and what a good result looks like; the model drafts a full instruction; you read it, test it and turn it into a reusable template.

## How meta prompting works

It runs in two layers: in the first request the model writes a prompt, in the second that prompt is executed. [OpenAI's guide](https://developers.openai.com/api/docs/guides/prompt-generation) describes a meta-prompt as an instruction that makes the model create a good prompt from a task description or improve an existing one.

Research uses the term more narrowly too: in a [paper by Suzgun and a co-author](https://arxiv.org/abs/2401.12954) one model acts as a conductor, splits the task and hands each part to a separate "expert" instance with its own instructions. In daily work people usually mean the first, simple sense.

## Meta prompt vs ordinary prompt

An ordinary prompt asks for the result; a meta prompt asks for the instruction that leads to it.

| Criterion | Ordinary prompt | Meta prompt |
|---|---|---|
| What you ask for | finished text | a reusable instruction |
| Reuse | often once | many times |
| Good for | a quick question | recurring work |
| Time | less | more at the start |

The parts of an ordinary request are covered in [what is a prompt](/en/blog/what-is-a-prompt/).

## A meta prompt example

Copy this and fill in the brackets.

> You are a specialist in writing prompts. My task: [what must be done]. The result is read by: [who]. Criteria for a good result: [three criteria]. Limits: [language, length, what not to write]. First ask me at most 5 questions about missing information. After my answers, write the final prompt with role, context, task, steps, format and one example.

The key sentence is "first ask me questions". Without it the model may fill the gaps itself, for instance by inventing a price or a deadline.

## From Level Marketing's experience: no criteria, no improvement

Level Marketing is a marketing agency in Tashkent, 3 years old, with more than 25 specialists. We transcribed about 3,000 of our own ad videos and compared hook rate, hold rate and lead cost, and our rules for hooks and video length grew out of that work.

The practical lesson: give a meta prompt measurable requirements, not "write well". For example, "the first sentence is at most 12 words, names the customer's problem and contains no discounts or promised results". Test the model-written prompt in two or three variants and let the ads show which brings leads. To review your texts and ad process, [request a free audit](/en/request/).

Also name one person who decides which reply is correct, ideally a manager who knows prices and terms, and keep the approved prompt with its date in a shared file.

## A step-by-step example

An illustrative case: a furniture shop in Yunusabad prepares a reply template for customer questions.

1. The task goes into the meta prompt: "reply to a price question on Instagram".
2. The model asks about the price range, delivery and reply language.
3. The owner supplies real data.
4. The model writes the prompt: act as a sales manager, up to 4 sentences, end by asking the dimensions, say "I will check" when data is missing.
5. It is tested on 10 old questions and the mistakes go back: "why are these 3 replies weak, fix the prompt".

| Test stage | Correct replies out of 10 |
|---|---|
| First prompt | 6 |
| After error review | 8 |
| After adding an example | 9 |

The numbers are illustrative; the routine is what matters: after each change, retest on the same questions.

## When to use it and when not

It pays off where the task repeats and quality can be judged: customer replies, product descriptions, report summaries. A one-off simple question does not need it. Keep permanent rules in a [system prompt](/en/blog/what-is-a-system-prompt/).

Watch out: do not treat invented examples as real; trim long repetitive instructions; keep customer names and phones out of test texts; retest after changing the model.

## Improving a prompt you already have

More often than writing from scratch you need to fix a working instruction. Give the model the old prompt, the outputs and the complaint together; "make it better" alone tends to just lengthen the text.

> Below are my current prompt and 3 answers from it. Problem: [for example, answers are too long and invent prices]. First explain the cause in 3 sentences. Then make the smallest changes, show the changed lines separately and do not make it longer.

Asking for minimal changes tells you which edit caused the effect. Before sharing the result, check that it states one clear task, uses real data, sets length and limits, and says what to do when information is missing.

## Questions and answers

### Is it the same as prompt engineering?

No. [Prompt engineering](/en/blog/what-is-prompt-engineering/) is the skill of writing instructions; meta prompting is one of its techniques.

### Do I need to code?

No, it works in an ordinary chat window. Automating it through an API needs a developer.

### Can I get a prompt in Uzbek?

Yes, but have a native speaker check the result and compare with a Russian or English version if needed.

### Is a model-written prompt always better?

No. It may just be longer; only testing shows quality.

## Conclusion

Meta prompting uses AI as the author of the instruction. State the task and criteria clearly, make the model ask questions, test on 10 real examples and save the working version with its date.

## More on this topic

- [How to write prompts: role, context, task and format](/en/blog/how-to-write-prompts/)
- [What is prompt engineering? Methods and a test table](/en/blog/what-is-prompt-engineering/)
- [What is a system prompt: meaning, example and template](/en/blog/what-is-a-system-prompt/)
