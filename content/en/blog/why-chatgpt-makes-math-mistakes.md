---
title: Why ChatGPT makes math mistakes and how to prevent them
description: Why ChatGPT makes math mistakes: how a language model works, common errors, better prompts, the Python tool and a worked check of a discounted sale.
date: 2026-12-27
slug: why-chatgpt-makes-math-mistakes
type: article
tags: ChatGPT, calculations, AI errors, Excel
key: chatgpt-hisob-kitobda-nega-xato-qiladi
rubric: biznes
cohort: biz3
---

ChatGPT makes math mistakes because it is not a calculator but a language model that predicts how text continues: it writes digits the way it writes words, by likelihood. When a calculation is not run as code, large numbers, multi-step problems and vague conditions can go wrong, so results need checking.

## How a model sees a number

A language model splits text into pieces called tokens. A large number falls into several pieces and the next one is chosen from familiar patterns. A common sum such as 25 × 4 comes out right, while 4,837,915 × 7,263 may be guessed. The tone stays equally confident, which is the risk.

OpenAI's [accuracy page](https://help.openai.com/en/articles/8313428-does-chatgpt-tell-the-truth) likewise warns that the model can be confidently wrong and advises checking important information.

## Common kinds of errors

| Error | Example | Cause |
|---|---|---|
| Arithmetic | Wrong total of a long column | Counted without code |
| Percentage base | Adding 20% after a 20% discount and calling it the old price | Mixed up what the percent is taken from |
| Units | Thousands of soum mixed with soum | Header misread |
| Skipped step | Tax or delivery left out | Conditions incomplete |
| Rounding | Rounding at each step creates a gap | No rule given |

The percentage base trips people most. A 20% discount on 1,000,000 soum gives 800,000, and adding 20% gives 960,000, not a million.

## How to ask for a calculation

1. `Calculate with Python code and show the code and result.`
2. `Write the formula first, then insert the numbers, one step per line.`
3. `All amounts are in soum. Do not round intermediate steps; round only the final result.`
4. `If something is missing, do not assume it; ask me.`

ChatGPT's data analysis tool can [write and run Python code](https://help.openai.com/en/articles/8437071-data-analysis-with-chatgpt). Availability depends on the plan and the chat. You can see that code was used, but code can also correctly compute a wrong formula.

## A checked example: a discounted sale (illustrative example)

A shop sold 40 units priced at 150,000 soum with a 15% discount; unit cost is 90,000 soum.

- Discounted price: 150,000 × 0.85 = 127,500 soum.
- Revenue: 127,500 × 40 = 5,100,000 soum.
- Cost: 90,000 × 40 = 3,600,000 soum.
- Gross profit: 5,100,000 − 3,600,000 = 1,500,000 soum.
- Profit share of revenue: 1,500,000 ÷ 5,100,000 = 29.4%.

Repeat the lines as Excel formulas, for instance `=A2*(1-B2)*C2`. If it matches the model, carry on; if not, find the step that differs.

## From Level Marketing's experience: averages do not simply add up

Level Marketing has worked in Tashkent for three years, with more than 25 specialists, over 200 projects and more than $700,000 of ad budgets managed in Meta accounts. In ad reporting, a calculation error can also appear when averages are combined. Across our accounts, for instance, the average education lead costs $1.27 in Tashkent and $2.13 in the regions. The plain average of those two need not equal the overall figure, because the groups contain different numbers of leads.

The rule: compute an overall lead cost by dividing total spend by total leads, not from the averages. When you ask AI to calculate, supply that formula yourself. To review the figures in your report together, [request a free audit](/en/request/). Keep the source table so the figure can be rebuilt.

## How to verify an answer

- **Rough estimate:** 40 units × 130,000 is about 5.2 million, so 51 million is wrong.
- **Reverse operation:** profit plus cost should give revenue.
- **Second tool:** Excel or a calculator.
- **Source of inputs:** take tax rates or discount terms from official documents, not from the model.

On invented facts see [AI hallucinations](/en/blog/ai-hallucinations/).

## Where not to rely on AI arithmetic

For tax returns, payroll, loan payments and contract sums do not treat the answer as final; use an accountant or an official calculator. AI is useful for building a formula, explaining it and drafting a checklist.

## Making checks part of team work

If several people calculate with AI, keep regular formulas in one file with an example whose correct answer is known, and test any new prompt against it. Note for every important figure in a report whether it came from a spreadsheet formula, chat code or a manual count.

## Your own control example

For every repeated calculation keep a test case with a known answer, such as price 100,000 soum, quantity 10, discount 10%, answer 900,000 soum. Run it before using a new prompt or model, and add edge cases: zero discount, quantity one, a very large price.

## Questions and answers

### Have newer models stopped making mistakes?

They make fewer, especially when running code, but there is no guarantee.

### Does asking for step by step help?

Often, and it makes errors easier to spot. It does not guarantee correctness.

### Why do I get different answers to the same question?

Generation includes randomness. When a number matters, have it computed in code.

### Which is more reliable, Excel or ChatGPT?

For repeated calculations, an Excel formula. ChatGPT is handy for writing and explaining it.

## Summary

Treat ChatGPT as an assistant, not an adding machine: ask for formulas and code, repeat the result in Excel and decide on verified numbers. Analyzing an uploaded sheet is covered in [a separate guide](/en/blog/how-to-upload-an-excel-file-to-chatgpt/).

## More on this topic

- [AI hallucinations: why AI invents facts and how to check them](/en/blog/ai-hallucinations/)
- [How to upload an Excel file to ChatGPT and analyze it](/en/blog/how-to-upload-an-excel-file-to-chatgpt/)
- [When you should not trust AI answers: 7 cases](/en/blog/when-you-should-not-trust-ai-answers/)
