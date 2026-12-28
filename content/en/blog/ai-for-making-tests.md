---
title: AI for making tests: question types, answer keys and 15 prompts
description: How to make tests and quizzes with AI in Uzbekistan: question types, distractors, answer-key errors, Google Forms export and 15 copyable prompts for teachers and HR.
date: 2026-12-11
slug: ai-for-making-tests
type: article
tags: AI for tests, quiz maker, answer key, Google Forms, staff attestation
key: test-tuzish-uchun-suniy-intellekt
rubric: biznes
---

AI drafts test questions, wrong answer options and difficulty levels in minutes, but it checks its own answer key poorly. So the rule is simple: AI writes the questions, and a person or the source text confirms the correct answer. Below is a working routine for teachers, learning centres, HR and sales training in Uzbekistan.

## What AI does well when you make a test

AI produces the raw material of a test: it pulls questions out of a text, rewrites one question at three difficulty levels, and invents wrong options based on mistakes people really make. Its weak spot is the correctness of the key: a model can give a wrong answer in a confident tone (see [AI hallucinations](/en/blog/ai-hallucinations/) for why).

| Task | Tool type | What a human still checks |
|---|---|---|
| Questions from a text | chat assistant with a file | that each question has its answer in the text |
| Wrong options (distractors) | chat assistant | that no «wrong» option is actually correct |
| Difficulty levels | chat assistant | that a «hard» question is hard, tested on 3–5 people |
| Answer key | chat assistant + source | every answer against the source, maths on a calculator |
| Export to Google Forms | spreadsheet + Forms | points, key and the right section are set |
| Result analysis | spreadsheet or chat | which question everyone missed: a bad question or an untaught topic |

## Question types: which work best with AI

Closed questions (single answer, multiple answers, matching) come out fast and are graded automatically. Open questions and cases need scoring criteria: AI proposes the criteria, a person gives the points.

- **Single correct answer**: quick knowledge check; typical flaw is a vague question stem.
- **Multiple correct answers**: harder, and the key must be marked carefully in Forms.
- **True/false**: a 50% chance of guessing, not good for a final grade.
- **Situational question** («the customer says this, what do you do?»): the most useful type for sales and HR attestation.
- **Fill in the blank**: in Forms the answer must match the key exactly, so add spelling variants.

## Is there a free AI for making tests?

The free plans of the main chat assistants usually cover a test of 10–20 questions; message and file limits apply and conditions change often, so check the current limits on the official site (as of December 2026). On a free plan do **not** paste student or employee names, grades or internal documents: the article [AI and data privacy](/en/blog/ai-data-privacy/) lists what to keep out.

For how to word the task, read [how to write prompts](/en/blog/how-to-write-prompts/); for a first run, [how to use ChatGPT for business](/en/blog/how-to-use-chatgpt-for-business/) is enough.

## Difficulty levels and distractors

In a good test the wrong options are not random; they come from real mistakes. Ask in the prompt, «what mistakes does a student or employee make?». AI names many typical ones itself.

Manage difficulty with numbers: of 10 questions, 5 easy (everyone knows), 3 medium (understanding), 2 hard (application). A trial, not the model, confirms the level: give the test to 3–5 people and see what percent got each question right. A question that everyone or nobody answered correctly gets reviewed.

## Where AI goes wrong in the answer key

Key errors repeat, and once you know their types the check takes about 10 minutes.

1. **Two correct options.** A distractor is partly right. Check: ask for one sentence per wrong option on why it is wrong.
2. **Calculation mistake.** In questions about percent, price or dates the key is miscalculated. Check: recompute it yourself on a calculator.
3. **Answer outside the source.** The key contains something not in the text. Check: write «use only this text» and ask for a quote for each question.
4. **Outdated rule.** A law, tax rate or platform rule has changed. Check against lex.uz, soliq.uz or the official help page.
5. **Shifted key.** After shuffling the questions, answer letters no longer match. Check: rebuild the key after the question order is final.

## From Level Marketing's experience: a test as a free first step in education

Level Marketing is a marketing agency in Tashkent: 3 years old, more than 200 projects and more than $700 000 of ad budgets run in Meta accounts. We have 25+ education projects, so we look at tests through the eyes of a learning centre.

Across our ad accounts, lead-form ads in education spent about $146 000 and brought about 92 000 leads: an average cost per lead of $1.59.

| Segment | Our average cost per lead |
|---|---|
| Education overall | $1.59 |
| Tashkent | $1.27 |
| Regions | $2.13 |
| Language schools | usually $2–4 |

These are ad numbers, not sales. The practical rule that follows: a free first step (a trial lesson, a master class) makes leads several times cheaper. A placement test can be such a step: the person takes it, gets a result, and you get a contact and an interest signal. If AI prepares the questions, drafting costs almost no time, but a teacher must confirm the key, otherwise a wrong result will put a student off.

Some of our ad decisions came from studying about 3 000 of our own ad videos: we transcribed them and compared hook rate, hold rate and lead cost. The same method works for a test: try the questions on real people and fix them by the results. Five to ten people are enough: a question that everyone answers, or nobody does, does not separate levels, so replace it.

Our public education case: [Express School driving school case: from 40 to 300+ students a month](/en/blog/case-express-school-driving-school/). If you want to build a lead flow for a learning centre, [request a free audit](/en/request/).

