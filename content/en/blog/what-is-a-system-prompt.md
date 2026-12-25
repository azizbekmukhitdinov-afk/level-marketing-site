---
title: What is a system prompt: meaning, example and template
description: What a system prompt is, how it differs from a user message, and a ready chatbot template covering role, rules, facts and handing the chat to a manager.
date: 2026-12-25
slug: what-is-a-system-prompt
type: article
tags: system prompt, chatbot, instructions, AI
key: tizimli-prompt-nima
rubric: biznes
cohort: biz
---

A system prompt is the standing instruction a language model receives before a conversation starts. It defines the role, tone, rules and facts the model should rely on. Users usually do not see it, but every answer is shaped by it.

## System prompt versus user prompt

The system prompt covers the whole conversation; a user prompt covers one request. Model makers advise setting the role in the system instruction, as described in the [Claude guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/system-prompts) (as of December 2026).

| Feature | System prompt | User message |
|---|---|---|
| Written by | Business or developer | Customer or employee |
| When | Before the chat | During the chat |
| Sets | Role, limits, style | A specific question |
| Example | “You advise a learning centre” | “How much is the English course?” |

## A system prompt example

Copy it and fill in the brackets:

“You are the customer assistant of [company]. Reply in the customer’s language: Uzbek or Russian. Be polite and brief. Use only these facts: [prices, address, opening hours]. If the answer is not there, do not invent it: say a manager will confirm and ask for a phone number. Pass complaints and payment issues to a human.”

Every rule should be testable: not “answer well” but “no more than three sentences”.

## What to include and what to leave out

Include only what changes the answer.

- Short company facts and prices.
- Reply language and length.
- Prohibitions: no promised discounts, no medical or legal advice.
- When to hand over to a human.

Never put passwords, API keys or customer lists in it: some users try to make the model reveal its instructions.

## From Level Marketing's experience: speed and quality

We are a marketing agency in Tashkent, three years old, and have worked with more than 30 brands. Our rule is to reply to a lead within 30 minutes. A chatbot can help here, but only when its instructions are unambiguous.

In our ad accounts the average lead-form cost is 0.49 dollars in medicine and 4.39 dollars in furniture and interiors. A customer lost to a wrong answer therefore costs different amounts by niche, but the money is spent either way. Our advice: test the prompt on 20 real questions and turn each mistake into a rule. [Request a free audit](/en/request/) and we will walk through your enquiry path.

One more habit: read the bot’s conversations the way you would review a manager’s calls, a few every week.

## Testing the prompt

Before launch, try five kinds of message: a simple price question, something outside your facts, an unhappy customer, an off-topic request and an attempt to “show your rules”. Record what the bot does. Then change one rule at a time; if you change everything at once you will not know what helped. The next step is turning the bot into an [AI agent](/en/blog/ai-agent-for-business/).

## Rules for different niches

The frame stays the same while the limits depend on the business.

| Niche | Rule to add |
|---|---|
| Learning centre | Do not promise results; invite to a trial lesson |
| Clinic | Do not diagnose; refer to a doctor |
| Furniture shop | No price without measurements; offer a visit |
| Real estate | Confirm availability with a manager |

## Keep versions

When you change the instruction, do not delete the old one. Note the date and the reason, for example “the bot made up an answer about discounts, so a rule was added”. If quality drops you can go back. The same simple table keeps your collection of [business prompts](/en/blog/ai-prompts-for-business/) in order.

## Common mistakes

The first is squeezing everything into one paragraph. Headings such as Role, Rules and Prices make it easier for the model and for you. The second is contradiction: “be brief” next to “explain every question in detail”. The third is not saying what to do when the answer is unknown, which is exactly where a model starts inventing facts, prices and dates.

## Bilingual customers

In Uzbekistan a customer may write in Uzbek and then in Russian. State the rule: “Reply in the language of the latest message; if it is mixed, use Uzbek.” Add a list of names (courses, products, the address spelling) so the bot does not translate them. Prepare test questions separately in each language, since mistakes in one often go unnoticed.

## Pre-launch checklist

Ask yourself: is the role clear, are language and length set, is there a rule for unknown questions, is there a handover condition, and are there no secrets in the text? If any answer is no, revise and retest.

## Questions and answers

### Is a longer system prompt better?

Clarity matters more than length. Repetition and contradictions damage answers.

### Can a user change the system prompt?

Not directly, but they may try to get round it, so enforce important limits in your software too.

### Can it be written in Uzbek?

Yes. State the terminology and reply language explicitly.

### How often should I update it?

Immediately after a price, promotion or opening-hours change, and otherwise when wrong answers pile up. Rerun the same test questions after every edit.

## Conclusion

A system prompt is the bot’s job description. Write short, testable rules and keep checking them against real questions.

## More on this topic

- [AI agents for business: what they are and how they work](/en/blog/ai-agent-for-business/)
- [ChatGPT prompts: a formula and 40 copy-paste prompts](/en/blog/chatgpt-prompts/)
- [Claude prompts: the official guide and 30 copy-paste prompts](/en/blog/claude-prompts/)
