---
title: What is an embedding? Meaning as numbers, explained
description: An embedding turns the meaning of text or images into a list of numbers. See how semantic search works, where businesses use it and how to test it yourself.
date: 2026-12-25
slug: what-is-an-embedding
type: article
tags: embedding, artificial intelligence, semantic search, RAG, data
key: embedding-nima
rubric: biznes
cohort: biz
---

An embedding is a way of writing the meaning of a word, sentence, document or image as a list of numbers. Texts with similar meaning get similar numbers. That is how a computer can tell that "do you have anything cheaper?" and "I need a budget plan" ask about the same thing without sharing a word.

## How embeddings work

A special model takes text and returns a vector of hundreds or thousands of numbers. A single number has no readable meaning; what matters is the distance between vectors. The closer their direction, the more similar the texts are considered, often measured with cosine similarity.

The process is:

1. Compute and store an embedding for every passage in your base.
2. Compute one for the user's question.
3. Find the closest passages and show them, or pass them to an [LLM](/en/blog/what-is-an-llm/).

## Keyword search versus embedding search

| Feature | Keyword search | Embedding search |
|---|---|---|
| Compares | matching words | meaning |
| Synonyms | often missed | found |
| Product codes, phone numbers | very precise | can be wrong |
| Setup | simple | needs a model and a database |

A shop catalogue therefore usually combines both: codes are searched by keyword, while "a bright lamp for a child's room" is searched by meaning.

## Where businesses use embeddings

- finding the right passage in a chatbot built with [RAG](/en/blog/what-is-rag/);
- grouping reviews and enquiries by similarity;
- recommending similar products;
- spotting duplicate requests and product cards;
- searching an archive of internal documents.

An embedding does not write answers; it only finds what is close.

## From Level Marketing's experience: customers say the same thing ten ways

Level Marketing is a marketing agency in Tashkent. We work with more than 30 brands and have managed over $600,000 of ad budgets in Meta accounts. People can write the same need in many ways, so our advice is to count objections by meaning rather than exact words. "Too expensive", "I will think about it" and "later" each call for a different reply.

Money matters too. Across our accounts the average lead costs $0.39 for electronics and tool shops and $2.02 in real estate. When leads are cheap there are many of them and manual sorting gets hard, which is where grouping helps. First, though, have an operator label 100 enquiries by hand and compare the machine against that.

We can discuss how to organise your enquiry flow in a [free audit](/en/request/).

## Testing embeddings: a template table

Take ten questions and write down what the system should find. Illustrative example:

| Question | Expected section |
|---|---|
| Can you bring it home? | delivery |
| Can I pay in parts? | instalments |
| Where do I go if it breaks? | warranty |
| Are you open at weekends? | opening hours |

If the right section comes first in nine of ten cases, you can start. Test Uzbek, Russian and mixed scripts separately, since a model understands languages unevenly.

## Cost and limits

Embeddings are usually much cheaper than generating answers, but prices and models change, so check the provider's page for the position as of December 2026. If you switch models, every document must be recalculated because the vectors are not compatible. Before sending personal data to an outside service, read the [legal requirements](https://lex.uz/docs/4396419). To estimate spending, it helps to know [what a token is](/en/blog/what-is-an-ai-token/).

## Illustrative example: a furniture shop's enquiry archive

A shop receives 800 enquiries a month and operators record them as free text. The manager wants to know what customers complain about. Counting by words treats "late", "not delivered" and "nobody came on the promised day" as three topics. Grouping by embeddings puts them together as delivery delays.

Then:

1. Read ten messages from each group and name it.
2. Split mixed groups by hand.
3. Give the three largest groups an owner and an action.
4. Compare the shares again a month later.

If 120 of 800 messages are about delivery, that is 15%. A fall to 8% in two months suggests the action worked.

## Common mistakes

- passages that are too large, so ten topics blur into one vector;
- passages that are too small and lose context;
- old documents left in the base;
- showing results to customers without testing;
- reading a similarity score as a confidence percentage.

## Who checks the results

Give one person responsibility for the test table. Once a month they add new questions, record cases where the right section was not found and pass these to the document owners.

## Questions and answers

### What is a vector database?

A database that stores embeddings and quickly finds the closest ones.

### Are embeddings only for text?

No. They can also represent images, audio and products.

### Can I set this up myself?

Ready chatbot services do it automatically inside; a custom solution needs a developer.

### Do embeddings protect data?

No, numbers are not encryption. Protect them like the original information.

## Conclusion

An embedding adds an understanding of meaning to search. Start with a small test table and keep ordinary search for codes and numbers. We can work out where it fits in your sales process during a [free audit](/en/request/).

## More on this topic

- [AI chatbot for a website: when it pays off and how to set it up](/en/blog/ai-chatbot-for-website/)
- [AI for data analysis: cleaning, pivots and checking the maths](/en/blog/ai-for-data-analysis/)
- [Using AI through an API: tokens, integrations and cost control](/en/blog/ai-api-for-business/)