## 15 copyable prompts

Replace the parts in brackets. A human check follows each one.

**Creating questions**

1. *«From the text below write 10 multiple-choice questions, 4 options, one correct. Use only this text. Give a quote from the text for each question. Text: [text]»* — compare each quote with the text.
2. *«On [topic] write 8 situational questions: a situation a [role] faces, 4 options, mark the best one and say why in one sentence.»* — does a practitioner agree with the «best» answer?
3. *«On [topic] write 10 true/false statements with a one-sentence explanation.»* — check the explanations.
4. *«6 matching questions on [topic]: 5 terms on the left, 6 definitions on the right (one extra).»*
5. *«8 fill-in-the-blank sentences; for each answer add 3 spelling variants to the key.»*

**Difficulty and options**

6. *«Rewrite this question at three levels: familiar, medium, hard (application). Question: [question]»*
7. *«For this question write 3 wrong options, each based on a typical mistake, and name the mistake. Question and correct answer: [..]»*
8. *«Do these questions contain vague words, ambiguous options or a second correct answer? Check each and describe the problem: [questions]»* — a useful second read.

**Key and checking**

9. *«Give the answer key as a table: question number, correct answer, why, place in the text.»*
10. *«Solve this test yourself and compare your answers with the key. Show the mismatches.»* — look at the mismatches first yourself.
11. *«Show the calculations in these questions step by step; recompute the final number in code or calculator mode.»* — still confirm with a calculator.

**Special cases**

12. *«For staff attestation of [role] write 15 questions: 10 knowledge, 5 situational; the regulation text: [text without confidential parts].»*
13. *«8 situational questions for sales managers on objections: the customer says «too expensive». Score each answer option 0, 1 or 2.»*
14. *«Analyse this results table: on which questions did more than 70% fail, and why: the question or the topic?»* — give the table without names.
15. *«Give a table for moving the test to Google Forms: columns — question, A, B, C, D, correct answer, points, explanation.»*

## Moving the test to Google Forms

In the form's Settings turn on «Make this a quiz», then set an «Answer key» and points for every question; the respondent sees feedback after finishing. The steps are in [Google's Forms help](https://support.google.com/docs/answer/7032287). For short-answer questions the answer must match the key exactly, so add spelling variants.

Working order: put the result of the 15 prompts into a table, check the key, try it on 3–5 people, then upload to Forms.

## Illustrative example: attesting 40 sales staff

*Illustrative example (numbers are made up for the calculation).* A shop has 40 sellers, attestation twice a year, a 20-question test. By hand: writing questions about 4 hours, options and key about 3 hours, entering into Forms about 1.5 hours: about 8.5 hours in all. With AI: prompt and draft about 40 minutes, key check about 1.5 hours, a trial on 3 people about 1 hour, Forms about 30 minutes: about 3.7 hours. Savings about 4.8 hours per cycle. The checking part does not shrink, so all the saving comes from writing questions. Grading 40 papers by hand (40 × 3 minutes = 2 hours) drops almost to zero in Forms.

If points decide whom to dismiss or what pay to set, the final call rests on a conversation and actual work results, not a score in a table: [what not to delegate to AI](/en/blog/what-not-to-delegate-to-ai/).

## What not to give to AI

- Real names, grades and personal data of students and employees.
- The final key of an official exam or certification.
- Decisions about dismissal, fines or pay based on a test result.
- Law, tax and medical answers accepted without checking a source.
- «Solving a test from a photo» at an exam or attestation: it breaks the rules and is often wrong.

## A one-week start plan

1. Day 1: pick a topic and a source text, get 10 questions (prompts 1–2).
2. Day 2: improve the wrong options (prompts 7–8).
3. Day 3: check the key (prompts 9–11).
4. Day 4: try it on 3–5 people and adjust difficulty.
5. Day 5: move to Forms, run it in a real group, analyse with prompt 14.

## Questions and answers

### Does AI make mistakes when writing tests?

Yes, especially in the key: two correct options, calculation errors and answers outside the source. So check every key against the source or a calculator.

### Should I use AI to solve tests from a photo?

A model can misread a question in an image, and the answer sounds confident but may be wrong. At an exam or attestation it also breaks the rules. For study, ask for an **explanation** of the solution, not just the answer.

### Will the test turn out to be plagiarised?

Take the text from your own source and give it in the prompt; do not copy ready-made question banks from the internet. Copying official tests and textbook questions may infringe copyright.

### Is a test written by AI objective?

Only after a trial: give it to 3–5 people and look at question difficulty. Objectivity comes from question quality, not from who wrote them.

## Conclusion

AI speeds up making tests, but quality comes from checking: the source, solving the key independently and a small trial. For a learning centre, a shop or a factory, a test becomes a working tool that raises the quality of both leads and staff. If you want to see how to build a lead flow for a learning centre, book Level Marketing's free audit.

## More on this topic

- [AI for Teachers: Lesson Plans, Tests and 7 Ready-Made Prompts](/en/blog/ai-for-teachers/)
- [Prompts for teachers: 25 ready-made prompts (lessons, tests)](/en/blog/prompts-for-teachers/)
- [AI in an education centre: lessons, parents and leads](/en/blog/ai-for-education-centres/)
