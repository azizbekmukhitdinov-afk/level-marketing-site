---
title: How to give context and constraints in a prompt: template
description: How to give context and constraints in a prompt: five context questions, a table of precise limits, a Tashkent training centre example and a copyable template.
date: 2026-12-27
slug: how-to-give-context-and-constraints-in-a-prompt
type: article
tags: prompts, context, constraints, AI
key: promptda-kontekst-va-cheklovlar-qanday-yoziladi
rubric: biznes
cohort: biz3
---

To give context and constraints in a prompt, write them as two separate blocks. Context is the situation the model cannot know: who, what, for whom and why. Constraints are the limits of the answer: length, language, banned promises, figures without a source. State context as facts and constraints as testable sentences: not “shorter” but “no more than 80 words”.

## What belongs in the context

Context is what you would tell a new colleague on the first day. Five questions cover most tasks:

1. Who are we and what do we sell?
2. Who is the result for, and what stage is that person at?
3. Where will it be used: a website, Telegram, a call script?
4. What has been tried and what did not work?
5. What does success look like?

Extra history is unnecessary. Facts that do not change the answer only lengthen the request and bury the important sentence. If you attach a long document, mark it clearly and say what to take from it.

## Types of constraints and how to word them

A constraint works when it is specific and measurable.

| Type | Weak wording | Strong wording |
|---|---|---|
| Length | Keep it short | 3 paragraphs, up to 40 words each |
| Language | Plain language | English, no marketing jargon |
| Facts | Do not invent | Use only the prices and dates listed below |
| Promises | Be careful | Do not promise results, income or “100%” |
| Format | Make it look nice | Table: question, answer, next step |
| Gaps | Be accurate | If data is missing, ask a question |

Next to a ban, say what to do instead. Rather than “do not make up a price”, write “if no price is given, leave [insert price]”: you will spot the gap at once.

## A full example: a training centre

In this illustrative example, an English language centre in Tashkent is preparing a Telegram announcement.

**Context:** the centre in Chilanzar is opening evening groups for adults. The reader has a job and has dropped a course halfway before. The first lesson is free.

**Task:** write an announcement for the Telegram channel.

**Constraints:** up to 90 words; no price; no promises such as “speak in a month”; one call to action; no more than 2 emoji.

**Illustrative result:** “English after work: an evening group for adults in Chilanzar. Started before and did not finish? Just come to the first lesson, it is free. To get the class times, write ‘evening’.”

Check the result against each constraint separately: word count, no price, no promise, number of calls to action.

## From Level Marketing's experience: take context from the brief

Level Marketing is a marketing agency in Tashkent with more than 200 projects in 3 years of work. Our process has 6 steps and the first is the brief, the “point A”. We advise the same order with AI: before prompting, put the current situation and goal on one page, then copy what is needed from it into each request.

Audience geography matters for constraints. Across our ad accounts, the average cost of a lead-form lead in education is $1.27 in Tashkent and $2.13 in the regions. This is an advertising figure, not sales, but it leads to a simple rule: state in the prompt whether you mean all of Uzbekistan or Tashkent only, because the address, class times and offer in the text depend on it. A [free audit](/en/request/) is a chance to review your “point A” together.

## Copyable template

```
CONTEXT
We are: [company, city, product]
Reader: [who, at what stage, worried about what]
Used in: [channel/page/call]
Facts given: [price, date, address — omit what you lack]

TASK
[one specific job]

CONSTRAINTS
Length: [..]
Language and tone: [..]
Do not write: [promises, competitor names, unsourced figures]
If data is missing: do not guess, ask

FORMAT
[list / table / number of options]
```

## Common mistakes

The first is contradiction: “explain in detail” and “50 words”. The second is a long list of bans in which the task gets lost; keep the three that matter. The third is that an old constraint fades in a long chat, so repeat the key condition in the final request. The fourth is pasting full customer data into the context; [anonymise it first](/en/blog/how-to-anonymize-data-before-uploading-to-ai/).

The other parts of a request, such as the [role](/en/blog/why-assign-a-role-to-ai-in-a-prompt/), task and sample, are covered in [how to write prompts](/en/blog/how-to-write-prompts/).

## Repairing a weak prompt step by step

An illustrative example shows what context and constraints add. The starting request is “write a reminder to a client”. The model does not know who it is for, what it is about or what tone to use.

| Step | What was added | What changes in the answer |
|---|---|---|
| 1 | “A dental clinic, the client is booked for tomorrow” | The text fits the situation |
| 2 | “For Telegram, up to 40 words” | The long introduction disappears |
| 3 | “Do not mention the diagnosis or price” | Nothing sensitive or extra appears |
| 4 | “If they cannot come, offer to reschedule” | There is a clear next step |

Add one condition at a time, so you can see which sentence improved the result. Keep the final version and turn the name and time into variables.

## Questions and answers

### How long should the context be?

Long enough to hold everything that affects the answer. An announcement may need four or five sentences; a plan or report may need several paragraphs.

### What if the model breaks a constraint?

Name the broken condition: “the second paragraph is over 40 words, shorten only that one.” There is no need to rewrite the whole prompt.

### Should constraints come first or last?

Both work. When the request includes a long document, it helps to restate the task and limits briefly after it.

## Conclusion

Context gives the model the situation and constraints give it the boundaries. When both are written as testable sentences, you judge the answer point by point instead of by whether you happen to like it.

## More on this topic

- [How to write prompts: role, context, task and format](/en/blog/how-to-write-prompts/)
- [What is a prompt? Structure, examples and mistakes](/en/blog/what-is-a-prompt/)
- [ChatGPT prompts: a formula and 40 copy-paste prompts](/en/blog/chatgpt-prompts/)
