---
title: How to build a Q&A bot with AI in six steps
description: How to build a Q&A bot with AI: a knowledge base template, ready prompts, choosing between a Gem, ChatGPT Projects and a Telegram bot, and a test table.
date: 2026-12-26
slug: how-to-build-a-q-a-bot-with-ai
type: article
tags: AI, chatbot, Q&A, Telegram bot, prompts
key: ai-bilan-savol-javob-boti-yasash
rubric: biznes
cohort: biz2
---

How to build a Q&A bot with AI: collect customer questions and approved answers into a knowledge base, tell the AI to answer only from it, test it with real questions and hand difficult cases to a person. The main work is not code but a clear list of answers.

## Which kind of bot you need

It depends on who will use it: staff or customers.

| Option | For whom | What you need |
|---|---|---|
| A Gem in Gemini | staff and owner | Google account, instructions and files |
| ChatGPT Projects | internal team work | ChatGPT account, files |
| Telegram bot | customers | a builder or developer, AI connection |
| Website chat | site visitors | a ready service or integration |

A Gem lets you write instructions and add files ([Gemini help](https://support.google.com/gemini/answer/15235603)). Custom GPTs in ChatGPT were retired on 11 December 2026 (some Enterprise and government workspaces keep them until 28 February 2027) ([OpenAI help](https://help.openai.com/en/articles/8554407)), so do not build a new bot on them. See [ChatGPT Projects and GPTs](/en/blog/chatgpt-projects-and-gpts/) for projects.

## Knowledge base template

Bot quality depends on this file, one record per question:

| Field | Example (illustrative) |
|---|---|
| Question | How much is the English course? |
| Other wordings | price, monthly fee, cost |
| Answer | Beginner group 600,000 soums a month, 3 lessons a week |
| Updated on | 2026-12-20 |
| Hand to a person | if a discount is asked |

Gather at least 30–50 questions from Direct and Telegram chats, calls and operator notes. For wording answers see [Saved replies library: answers to 15 questions for DMs and calls](/en/blog/saved-replies-library/).

## Build it in six steps

1. **State the goal in one sentence:** for example, "answer course questions and book a trial lesson".
2. **Prepare the base** and remove outdated prices.
3. **Write the instructions** (prompt below).
4. **Connect the tool:** Gem, Projects or a Telegram builder. For Telegram start with BotFather using [How to create a Telegram bot](/en/blog/create-a-telegram-bot/).
5. **Test with 20 questions.**
6. **Add a handover to a person** and review answers weekly.

## Ready prompts

Replace the brackets with your own details.

**Main instruction:**
> You are the assistant of [company]. Answer only from the attached knowledge base. If the answer is not there, say "I will check and a manager will write" and ask for a phone number. Never invent prices, discounts or promises. Reply in 3–4 sentences in the customer's language: Uzbek or Russian.

**Find gaps:**
> Here are 100 customer messages. Which questions are missing from my base? Rank them by frequency.

**Test questions:**
> Using the base, write 20 hard customer questions, including typos, mixed languages and questions not in the base.

**Tone check:**
> Rewrite these answers politely and shorter without changing any fact.

Basics: [How to write prompts](/en/blog/how-to-write-prompts/).

## From Level Marketing's experience: speed and control

We are a marketing agency in Tashkent: 3 years old, more than 25 specialists. Our rule is to reply to a lead within 30 minutes. In our own CRM an AI assistant checks the quality of sales calls and reminds the team about leads with no call: the machine watches, a person talks.

We suggest the same for a bot: let it answer the first question at once, and move price negotiation and complaints to a person. Keep a list of unanswered requests. If you want to design lead handling from ads together with a bot, [request a free audit](/en/request/).

One more point for leads from ads: a customer may write in one channel and expect an answer in another, so names, phones and questions collected by the bot should land in one place with the chat history.

## Test table

The example below is illustrative.

| Test question | Expected answer | Result |
|---|---|---|
| "How much is it?" | price from the base | correct |
| "Any discount?" | handover to manager | bot promised one itself: error |
| "Where are you?" | address and landmark | correct |
| Question not in base | "we will check and write" | correct |

For each error find the cause: missing from the base, unclear instruction or a misread question. Fix it and send the same questions again.

## What not to upload

Keep customer phone numbers, passport data, card numbers, salaries and passwords out of the base. Remove names and numbers from chats before giving them to AI. Rules are in [AI and data privacy](/en/blog/ai-data-privacy/). A bot can also invent facts; see [AI hallucinations](/en/blog/ai-hallucinations/).

## What to watch after launch

Once a week read 20–30 chats and note unanswered questions, handovers to a person, wrong answers and phone numbers left. When a price or schedule changes, update the base first and retest. Appoint one owner: a bot with no owner starts quoting old prices. Tell customers they are talking to a bot and let them ask for an operator.

## Questions and answers

### Do I need a developer?

Not for an internal helper. A customer Telegram bot that passes leads to a CRM often needs one.

### Can the bot reply in Uzbek?

Modern models understand and write it, but test spelling and tone.

### Is it free?

A free plan may cover an internal test. A Telegram bot and API use usually cost money; check the official page.

### Will it replace the operator?

It takes repeat questions; complaints, deals and sensitive cases stay with people.

## Conclusion

First a base of precise answers, then strict instructions, then testing and a human handover. We can discuss which option fits your business in a [free audit](/en/request/).

## More on this topic

- [What is a chatbot? Types, example and business use](/en/blog/what-is-a-chatbot/)
- [How to create a Telegram bot: from BotFather to your first lead](/en/blog/create-a-telegram-bot/)
- [AI chatbot for a website: when it pays off and how to set it up](/en/blog/ai-chatbot-for-website/)
