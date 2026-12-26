---
title: How to use examples in prompts correctly
description: How to use examples in prompts correctly: how many you need, how to separate them, a ready customer reply template and the mistakes to avoid.
date: 2026-12-27
slug: how-to-use-examples-in-prompts-correctly
type: article
tags: artificial intelligence, prompts, examples, Claude, ChatGPT
key: promptga-misol-va-namunalarni-togri-berish
rubric: biznes
cohort: biz3
---

How to use examples in prompts correctly: show the result you want alongside the description of the task. Examples should resemble your real work, differ from one another and be clearly separated from the instructions. The Claude prompting guide suggests three to five good samples, while a single one tends to get copied.

## Why examples help

Tone and format are hard to put into words: "friendly but professional" means something different to everyone. Two samples show sentence length, form of address and structure at once. Anthropic's documentation calls examples one of the most reliable ways to steer format, tone and structure ([Claude prompting guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)). The terms are explained in [What is zero-shot and few-shot prompting: examples](/en/blog/what-is-zero-shot-and-few-shot-prompting/).

OpenAI suggests a stepwise route: try the instruction alone first and, if the result falls short, add a few input and answer pairs. So not every request needs examples.

## What a good example looks like

Three requirements: relevant, varied, separated.

| Requirement | Good | Poor |
|---|---|---|
| Relevant | a reply to a real customer question | a text from another sector found online |
| Varied | price, timing and complaint | three nearly identical questions |
| Separated | `<example>` tags or a clear heading | mixed into the instructions |
| Correct | facts checked | an old price |

A model copies accidental details too. If all three replies start with "Sure!", the fourth will as well. Vary openings, length and wording on purpose.

## From Level Marketing's experience: where samples come from

Level Marketing is a marketing agency in Tashkent with more than 25 specialists, trusted by more than 30 brands. In our process strategy, content, launch and optimisation follow one another, and optimisation is where you see which content worked.

That shapes our advice on choosing samples: take what produced results, not what you like. We transcribed about 3,000 of our own ad videos and compared attention, viewing and cost per lead. If you have an ad account or a message archive, use the ads that brought the cheapest enquiries as samples. Mind the niche: across our ad accounts the average lead costs $1.59 in education and $2.02 in real estate, so a "winning" text from another sector may not suit yours. We can review your creatives together in a [free audit](/en/request/).

## A ready template: customer replies

Copy it and fill the square brackets. The samples are illustrative.

> You are the administrator of [business name]. Answer the customer's question briefly. Use only these facts: [price, address, opening hours].
> The examples below show tone and structure; do not copy them word for word.
>
> <example>
> Question: How much is it?
> Answer: The service starts at [amount] soums and depends on [what]. Could you send the size or a photo so I can calculate it?
> </example>
>
> <example>
> Question: Can I come today?
> Answer: We are open until [time] today. Which time suits you? I will book it.
> </example>
>
> <example>
> Question: You promised it for yesterday and it is not ready.
> Answer: I am sorry for the trouble. Please send your order number; I will check its status and reply by [time].
> </example>
>
> Now answer this question: [new question].

Three samples cover three situations: price, visit and complaint. Without a complaint sample the model may answer an unhappy customer in a cheerful voice.

## Common mistakes

1. A single example, so every answer becomes its copy.
2. A bad example labelled "do not do this". The model picks up those phrases too; show a good one instead.
3. Real customer names and phone numbers in the sample. Replace them with "Customer A".
4. An expired promotion or price inside an example.
5. Too many samples, which bury the instructions.

## How to check the result

Ask questions that were not in the examples: a request for a discount, a question in Uzbek, an off-topic one. Score the answers on three points: are the facts right, does the tone fit, was a sample copied. If a mistake repeats, add one more example for that case. If the whole team uses the template, keep it in one document and update it when prices change. Other techniques: [Types of prompts: 10 techniques with examples](/en/blog/types-of-prompts/).

## Questions and answers

### How many examples are enough?

Anthropic suggests three to five for Claude. After that, let testing decide.

### Can the model write the examples itself?

Yes, but verify the facts yourself and keep only the best ones.

### Are `<example>` tags required?

No. What matters is that samples stand apart from instructions; a heading such as "Example 1" works.

### Can the examples be in another language?

A sample in the answer language shows tone more precisely. For Uzbek replies give Uzbek examples.

## Conclusion

An example is the shortest way to say "like this". Give three to five relevant, varied and separated samples, then test on new questions. If the replies are good but enquiries are still scarce, it is time to check the offer itself, and a free audit is a good start.

## More on this topic

- [How to ask ChatGPT to write a prompt](/en/blog/how-to-ask-chatgpt-to-write-a-prompt/)
- [Why AI gives generic answers and how to fix it](/en/blog/why-ai-gives-generic-answers-and-how-to-fix/)
- [Claude prompts: the official guide and 30 copy-paste prompts](/en/blog/claude-prompts/)
