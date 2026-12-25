---
title: What is chain of thought: meaning, prompt and example
description: What chain of thought means, why an AI model answers more accurately when it solves a problem step by step, a ready prompt and an illustrative budget calculation.
date: 2026-12-25
slug: what-is-chain-of-thought
type: article
tags: chain of thought, reasoning, prompting, AI
key: fikrlash-zanjiri-nima
rubric: biznes
cohort: biz
---

Chain of thought is a technique in which a language model works through a problem step by step before giving the final answer. You can ask for it directly, for example “solve this step by step”, or show a worked example. In calculations, logic puzzles and tasks with several conditions it helps reduce mistakes.

## How chain of thought works

A model produces text piece by piece, and once intermediate steps are written down, the next words build on them. A [2022 research paper](https://arxiv.org/abs/2201.11903) showed that step-by-step examples improve large models on arithmetic and logic. Some current models reason internally by themselves: the [OpenAI reasoning guide](https://platform.openai.com/docs/guides/reasoning) describes them as a separate category (as of December 2026).

## Worked example: an ad budget

Illustrative example. You need 40 new students a month; 25 per cent of trial-lesson visitors enrol, 50 per cent of enquirers attend the trial, and one enquiry costs 20 000 soum.

| Step | Calculation | Result |
|---|---|---|
| 1. Trial visitors | 40 ÷ 0.25 | 160 people |
| 2. Enquiries | 160 ÷ 0.5 | 320 enquiries |
| 3. Ad budget | 320 × 20 000 | 6 400 000 soum |

Ask only for the total and a model may skip a step. A table lets you check every number.

## A ready prompt

Copy it and fill in your figures:

“I run a learning centre. Monthly goal: [N] students. Trial to enrolment: [a]%. Enquiry to trial: [b]%. Cost per enquiry: [c] soum. Calculate the budget step by step and show the formula at each step. Finish by naming the riskiest assumptions.”

The last sentence matters: you see what the model assumed and can replace it with real data.

## From Level Marketing's experience: count link by link

We are a marketing agency in Tashkent, and more than 600 000 dollars of ad budget has gone through our Meta ad accounts. We advise calculating a budget link by link rather than roughly: lead cost, then attendance at the free step, then the sale. Each link has its own number.

For instance, in education our accounts show an average lead cost of 1.59 dollars: 1.27 in Tashkent and 2.13 in the regions, while a free trial lesson makes leads several times cheaper. These are advertising figures, not sales, so measure the trial-to-payment step yourself. We can go through your calculation in a [free audit](/en/request/).

A practical tip: at the end of each month compare every percentage in your calculation with what really happened. The next budget then rests on your own data rather than on assumptions.

## When it helps and when it does not

It suits multi-step work and is wasted on simple requests.

| Task | Need the chain? |
|---|---|
| Budget and profit calculation | Yes |
| Comparing contract terms | Yes |
| Replying to a greeting | No |
| A short headline | Usually not |

Tidy steps do not guarantee a correct answer. Recheck the arithmetic in a spreadsheet or calculator. For building requests, see [AI prompts for business](/en/blog/ai-prompts-for-business/).

## Three ways to request reasoning

Each has its place.

| Method | How to phrase it | When |
|---|---|---|
| Plain request | “Solve step by step” | A quick check |
| Fixed steps | “First calculate A, then B” | Order matters |
| With a sample | One solved example | The same calculation repeats |

The third relies on the difference between [zero-shot and few-shot prompting](/en/blog/what-is-zero-shot-and-few-shot-prompting/): the example sets the format.

## How to check the result

Written-out steps look convincing, which is exactly where to be careful.

1. Compare the input numbers with the ones you gave.
2. Check units at each step: people, per cent, soum.
3. Recalculate one step on a calculator.
4. Change one assumption and see whether the total moves sensibly.

For example, if only 40 per cent of enquirers attend the trial instead of 50, you need 400 enquiries and the budget rises to 8 000 000 soum. A check like this shows how much a single figure affects the whole plan and what to measure first.

## Other business uses

Beyond ad budgets the technique helps to estimate the profit of a promotion, build a shift schedule, price delivery under several conditions or compare two offers. In each case ask the model to list the conditions first and calculate afterwards. A wrong condition in that list is visible at once, before it turns into a wrong answer.

## Questions and answers

### Does chain of thought work in every model?

It helps many of them, but reasoning models do not always need to be told to think step by step.

### Are the shown steps how the model really reasoned?

There is no guarantee. The explanation may not fully reflect the internal process, so verify the result.

### Can it be combined with few-shot?

Yes. Give one solved example and the model will repeat that order.

### What if the answer is too long?

Ask for a short table of steps, or only the formula and result. Keep the detail for important calculations, since errors usually hide in an intermediate line.

## Conclusion

Chain of thought splits a hard question into small steps and makes errors easier to spot. Save the prompt above for the calculation you repeat most.

## More on this topic

- [AI prompts for business: 25 ready prompts and how to adapt them](/en/blog/ai-prompts-for-business/)
- [ChatGPT prompts: a formula and 40 copy-paste prompts](/en/blog/chatgpt-prompts/)
- [Claude prompts: the official guide and 30 copy-paste prompts](/en/blog/claude-prompts/)
