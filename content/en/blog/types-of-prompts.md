---
title: Types of prompts: 10 techniques with examples
description: Types of prompts: zero-shot, few-shot, role, step by step, system, format-based and prompt chains, with ready samples and how to check the output in business.
date: 2026-12-26
slug: types-of-prompts
type: article
tags: prompts, artificial intelligence, ChatGPT, business
key: prompt-turlari
rubric: biznes
cohort: biz2
---

The main types of prompts are zero-shot (no examples), few-shot (with examples), role, context, step by step, format-based, constraint, verification, system and chained prompts. Each fits a different job: a simple question needs a short request, while complex work needs context and examples.

## Types of prompts at a glance

| Prompt type | What it is | When it fits |
|---|---|---|
| Zero-shot | just the task | simple question, draft |
| Few-shot | 1–3 samples | tone and format matter |
| Role | "act as…" | a specialist’s angle |
| Context | product, audience | ads, letters |
| Step by step | solve in stages | calculations, comparisons |
| Format | table, list, length | reports, catalogues |
| Constraint | what is not allowed | brand and legal limits |
| Verification | check its own answer | errors are costly |
| System | standing rules | bots and assistants |
| Chain | work split into parts | large projects |

What a prompt is and how it is built is explained in [What is a prompt? Structure, examples and mistakes](/en/blog/what-is-a-prompt/).

## Zero-shot and few-shot

A zero-shot request is quick: "Write an apology to a customer for a delayed order." If the result is generic, add samples. With few-shot you show two or three good answers and the model takes tone and length from them. If the samples are too alike, the output looks like a copy.

## Role and context prompts

A role ("write as an experienced sales manager") sets the point of view but is not enough on its own. Context helps more: what you sell, to whom, the price range and what the customer doubts. "Be an expert marketer" cannot replace five facts about your product.

## Step by step, format and constraints

For calculations or comparisons ask: "list the data first, then write the formula, then give the result". Specify the format: "a three column table, no more than 12 words per cell". State limits too: "do not promise a discount or warranty, do not invent numbers, ask if unsure".

## System prompts and chains

A system prompt sets rules for the whole conversation: language, tone, what to refuse and when to hand over to a person. See [What is a system prompt: meaning, example and template](/en/blog/what-is-a-system-prompt/). In a chain you split a big task: audience questions, then headlines, then text, then editing, checking each step before moving on.

## Five prompts to copy

```
1. (Zero-shot) Write a 3 line notice about new opening hours.
2. (Role + context) You sell furniture. The customer says "too expensive".
   Price: [range]. Suggest 2 polite replies.
3. (Few-shot) Write a new post in the style of these two: [sample 1] [sample 2].
4. (Format) Sort these 20 comments into a table: topic | count | example.
5. (Verification) List unconfirmed promises and numbers in the text above.
```

## Example: input and output

**Input (example):** "A learning centre in Tashkent, English for children aged 7–12, free trial lesson. Write a 25 word notice for parents."

**Output (example):** "Help your child start speaking English: groups for ages 7–12, free trial lesson. Message us to choose a time."

Real answers will differ. Check the facts: ages, trial terms and address.

## From Level Marketing's experience: tie each prompt to a check

Level Marketing is a marketing agency in Tashkent with more than 25 specialists and more than 200 projects. We transcribed about 3,000 of our own ad videos and compared retention at the start with lead cost. Our CRM has an AI assistant that checks sales call quality.

Our advice on prompts is not to treat model text as final. Add a way of checking to each request: ask for five headlines and test two on a small ad budget, or ask a salesperson "would you say this?" about a reply letter. Take prices, deadlines and guarantees from your own documents, not from the model.

To review your content and enquiry handling together, [apply for a free audit](/en/request/).

## Which technique to choose

| Situation | Start with |
|---|---|
| Fast, low risk | zero-shot |
| Brand voice matters | few-shot + constraints |
| Figures and sums | step by step + manual check |
| Repeated work | a format template |
| Customer bot | system prompt + human hand-over |
| Long document | chain |

## Common mistakes

A vague task ("write an ad") gives a vague answer. Asking for five things at once lowers quality. Publishing without checking spreads wrong facts. Never paste passwords, passport data, card numbers or customer personal information. Keep successful prompts in one file with their purpose and date, and retest them when the model is updated.

## Combining techniques and keeping a library

Real prompts often mix methods: a role, context about your business, the task, the output format, limits and a closing check listing the facts you still need to confirm. After the first answer, ask for one or two precise changes, such as shortening a slide, instead of rewriting everything. Store each good template with its name, purpose, variable parts in square brackets and the person who checks the output.

When you switch services or model versions, rerun two or three reference examples first, because the same request may return a different tone and length.

## Questions and answers

### Must a prompt be in English?
No. Many assistants understand Russian and Uzbek, but check quality on your own texts and name the output language.

### Is a longer prompt always better?
No. Useful facts help, while repetition and generic phrases get in the way.

### What is few-shot prompting?
Showing the model a few samples so that it produces something similar.

### What should I add first?
Audience, goal and the expected format.

## Conclusion

Give simple tasks a short request and important ones context, examples, constraints and a check. Save good templates for the team. A free audit can show where AI helps your marketing.

## More on this topic

- [What is a prompt? Structure, examples and mistakes](/en/blog/what-is-a-prompt/)
- [How to write prompts: role, context, task and format](/en/blog/how-to-write-prompts/)
- [What is a system prompt: meaning, example and template](/en/blog/what-is-a-system-prompt/)
