---
title: What is zero-shot and few-shot prompting: examples
description: What zero-shot and few-shot prompting mean, how to give an AI model a task with or without examples, a copyable template, when to use each and common mistakes.
date: 2026-12-25
slug: what-is-zero-shot-and-few-shot-prompting
type: article
tags: zero-shot, few-shot, prompting, AI
key: zero-shot-va-few-shot-nima
rubric: biznes
cohort: biz
---

Zero-shot and few-shot are two ways of giving a task to a language model. In zero-shot prompting you write only the instruction, with no samples. In few-shot prompting you add two to five finished examples to the instruction, and the model follows their pattern. A “shot” simply means an example shown inside the prompt.

## Zero-shot versus few-shot

The difference is what the model sees. In [the GPT-3 research paper](https://arxiv.org/abs/2005.14165) the model was tested in zero-shot, one-shot and few-shot settings, and no retraining was required.

| Method | What you provide | Best for | Weak point |
|---|---|---|---|
| Zero-shot | Instruction only | Simple, clear tasks | Tone and format can drift |
| One-shot | Instruction and 1 example | Format matters | The model may copy the example |
| Few-shot | Instruction and 2–5 examples | Classification, brand voice | Longer prompt |

## A zero-shot example

A simple request needs no samples:

“Label this customer message with one word: price, address or complaint. Message: ‘How much is the course?’”

The model will most likely answer “price”. When categories are clear and do not overlap, examples are optional. For ready wording see these [ChatGPT prompts](/en/blog/chatgpt-prompts/).

## A few-shot template

Few-shot helps when the line between categories is blurry. Copy this table and swap in your own messages:

| Customer message | Category |
|---|---|
| “Are there evening classes?” | schedule |
| “Can I pay in instalments?” | payment |
| “Nobody called me back yesterday” | complaint |

Then write: “Now label the next message the same way: …”. Keep the samples varied: if every example is about price, the model will overlook other categories.

## From Level Marketing's experience: show what good looks like

We are a marketing agency in Tashkent with more than 25 specialists. We transcribed about 3 000 of our own ad videos and compared hook rate, hold rate and lead cost. The practical lesson also applies to AI: to get good copy, show the model what you count as good.

We suggest collecting your brand’s three strongest posts and using them as few-shot samples. Remove customers’ personal data from any example. If a model sorts enquiries, give at least one sample per category and check its answers by hand during the first week. To look at your marketing together, [request a free audit](/en/request/).

The same habit helps when approving copy: once a team writes down what it considers good, review stops being a debate about taste.

## Which method to choose

Start with zero-shot, since it is faster. Move to examples when the format or tone keeps slipping.

1. State the task with a verb: classify, shorten, translate.
2. Run zero-shot on 10 real messages.
3. Note where the model went wrong.
4. Add examples of exactly those cases.
5. Test the same 10 messages again.

That way you rely on results, not guesses. More techniques are in [AI prompts for business](/en/blog/ai-prompts-for-business/).

## Mistakes when choosing examples

Few-shot output depends on the samples, so picking them matters more than the wording around them.

| Mistake | Effect | Fix |
|---|---|---|
| All samples from one category | The model picks only that one | One sample per category |
| Very long samples | Answers grow long too | Write at the length you want |
| Mixed formats | Uneven output | Use one layout |
| Old price or promotion | Wrong information is repeated | Refresh samples |

## A table for comparing the two

Fill in this illustrative table and the choice shows up in numbers. Take 20 real customer messages and run each both ways.

| Measure | Zero-shot | Few-shot |
|---|---|---|
| Correct labels out of 20 | … | … |
| Manual corrections | … | … |
| Prompt length | short | longer |

If the difference is small, choose the shorter version: staff find it easier to use. Note the date, because it is worth repeating the test after a model update.

## Fixing the answer format with examples

Samples teach form as well as content. If the reply has to go into a spreadsheet or CRM field, write every example in exactly that shape, for instance: “category: payment | urgent: no | next step: manager call”. A model usually copies the separators too, which makes the output easy to filter.

A workable order is a short instruction, then the examples, then the new message. Separate the samples with a line or heading so the model does not read them as new tasks, and check that two similar messages never carry different labels.

## Questions and answers

### Does few-shot train the model?

No. The examples only affect the current conversation; the model’s weights stay the same.

### How many examples are enough?

There is no universal number. Begin with two to five varied samples and add more while quality improves.

### Does zero-shot work in Uzbek and Russian?

Modern models generally understand both, but Uzbek output can contain style and spelling errors, so review it.

### What if an example is wrong?

The model will repeat the mistake. Read your samples before sending.

## Conclusion

Zero-shot gets you started quickly, few-shot gives you a precise format and voice. Compare both on the same test messages and save the winner as a template.

## More on this topic

- [ChatGPT prompts: a formula and 40 copy-paste prompts](/en/blog/chatgpt-prompts/)
- [AI prompts for business: 25 ready prompts and how to adapt them](/en/blog/ai-prompts-for-business/)
- [Claude prompts: the official guide and 30 copy-paste prompts](/en/blog/claude-prompts/)
