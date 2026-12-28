---
title: AI for math: solving by photo, checking answers, business sums
description: AI for math: solving problems from a photo, step-by-step explanations, how to verify AI calculations, plus percent, margin and loan examples in soums. Prompts included.
date: 2026-12-11
slug: ai-for-math
type: article
tags: math, AI, problem solving, prompts, calculations
key: matematika-uchun-suniy-intellekt
rubric: biznes
---

AI for math is a helper that explains a problem step by step, reads the condition from a photo and proposes a solution. But chat models make mistakes in long calculations, so every answer should be substituted back and rechecked with a calculator or code. Use AI to understand, not to copy.

## AI for solving math problems: which tool for what

The tool type depends on the task: a chat assistant for explanation, a calculator or code for exact arithmetic, a symbolic computation system for complex expressions.

| Task | Tool type | What a human checks |
|---|---|---|
| Explain a topic | Chat assistant (ChatGPT, Claude, Gemini type) | Does it match the textbook |
| Solve a problem from a photo | Chat assistant that reads images | Was the condition read correctly |
| Long arithmetic | Calculator or a mode that runs code | The result by estimation |
| Equation, derivative, integral | Chat plus a symbolic system such as [Wolfram Alpha](https://www.wolframalpha.com/) | By the inverse operation |
| Find your own mistake | Chat assistant | Is the explanation actually logical |
| Practice set | Chat assistant | The key for every answer |

## Solving problems by photo: how to do it

To solve a problem from a photo, send the picture and first ask the AI to restate the condition in words. Most mistakes begin with a misread condition: handwriting, a fraction bar, an exponent or a minus sign gets confused.

The order of work:

1. The photo is sharp and well lit, one problem per shot.
2. Ask: "First write the condition yourself", and compare it with the original.
3. If the condition is right, ask for the solution step by step.
4. Substitute the final answer back (see below).

Sample prompt:

> Solve the problem in the photo. First rewrite the condition as text, and if any symbol is unclear, ask me. Then write each step with a short explanation and show how to check the answer at the end.

## Why AI makes mistakes in math and how to verify

A chat model does not "calculate"; it picks the most probable next symbol. So a short problem can come out right, while a multi-digit multiplication or a long chain can go wrong, and the answer still sounds confident. It is a special case of a general problem, with causes and checks described in [AI hallucinations: why AI invents facts and how to check them](/en/blog/ai-hallucinations/).

Reliable ways to verify:

| Method | How | When |
|---|---|---|
| Substitution | Put the root you found into the equation | Equations, inequalities |
| Inverse operation | Differentiate the integral, multiply the quotient by the divisor | Derivatives, integrals, arithmetic |
| Estimation | Round the numbers and compare the order of the result | Any calculation |
| Calculator or code | Repeat the count in an independent tool | Long numbers, percentages |
| Second source | Solve it in another tool or in the textbook | Important answers |

Prompt: "Compute it with code: let the code do the calculation and show me the result. If you cannot run code, say so and mark the answer as an estimate." If your tool has no code mode, repeat the calculation on an ordinary calculator.

## AI for higher math

For derivatives, integrals, matrices and limits, AI explains the idea of a solution well, but may distort long expressions. Checking is simple: if you found an integral, differentiate the answer, and if you get the original function back, it is right; if you found an inverse matrix, multiply it by the original and confirm you get the identity matrix.

For complex expressions it is wiser not to trust the chat model but to use it to write the condition correctly for a symbolic system (for example, Wolfram Alpha): the AI turns the condition into a formula, the system computes, and you check.

## Learning, not copying

A copied answer will not help in the exam. Give the AI the role of a teacher:

1. "I struggle with [topic]. Do not tell me the answer: give a hint for the first step only and ask me a question."
2. "Here is my solution: [solution]. Find the first mistake and explain why it is a mistake, but do not write the correct solution yet."
3. "Give me 5 similar problems on this topic, getting harder. Put the answers in a separate list at the end."
4. "Here is the rule: [rule]. Explain it the way you would to a 10-year-old, with an example from life."

General rules for honest studying: [AI for students: honest studying, prompts and a first portfolio](/en/blog/ai-for-students/). What happens to the role of teachers and tutors: [Will AI replace teachers: AI tutors, English and learning centres](/en/blog/will-ai-replace-teachers/).

## From Level Marketing's experience: working with numbers

We are Level Marketing, a Tashkent marketing agency: in 3 years, more than 200 projects, 25+ specialists and over $700,000 of ad budgets managed in Meta accounts. In advertising every decision rests on simple arithmetic: cost per lead = spend / number of leads. It is a fraction, and a mistake in it costs budget.

Across our Meta ad accounts (lead-form ads), the average cost per lead differs sharply between niches; these are ad numbers, not sales:

| Niche | Average cost per lead |
|---|---|
| Electronics and tools stores | $0.39 |
| Clinics and medicine | $0.49 |
| Education | $1.59 |
| B2B and production | $1.89 |
| Real estate and construction | $2.02 |
| Furniture and interior | $4.39 |

The practical rule: do not compare your result with another niche's average; recalculate the cost per lead for your own campaign. Even if you gave the calculation to AI, check the total once by hand or in a spreadsheet: a confident-looking but wrong number directly affects the budget.

We do our share of counting too: we transcribed about 3,000 of our own ad videos and compared them with each other by hook rate, hold rate and lead cost. For practice with tables and percentages see [AI for Excel and Google Sheets: formulas, cleaning, pivots](/en/blog/ai-for-spreadsheets/). Calls are watched by the AI assistant in our CRM: it checks their quality and reminds the team about leads nobody called. The advice: whatever tool does the maths, once a month reconcile the total with the source data in the ad account.

Want us to review the numbers behind your advertising for free? Request an audit: [/en/request/](/en/request/).

## Business sums: percent, margin, discount, loan

For business, AI math is especially useful in three calculations: the effect of a discount, margin and a loan payment. Below are the formulas and illustrative examples.

**1. How a discount eats margin.** Illustrative example: product price 1,200,000 soums, cost 780,000 soums.

- Margin without a discount: (1,200,000 − 780,000) / 1,200,000 = 420,000 / 1,200,000 = 35%.
- Price after a 15% discount: 1,200,000 × 0.85 = 1,020,000 soums.
- New margin: (1,020,000 − 780,000) / 1,020,000 = 240,000 / 1,020,000 ≈ 23.5%.
- Profit per unit fell from 420,000 to 240,000. To keep the same total profit, sales volume must grow 420,000 / 240,000 = 1.75 times, that is by 75%.

The difference between margin and markup: [Margin vs markup: the difference, formulas and a conversion table](/en/blog/margin-vs-markup/). Discount rules: [Sales discount policy: who can give how much, and margin](/en/blog/sales-discount-policy/).

**2. An annuity loan payment.** Illustrative example: 10,000,000 soums, 28% a year, 24 months. Monthly payment = S × r / (1 − (1 + r)^−n), where r = 0.28 / 12 ≈ 0.02333 and n = 24. This gives about 548,900 soums a month, about 13,173,000 over 24 months, an overpayment of about 3,173,000 soums. Repeat the calculation in code or a spreadsheet, and take the exact rate and fees from the bank contract, not from an AI answer.

**3. Break-even.** Fixed costs 6,000,000 soums, contribution per unit 400,000 soums: break-even is 6,000,000 / 400,000 = 15 units. More in [Break-even point: in units and money, plus your ad budget](/en/blog/break-even-point/).

### A prompt for business calculations

> I work in the [niche] niche. Data: price [..], cost [..], discount [..]%. Calculate margin and profit before and after the discount. Show each step as a formula and repeat the calculation with code. At the end give me a checklist for manual verification.

How to set prices and calculate cost: [How to set prices for a product or service: pricing methods](/en/blog/how-to-set-prices/), [How to calculate cost price: formula and 3 examples](/en/blog/how-to-calculate-cost-price/).

## What not to give to AI

Do not trust AI with the final price, tax amounts or exact rates from a contract: check them against official documents and your accountant. Do not paste customer or employee data (names, phones, salaries) into a chat. The general list: [What not to delegate to AI: 7 costly business mistakes](/en/blog/what-not-to-delegate-to-ai/).

## Questions and answers

### Does AI solve problems from a photo accurately?

If the condition is read correctly, it gives a clear solution for many problems, but handwriting and complex notation can throw it off. Ask it to restate the condition and substitute the answer back.

### Why does AI get simple multiplication wrong?

A chat model does not calculate; it predicts the most probable answer. With long numbers that leads to errors, so repeat the count on a calculator or in code.

### Which tool is best for higher math?

A chat assistant for explanation, a symbolic system or code for the calculation. Check the result with a derivative or an inverse operation.

### Is it honest if my child solves problems with AI?

If the AI only gives hints and the child writes the solution, yes. A copied ready answer teaches nothing.

## Conclusion

AI can be a strong explainer of math but an unreliable calculator: take explanations from it and verify calculations independently. To go through the numbers behind your advertising and business together, request a free audit from Level Marketing.

## More on this topic

- [AI for students: honest studying, prompts and a first portfolio](/en/blog/ai-for-students/)
- [AI for Excel and Google Sheets: formulas, cleaning, pivots](/en/blog/ai-for-spreadsheets/)
- [Margin vs markup: the difference, formulas and a conversion table](/en/blog/margin-vs-markup/)
