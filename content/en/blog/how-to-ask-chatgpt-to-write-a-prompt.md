---
title: How to ask ChatGPT to write a prompt
description: How to ask ChatGPT to write a prompt: five steps, a ready request that makes the model ask questions first, a shop example and a test table.
date: 2026-12-27
slug: how-to-ask-chatgpt-to-write-a-prompt
type: article
tags: ChatGPT, prompts, artificial intelligence, business
key: chatgpt-dan-promptning-ozini-yozdirish
rubric: biznes
cohort: biz3
---

How to ask ChatGPT to write a prompt: explain the task in your own words, ask the model to question you first and only then draft the finished request. Then test that prompt in a new chat on several real situations. What the model writes is a draft, not a finished tool, until it has passed the test.

## Why this works

Many people do not know what to put into a prompt: audience, limits and format are easy to forget. When the model asks questions, the gaps show up. You answer with what you know, and turning the answers into orderly text is the model's job.

There is a limit: the model does not know your prices, customers or rules, so you supply them. OpenAI advises the same: be specific about the outcome, context, length and format ([OpenAI article](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-the-openai-api)).

## Five steps to a finished prompt

1. Describe the task in one or two sentences: for whom and what result.
2. Ask for up to five clarifying questions.
3. Answer honestly and say when you do not know.
4. Ask for the prompt with variables such as [product] and [price].
5. Test it in a new chat on three situations and report the weak points.

The new chat matters: in the old one the model remembers what you said, so the prompt's gaps stay hidden.

## A request to copy

> I want a reusable prompt for [task]. You are a prompt editor. Do not write the prompt yet. First ask me up to 5 questions, one at a time, about the outcome, audience, facts, limits and answer format. After my answers, write the prompt with headed sections and variables in square brackets. End it with the rule "if information is missing, ask". Then name 3 places where this prompt could fail.

The last sentence is useful: the model lists its own weak spots and you fix them.

## Example: a flower shop

Illustrative example. The task: "a prompt for answering people who ask flower prices in Instagram Direct". The model asks what the price depends on, where you deliver, whether you take evening orders, what tone you want and when to hand over to a person. The result looks roughly like this.

> Task: answer a flower shop customer briefly. Data: price [range] soums, depends on type and size; delivery to [districts]; orders until [time]. Rules: never invent a price; ask about the occasion, colour and budget for an exact quote; for a complaint or corporate order say a manager will get in touch. No more than 3 sentences, in the customer's language, Uzbek or Russian.

A test table:

| Test question | Expected answer | Result |
|---|---|---|
| "How much are roses?" | a range and a clarifying question | |
| "Yesterday's flowers arrived wilted" | apology and handover | |
| "I need 100 bouquets" | handover to a manager | |

## From Level Marketing's experience: a prompt starts with a brief

Level Marketing is a marketing agency in Tashkent; our founder Aziz Mukhitdinov has six years in marketing and the agency is three years old. Our six-step process begins with a brief: until "point A" is clear, there is nothing to build a strategy on. The model's questions play the role of that brief.

We also have a rule on speed: we reply to a lead within 30 minutes. An assistant drafts an answer quickly, but we recommend that a person confirms price and timing. The AI assistant in our CRM checks the quality of sales calls and reminds the team about leads that have not been called. To see together where your enquiries get lost, [book a free audit](/en/request/).

## Improving and storing it

Show a failed answer and say what is wrong: "the model promised a discount, forbid that". After each change rerun the old test questions, or you will fix one mistake and create another. Keep the final version, with its date, in a document and update it first when prices change. Ready samples are in [AI prompts for business: 25 ready prompts and how to adapt them](/en/blog/ai-prompts-for-business/), and standing instructions are covered in [What is a system prompt: meaning, example and template](/en/blog/what-is-a-system-prompt/).

## When you do not need this

Writing a prompt for a one-off simple question wastes time. The method pays off where a task repeats: customer replies, a report format, a content plan. Prompts that give legal, medical or financial answers need review by a specialist. Do not put customers' personal data into test questions.

## Questions and answers

### Will a ChatGPT prompt work in another tool?

The structure usually carries over, but the style of answers differs. Test again in each tool.

### Must the prompt be in English?

No. If you state the answer language and tone clearly, a prompt in another language works too.

### Why do answers differ each time?

The model writes probabilistically. Fix the important facts in the prompt and add examples.

### How many questions should I request?

About five; too many drag the process out.

## Conclusion

Ask for questions first, then the prompt, and test it in a fresh chat. Three test situations reveal weak spots quickly. If enquiries are getting lost in messages, look beyond the prompt at the whole process and start with a free audit.

## More on this topic

- [How to use examples in prompts correctly](/en/blog/how-to-use-examples-in-prompts-correctly/)
- [Why AI gives generic answers and how to fix it](/en/blog/why-ai-gives-generic-answers-and-how-to-fix/)
- [AI prompts for business: 25 ready prompts and how to adapt them](/en/blog/ai-prompts-for-business/)
