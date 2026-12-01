---
title: How to write prompts: role, context, task and format
description: How to write prompts for business: role, context, task, format, examples and constraints, a bad vs good prompt table, iterating, and a prompt library for your team.
date: 2026-12-01
slug: how-to-write-prompts
type: article
tags: prompts, AI, ChatGPT, business
key: prompt-yozish-qoidalari
rubric: biznes
---

An AI answer cannot be better than your request. "Write a post" produces generic text that would fit anyone, because the AI knows nothing about your business, your customer or your goal. This article covers the six parts of a prompt, the difference between a bad and a good request, how to iterate on an answer and how to store prompts for a team.

## What a prompt is and why it works like a brief

A prompt is a task for the AI. Think of it as a brief for a new hire who is smart and fast but on their first day at your company. Tell them "reply to the customer" and they will guess who, about what and in which tone. Guessing produces average results.

AI developers recommend the same approach themselves: be clear and direct, give context, show examples and improve results by testing. See the [Anthropic guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) and the [OpenAI guide](https://platform.openai.com/docs/guides/prompt-engineering) for details. The rules below adapt those principles to small business tasks.

## The 6 parts of a good prompt

| Part | Question | Example |
|---|---|---|
| Role | Who is the AI answering as? | "You are a sales manager at a furniture store in Tashkent" |
| Context | What is the situation? | Product, price, who the customer is, what happened |
| Task | What exactly is needed? | "Write 3 reply options" |
| Format | What should the output look like? | Table, list, up to 80 words, in Uzbek |
| Example | What does good look like? | An excerpt from a strong past reply |
| Constraints | What is off limits? | "Do not promise a discount, do not change the price" |

You do not need every part every time. A simple question needs only the task and format. But customer-facing text, ads and reports need all six.

### Role

The role tells the AI which knowledge and tone to use. "Explain as an experienced accountant" and "explain to a 14-year-old" give very different answers to the same question. A role is not magic, though: without context it only changes the tone.

### Context

This is the part people skip most often. The AI does not know your prices, delivery terms or which language your customers speak. The more precise the context, the less the AI invents. Just do not paste confidential data such as customer phone numbers, contract amounts or passwords.

### Task and format

One main task per prompt. Instead of "write a post, an ad and a content plan", three separate requests work better. Name the format precisely: word count, table columns, language, formal or informal address.

### Example and constraints

One good example beats ten descriptions. Instead of explaining your brand voice, give 2–3 of your best posts. Constraints protect you from costly mistakes: "use only the information provided; if you do not know, say so".

## Bad vs good prompts

| Task | Bad prompt | Good prompt |
|---|---|---|
| Customer reply | "Reply to the customer" | "You are a beauty salon administrator. A client's review complains she waited 20 minutes. Apologise, explain why (the stylist ran late with the previous client), offer a convenient time for the next visit. Up to 60 words, polite form" |
| Ad copy | "Write an ad for courses" | "English course, ages 16–25, IELTS 6.5 goal, 3 months, free trial lesson. 5 headline options, each from a different angle (result, time, price, fear, social proof). Up to 40 characters" |
| Analysis | "Analyse sales" | "The table below has 3 months of sales. Which product's share fell, in which month and by how much? Use only the table's numbers, give the conclusion in 5 points" |
| Editing | "Improve this" | "Cut the text by 30%, keep the numbers, replace bureaucratic words with plain ones, list what changed separately" |

The difference is precision, not length. A good prompt leaves the AI nothing to guess.

## Worked example: improving one request three times

Illustrative example. A building materials store owner needs an Instagram post about a cement promotion.

- **Attempt 1:** "Write a post about a cement promotion." Result: generic text, "quality product, affordable price", lots of emoji. Not usable.
- **Attempt 2:** context added: M400 cement, 50 kg bags, regular price 75,000 soums, promotion price 68,000 soums, free delivery from 20 bags, until 15 December. Result: accurate numbers, but the tone reads like a slogan.
- **Attempt 3:** example and constraints added: an excerpt from the store's most-saved post, "write the way builders talk, no unnecessary adjectives, end with a link to the request form on the website". Result: nearly ready to publish; one sentence needed editing.

Illustrative calculation: 20 bags × 68,000 = 1,360,000 soums. That figure can go in the post too, because the customer sees right away what they will pay. Still, check any amount the AI calculates yourself.

The key lesson: reaching the third version took 10 minutes, but now it is a template, and future promotions only need new numbers.

## Iterating: a conversation, not a single command

The first answer is a draft. Instead of starting over, give precise feedback:

- "Option 2 is good, but the first sentence is long. Cut it to 10 words."
- "The tone is too formal. Friendly, but no jokes."
- "Do not mention the price; offer only the trial lesson."
- "Why this conclusion? Which number did you rely on?"

The last question matters most: AI can be wrong in a confident voice. When numbers, laws or facts are involved, ask for the source and check it yourself. For tasks where AI should not be trusted at all, read [what not to delegate to AI](/en/blog/what-not-to-delegate-to-ai/).

If three or four rounds of feedback do not improve the answer, the problem is usually the prompt: missing context or a missing example. Rewrite the prompt instead of continuing the chat.

## Saving prompts for a team

A good prompt is a company asset. If every employee writes prompts from scratch, quality depends on the person. Set it up like this:

- **Library.** A shared document or sheet: task name, prompt text, author, last updated date, sample output.
- **Variables.** Mark the parts that change in square brackets: [product], [price], [deadline]. Staff fill in only those.
- **Owner.** One person updates the library and removes outdated prompts.
- **Review rule.** A person reads every AI text before it reaches a customer.

A prompt library is really part of your [business SOPs](/en/blog/business-sops/): it records how work gets done. If you need ready-made samples, start with [50 ready-to-use marketing prompts](/en/blog/marketing-prompts/), and for a staff training plan see [training your team on AI](/en/blog/train-team-on-ai/).

## 4 techniques for complex tasks

For a simple post the six parts above are enough. For analysing a report, drafting a strategy or working with a long document, these techniques noticeably improve the result:

- **Let it ask first.** End the prompt with "before you start, ask me 5 clarifying questions". The AI finds what is missing, and your answers fill in the context.
- **Break it into steps.** Instead of one large request, use a chain: structure first, then each section, then a final edit. You check the output at every step, so an error does not carry forward.
- **Separate the data.** When you paste a table or text, mark it clearly: "The data is below, inside triple quotes." That way the AI does not mix up the task and the data.
- **Make it check itself.** After the answer, ask: "Compare your answer with the task's requirements: which requirement was not met?" This simple question often exposes errors in length, format and numbers.

These techniques take time, so use them where the result affects money or reputation.

## Common mistakes

- A role with no context: "you are a marketer", and not a word about the product.
- Five tasks in one prompt.
- No format specified, then trimming long text by hand.
- Accepting facts and statistics from AI without a source.
- Pasting confidential data into a prompt.
- Not saving a prompt that worked and writing from scratch every time.

## Questions and answers

### Can I write prompts in Uzbek?

Yes. Modern AI tools understand Uzbek requests, but answer quality depends on the tool. If the result is weak, write the prompt in Russian or English, ask for the answer in Uzbek and compare. For differences between tools, see [ChatGPT or Gemini](/en/blog/chatgpt-or-gemini-for-business/).

### How long should a prompt be?

Long enough to hold the information needed. A simple question needs one line; a customer reply template is typically 80–150 words. What matters is not length but leaving nothing for the AI to guess.

### Should I hire a "prompt engineer"?

A small business usually does not need one. Five to ten good templates per department and one person who keeps them updated are enough.

### Why does the same prompt give a different answer each time?

AI generates the text afresh each time, so answers vary slightly. For consistency, give an example and a strict format, and for important tasks ask for several options and pick the best.

## Conclusion

A good prompt is a good brief: role, context, task, format, example and constraints. Treat the first answer as a draft, improve it with precise feedback and save prompts that work in a team library. If ads and content made with AI are not delivering, book a free audit with Level Marketing and we will work out together whether the issue is the copy or the setup.

## More on this topic

- [50 ready-to-use marketing prompts: posts, ads, customer replies](/en/blog/marketing-prompts/)
- [How to use ChatGPT for business: a starter guide for owners](/en/blog/how-to-use-chatgpt-for-business/)
- [How to use Gemini for business: 10 practical tasks](/en/blog/how-to-use-gemini-for-business/)
