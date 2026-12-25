---
title: What is a context window? Limits, tokens and documents
description: A context window is the text a model can see at once. Learn what fills it, what happens when it is full, a worked estimate and ways to save space.
date: 2026-12-25
slug: what-is-a-context-window
type: article
tags: context window, tokens, LLM, artificial intelligence, chatbot
key: kontekst-oynasi-nima
rubric: biznes
cohort: biz
---

A context window is the largest amount of text an AI model can take into account at once when preparing an answer. It is measured in tokens and includes the instructions, the conversation history, any uploaded document and the answer itself. When it fills up, older parts are dropped or the request is refused.

## What fills the context window

| Part | Example | Effect on size |
|---|---|---|
| System instruction | chatbot rules | repeated in every request |
| Conversation history | earlier questions and answers | grows with the chat |
| Document | price list, contract | usually the largest share |
| Answer | the model's text | needs room too |

Token billing is covered in [using AI through an API](/en/blog/ai-api-for-business/), and ready requests are in [AI prompts for business](/en/blog/ai-prompts-for-business/).

## Context versus memory

The context is the "desk" of the current conversation. A memory feature in some services keeps information between chats. Your conversation is not written into the model's weights: a new chat starts without the previous context.

Window sizes differ greatly between models and change quickly, so check the exact figure as of December 2026 in your service's documentation. Plans may limit it as well.

## What happens when it is full

It depends on the service: an error appears, old messages are cut or a summary of them is kept. The sign is a model that "forgets" a condition from the start and suggests again something you rejected. In very long text a detail from the middle may also be missed, so a large window does not mean everything is read equally well.

## Working with long documents

- split into sections and ask about one at a time;
- give a short list of key conditions at the start;
- open a new chat for a new topic;
- take an interim summary into a fresh conversation;
- use RAG to pull in only the relevant passage.

## Illustrative estimate: will the price list fit?

A shop's price list is 40 pages of 2,500 characters, 100,000 characters in all. By the English rule of thumb (one token is about four characters) that is 25,000 tokens; Uzbek or Russian may come out higher, say 40,000. Add 1,000 for instructions, 5,000 for history and 2,000 for the answer, about 48,000. If your model's window is comfortably larger, it fits, but sending that much with every question costs more.

## Why the window is limited

While preparing an answer the model computes how all the pieces of text relate to each other. As text grows, computation and memory rise quickly, so developers set a limit. For users that means longer requests cost more, replies come more slowly and some plans run out sooner.

## Symptoms and fixes

| Symptom | Likely cause | What to do |
|---|---|---|
| The model forgot a condition | history too long | restate it or open a new chat |
| A file will not upload | size limit | split it |
| The answer stopped midway | output limit | say "continue" or ask for less |
| Answer from the wrong section | messy document | add headings and dates |

## A team rule

One topic, one chat. In a long project keep a short status sheet with the goal, decisions made and open questions, and start each new conversation from it. Do not put customers' personal data on it.

## From Level Marketing's experience: give what is needed, not everything

Level Marketing is a Tashkent marketing agency trusted by more than 30 brands. We start each project with a brief and a starting point, taking not all of a client's files but the information the task needs. We advise the same with AI: a short, fresh, checked brief beats a long archive.

The practical side: across our accounts a lead averages $0.49 for clinics and $1.89 in B2B. If a chatbot picks an old price out of a long context and quotes it, that lead is lost. Keep the current price in one place with a date on the document.

A small tip: put a validity date at the top of every document a chatbot reads and move old copies to an archive.

We can help tidy your information flow in a [free audit](/en/request/).

## A template that saves context

> Task: … Key conditions (up to five): … Relevant passage: … Answer length: … Already decided: …

At the end of a long chat, ask the model to "list the decisions made and the open questions in ten lines" and paste that into a new chat. You drop needless history and keep what matters.

## Input limit and output limit

Many services have two separate limits: the overall context window and the maximum length of a single reply. The second is usually much smaller. So you may upload a 100-page document yet not get a full translation in one answer. Split the job into sections, request each separately and attach a short glossary to every request so that terms stay consistent.

## What to check when choosing a tool

Do not rely on the biggest number in an advert. Upload your own longest document and ask three precise questions about facts from the beginning, middle and end. If all three answers are right, the capacity is enough for you. Then read the file and message limits of your plan, since the limit in an app may differ from the one in the API.

## Questions and answers

### Is a larger window always better?

It suits long documents but can be slower and dearer. Choose by task.

### Does the model remember my chat?

Within one chat while it fits. Between chats only if the service's memory is on.

### Do images take space?

In many models yes; they become tokens.

### Does Uzbek text take more room?

Often more than English. A tokenizer gives the exact number.

## Conclusion

The context window is the limit of what a model sees at once. Do not send what is not needed, restate important conditions and use search for large documents. Before adding AI to sales, discuss it in a [free audit](/en/request/).

## More on this topic

- [Using AI through an API: tokens, integrations and cost control](/en/blog/ai-api-for-business/)
- [ChatGPT Projects and GPTs: a reusable assistant for your team](/en/blog/chatgpt-projects-and-gpts/)
- [How to write prompts: role, context, task and format](/en/blog/how-to-write-prompts/)
