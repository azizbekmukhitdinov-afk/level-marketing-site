---
title: How to analyse A/B test results with ChatGPT
description: How to analyse A/B test results with ChatGPT: a ready prompt, a worked example with conversion and p-value, sample size, checks and mistakes.
date: 2026-12-27
slug: how-to-analyse-a-b-test-results-with-chatgpt
type: article
tags: A/B test, ChatGPT, statistics, conversion
key: a-b-test-natijasini-chatgpt-bilan-hisoblash
rubric: target
cohort: biz3
---

How to analyse A/B test results with ChatGPT: give it the visits (or impressions) and actions for both variants and ask for conversion rates, the difference, the p-value and the confidence interval with formulas. Check one line yourself. ChatGPT does the arithmetic; whether the test was run properly is your judgement.

## Decide before calculating

Before launching write three things: the main metric (for example enquiry conversion), what size of difference matters to you and when the test ends. Watching daily and stopping "when it looks good" produces false winners. The terms are explained simply in [Statistical significance in marketing tests, in plain words](/en/blog/statistical-significance/).

## A ready prompt

> Calculate an A/B test result. A: [visits] visits, [enquiries] enquiries. B: [visits] visits, [enquiries] enquiries. Show each conversion rate, the absolute and relative difference, z and the two-sided p for a two-proportion z-test, and a 95 % confidence interval for the difference, with formulas. Compute with code. Give the sample size needed to detect this difference with 80 % power at a 5 % level. State the conclusion as "there is a winner / not enough data yet" and name your assumptions.

## Worked example

All figures are illustrative.

| Variant | Visits | Enquiries | Conversion |
|---|---|---|---|
| A (old headline) | 2,000 | 80 | 4.0 % |
| B (new headline) | 2,000 | 104 | 5.2 % |

The absolute difference is 1.2 percentage points, the relative one 30 %. The pooled rate is 184 / 4,000 = 4.6 %. The standard error is about 0.00662, z ≈ 1.81 and two-sided p ≈ 0.07. The 95 % interval for the difference runs from about −0.1 to +2.5 points. Conclusion: a 30 % lift looks large, yet at the 5 % level it is not proven. To detect such a difference with 80 % power you would need about 4,800 visits per variant, and you have 2,000.

Decision: continue the test to the planned size without changing the conditions.

## From Level Marketing's experience: what to measure in ad tests

Level Marketing is a marketing agency in Tashkent. We transcribed about 3,000 of our own ad videos and compared attention in the first seconds, completion and cost per lead. The advice that follows: do not look at a single metric such as views, look at the result tied to money. A video can be watched a lot while its enquiry is expensive.

We have managed over $700,000 of budgets in Meta ad accounts, so we suggest not moving money to a "winner" after a small test. Lead cost depends on the niche: across our accounts it averages $0.49 in clinics and $2.02 in real estate, so test budgets differ too. These are advertising figures, not sales. We can plan your tests together in a [free audit](/en/request/).

## Clean the data first

ChatGPT will calculate rubbish carefully, so look at the data before. Remove your own enquiries and staff test clicks. Count two requests from one person once. Check that both variants ran on the same days to the same audience. Traffic should split roughly evenly: a skew such as 2,000 against 900 suggests a technical fault. Add to the prompt: "first check whether the groups are balanced and flag anything doubtful, then calculate".

## Choosing the metric

In a landing page test the main metric is usually enquiry conversion, in a creative test the click or enquiry cost. Clicks can rise while enquiries fall. So make the final call on the metric nearest to money: a qualified lead or a sale. Volumes are smaller there, so the test runs longer; work that out in advance.

## Checking the answer

Verify ChatGPT in three ways. Compute a conversion by hand: 104 / 2,000 = 5.2 %. Ask to see the code. Repeat the calculation in a spreadsheet or another calculator. A p-value is not the probability of winning: 0.07 does not mean B is better with 93 % certainty. It is the chance of a result this large or larger when there is no real difference.

## Common mistakes

| Mistake | Why it hurts | Better |
|---|---|---|
| Watching daily and stopping | more false wins | fix the size in advance |
| Changing two things | cause unknown | one change |
| Not covering a full week | weekends differ | whole weeks |
| Picking the convenient metric | chance | one main metric |
| Concluding from few enquiries | noise | collect data |

Ad creative tests have their own traits: [A/B testing ad creatives: how to run it](/en/blog/ab-testing-ad-creatives/).

## Reporting to a manager

Three lines: what was tested, the numbers (conversion and interval), the next step. Do not write "B won" if p is above the threshold. Ask ChatGPT to phrase the lines in plain language and read them yourself. Do not upload customer lists or personal data: totals are enough.

## Questions and answers

### Can ChatGPT get statistics wrong?

It can, so ask for formulas and code and check one result yourself.

### What if traffic is low?

Test changes with a large expected effect or run the test longer.

### What does 95 % confidence mean?

Across repeated samples about 95 % of intervals built this way contain the true value.

### What if there are three variants?

Multiple comparisons raise the chance of a false win: apply a correction or cut variants.

## Conclusion

Give ChatGPT numbers and a rule, demand formulas and check one result by hand. Do not rush on little data. If you are not sure what to test at all, start with a free audit.

## More on this topic

- [What is an A/B test? Example, sample size and steps](/en/blog/what-is-an-a-b-test/)
- [Statistical significance in marketing tests, in plain words](/en/blog/statistical-significance/)
- [A/B vs multivariate testing: which to use and when](/en/blog/ab-vs-multivariate-testing/)
