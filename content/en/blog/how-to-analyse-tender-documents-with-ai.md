---
title: How to analyse tender documents with AI: method and prompts
description: How to analyse tender documents with AI: a requirements matrix, prompts to copy, deadline table, risky contract clauses and what to verify by hand.
date: 2026-12-27
slug: how-to-analyse-tender-documents-with-ai
type: article
tags: AI, tender, documents, procurement
key: suniy-intellekt-yordamida-tender-hujjatini-tahlil-qilish
rubric: biznes
cohort: biz3
---

To analyse tender documents with AI, extract requirements, deadlines, scoring criteria and risky terms into checking tables. AI speeds up the first read, but confirming every point against a page of the original remains the bidder's job.

## What the analysis should produce

You need decision tables, not a summary. Ask for five outputs:

| Output | Why |
|---|---|
| Requirements matrix | which documents you have or lack |
| Deadline list | submission, questions, guarantee period |
| Scoring criteria | where points come from |
| Rejection grounds | one mistake voids a bid |
| Contract risks | penalties, payment, acceptance |

For the stages of a tender in general see [What is a tender: types, stages and how bids are scored](/en/blog/what-is-a-tender/); public procurement basics are in [Tender basics in Uzbekistan: public procurement for SMEs](/en/blog/tender-basics-uzbekistan/).

## Working order

Collect the full set first: notice, technical specification, draft contract and amendments. Uploading only the main file is the most common mistake, because key requirements often sit in annexes. Make sure scans are read as text by asking the model to quote the first sentence of page twelve. Then give prompts one at a time and require page numbers.

## Prompts to copy

1. "From all attached documents build a table of bidder requirements: requirement, page, supporting document, mandatory or not. Do not add anything not in the text."
2. "List every date and deadline in order with page numbers. Flag unclear or conflicting ones separately."
3. "Extract evaluation criteria and points. Where will we need extra evidence?"
4. "Find clauses in the draft contract that are heavy for the contractor: penalties, payment terms, unilateral termination. Write a clarification question for each."

Example result (illustrative): "Requirement: copy of a similar contract from the past year. Page 7. Document: contract and acceptance act. Mandatory: yes."

## A sample requirements matrix

| Requirement | Page | Do we have it | Owner | Due |
|---|---|---|---|---|
| Registration certificate | 4 | yes | accountant | ready |
| Similar work experience | 7 | partly | director | 3 days |
| Bid security | 9 | no | finance | before submission |
| Technical proposal form | 14 | no | engineer | 5 days |

The values are illustrative. "Partly" needs a decision: is the document enough or should you ask the buyer.

## From Level Marketing's experience: turn the document into a process

Level Marketing is a Tashkent agency, three years old, with more than 25 specialists and over 200 projects. Our work runs in six steps: brief and starting point, strategy with plan against actual, content, launch, optimisation and report. We advise splitting a bid similarly: gather requirements, assign owners, then set an internal review day. Give the final check to someone who did not write the bid, since authors often miss their own gaps. If you are looking for B2B customers through advertising, [request a free audit](/en/request/).

One more practical rule: give each stage an owner and a date, and set the internal review at least two days before the deadline so there is time to fix what is found.

Keep that table after submission, since it saves time on the next tender.

## What to verify by hand

A model can mix up dates, misread a figure in a table or invent a requirement. So:

- read every date and amount from the page;
- check "mandatory" and "optional" in the original;
- if documents are bilingual, find which version prevails;
- look at amendments to the notice again before submitting.

For legal interpretation ask a lawyer. AI may cite an outdated rule, so check current text in an official source.

## Privacy and limits

The buyer's documents may be public, but your prices, costs and contracts are not. Do not upload them without checking company policy. [ChatPDF: chat with a PDF, free limits, contracts and tenders](/en/blog/chatpdf-for-business/) covers limits of PDF chat services.

## Bid or not

Not every tender deserves a bid. Once the matrix is ready, decide with this table; you score, AI only gathers evidence.

| Question | If yes | If no |
|---|---|---|
| Are all mandatory requirements met? | continue | stop or ask a question |
| Can documents be gathered in time? | assign owners | do not bid |
| Can you afford bid security? | plan it | assess the risk |
| Is there profit at your price? | confirm the maths | recalculate |

Illustrative example: a 100,000,000 so‘m contract with 74,000,000 cost and 9,000,000 delivery and service leaves 17,000,000 before taxes and other costs; late payment keeps that money out of circulation.

## Final check before submitting

Ask for a checklist and let a person tick it: signature and stamp, price in words and figures matching, file format and size, annexes named in order and platform login working. Do not upload in the last hour, save the confirmation and note where you lost points afterwards.

## Asking the buyer a question

Do not fill an unclear clause with a guess. Ask the model to show where it can be read two ways and draft a neutral question with page and clause numbers. Illustrative example: "Clause 3.2 on page 14 says delivery in 10 days, while clause 5.1 of the draft contract says 15. Which applies?" Save the answer in writing and add it to the matrix.

## When the terms change

Upload old and new versions and ask for all differences with page numbers, especially dates, quantities and requirements. Update the matrix, but check major changes yourself, particularly tables and annexes.

## Questions and answers

### Can AI prepare the bid itself?
It can draft text; requirements, price and signature are yours. Never ask it to invent experience.

### How much time does it save?
It depends on volume and file quality. Measure it on one tender.

### What about an unclear clause?
Send the buyer a question in the prescribed way; find the deadline in the documents.

## Conclusion

A requirements matrix, page numbers and a second reviewer carry the analysis. Use AI as a fast reader and keep the decision.

## More on this topic

- [Tender basics in Uzbekistan: public procurement for SMEs](/en/blog/tender-basics-uzbekistan/)
- [What is a tender: types, stages and how bids are scored](/en/blog/what-is-a-tender/)
- [ChatPDF: chat with a PDF, free limits, contracts and tenders](/en/blog/chatpdf-for-business/)
