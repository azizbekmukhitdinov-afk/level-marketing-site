---
title: What is an AI token? Meaning, counting and cost
description: An AI token is the unit of text a model reads and writes. Learn how tokens are counted, why some languages use more, and how to estimate API costs with an example.
date: 2026-12-25
slug: what-is-an-ai-token
type: article
tags: AI token, artificial intelligence, API, LLM, cost
key: token-ai-nima
rubric: biznes
cohort: biz
---

An AI token is the small unit of text that a language model reads and writes: a whole word, part of a word, a punctuation mark or a space. Models do not work with letters or words directly. Both the size of a conversation and the price of API usage are measured in tokens.

## How text is split into tokens

A tokenizer cuts the text into pieces and turns each piece into a number before the model sees it. A common word may be a single token, while a rare or long word is split into several.

The [OpenAI help centre](https://help.openai.com/en/articles/4936856) gives a rough rule for English (as of December 2026): one token is about four characters, or three quarters of a word. Uzbek and Russian, with their long endings, usually need more tokens for the same meaning. For an exact figure, run your own text through the tokenizer of the model you plan to use.

## Input tokens versus output tokens

Input tokens are everything you send; output tokens are what the model writes back. Price lists show them separately, and output usually costs more.

| Type | What it includes | How to reduce it |
|---|---|---|
| Input | instructions, question, document, chat history | do not send text you do not need |
| Output | the model's reply | set a length limit |
| Cached | identical text sent again and again | keep the fixed part at the start, if the service supports caching |

The chat history is sent again with every message, so the last question in a long chat weighs far more than the first one.

## How to estimate token cost: a worked example

The formula is: cost = (input tokens × input price + output tokens × output price) ÷ 1,000,000.

Illustrative example: a chatbot for a shop in Tashkent answers 100 questions a day, using 2,000 input and 300 output tokens each. Assume $1 per million input tokens, $4 per million output tokens and a rate of 12,500 UZS per dollar. Take real prices from the provider and the real rate from the Central Bank.

1. Input: 100 × 2,000 × 30 = 6 million tokens = $6.
2. Output: 100 × 300 × 30 = 900,000 tokens = $3.60.
3. Total: $9.60 a month, or about 120,000 UZS.

Replace these numbers with yours. For subscriptions, API fees and hidden expenses, see [what AI costs a small business](/en/blog/ai-costs-for-business/).

## From Level Marketing's experience: price the finished job, not the token

Level Marketing is a marketing agency in Tashkent with more than 25 specialists and over 200 projects behind it. Our own CRM has an AI assistant that checks the quality of sales calls and reminds the team about leads nobody has called. Our general advice is to ask what one completed task costs, not what the model costs.

Replying to an enquiry may cost a fraction of a cent, while getting that enquiry from advertising costs much more. Across our ad accounts, the average lead-form cost is $1.59 in education and $1.89 in B2B and production. Trimming context until answers become vague is therefore usually a bad trade: a lost lead is worth more than the tokens saved. Make the answers correct first, then shorten the instructions.

If you want to see where AI really fits between your ads and your sales team, ask for a [free audit](/en/request/).

## Why tokens matter: limits and context

The number of tokens decides how much text a model can consider at once. This limit is called the context window. A very large document may not fit, or may lower the quality of the answer. In that case you split the text, or use [RAG](/en/blog/what-is-rag/) to pass in only the relevant passages.

A copyable instruction that saves tokens:

> Answer in no more than five sentences. Use only the passage below. If it does not contain the answer, write "no information".

If you plan to connect a model to your own software, the guide to [using AI through an API](/en/blog/ai-api-for-business/) explains how to control spending.

## How to use fewer tokens: a checklist

The simplest way to pay less is to give the model only what the task needs. Review this list once a month:

- the fixed instruction is short and free of repetition;
- only the relevant part of the price list is sent, not the whole catalogue;
- a new chat is opened for a new topic;
- the reply length is limited;
- a cheaper model has been tested for simple jobs such as sorting;
- a monthly spending limit is set in the provider account.

In the illustrative example, cutting input from 2,000 to 1,000 tokens lowers input cost from $6 to $3. Recheck 20 real questions after every change, because a removed sentence may have held a price or warranty condition.

## Questions and answers

### How many words are 1,000 tokens?

About 750 words in English. Other languages usually fit fewer words, and the exact number depends on the model.

### Is a token the same as a character?

No. A character is one letter or digit, while a token contains one or several characters.

### Are tokens counted on free plans?

Yes, even when no counter is shown. That is why long chats hit limits sooner.

### Do images and audio become tokens too?

In many models they do. The documentation of each service explains how they are counted.

## Conclusion

A token is the unit of work of an AI model. To know your costs, count input and output tokens for one task, multiply by the monthly volume and compare the result with what the task is worth. Before adding AI to your sales process, request a [free audit](/en/request/).

## More on this topic

- [Using AI through an API: tokens, integrations and cost control](/en/blog/ai-api-for-business/)
- [What AI costs a small business: seats, API and hidden costs](/en/blog/ai-costs-for-business/)
- [How to write prompts: role, context, task and format](/en/blog/how-to-write-prompts/)
