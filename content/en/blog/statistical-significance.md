---
title: Statistical significance in marketing tests, in plain words
description: Statistical significance for marketing tests: the p-value without maths fear, a Google Sheets calculation, an illustrative example, false winners and decision rules.
date: 2026-11-30
slug: statistical-significance
type: article
tags: statistical significance, p-value, A/B testing, marketing analytics
key: statistik-ahamiyatlilik
rubric: biznes
---

**Statistical significance** is a check of how confidently you can say that the difference between two variants is real rather than random. When variant B beats A in an ad or website test, the first question is: "Is this luck or a genuine advantage?" This article explains it without maths fear: what a p-value is, how to calculate it in Google Sheets, and how to catch the most expensive mistake — a false winner.

## Why a business owner needs this

Every test costs money. You spend 2–3 million soums on two creatives, decide "B is better" and move the whole budget to it. If the difference was random, next month results drift back to average and you start looking for the reason the "ads got worse". In fact nothing got worse — the winner was false from the start.

Think of a coin. Toss it 10 times and you may get 7 heads. That does not mean the coin is bent: with small numbers, chance produces big swings. If you get 700 heads in 1,000 tosses, doubting the coin is reasonable. Ad tests work the same way: with little data, even a large difference proves nothing.

## The p-value in plain words

The **p-value** is the probability of seeing a difference this large (or larger) purely by chance if, in reality, there were no difference between the variants.

- p = 0.30 — a difference like this appears by chance 30% of the time. Not reliable.
- p = 0.05 — by chance 5% of the time. The usual threshold in marketing.
- p = 0.01 — by chance 1% of the time. A strong signal.

An important subtlety: the p-value is not "the probability that B is better", and it does not measure how big the difference is. The American Statistical Association says so directly in its [official statement on p-values](https://doi.org/10.1080/00031305.2016.1154108) (2016): a p-value does not measure the probability that a hypothesis is true, and decisions should not rest only on whether it crosses 0.05.

| p-value | In plain words | Practical decision |
|---|---|---|
| above 0.20 | Looks very much like chance | No winner: keep testing or try a bigger change |
| 0.05–0.20 | A hint, not proof | Keep collecting data, do not conclude |
| 0.01–0.05 | Passed the usual threshold | You can accept the winner; check the size of the difference |
| below 0.01 | Strong signal | Scale the winner and move to the next test |

## Illustrative example: two creatives, one question

Illustrative example. A training centre tests two creatives, each receiving 2,000 clicks:

| | Clicks | Leads | Conversion |
|---|---|---|---|
| Creative A | 2,000 | 60 | 3.0% |
| Creative B | 2,000 | 80 | 4.0% |

B looks 33% better. Let us check (a z-test for two proportions):

- **1.** Pooled conversion: (60 + 80) ÷ 4,000 = 3.5%.
- **2.** Standard error: √(0.035 × 0.965 × (1/2000 + 1/2000)) ≈ 0.0058.
- **3.** z = (0.04 − 0.03) ÷ 0.0058 ≈ 1.72.
- **4.** p-value ≈ 0.085.

Conclusion: there is an 8.5% chance that a difference like this would appear randomly. That does not mean "B is bad" — there is simply not enough data yet. We keep the test running until each variant has 4,000 clicks, and conversion stays at 3% and 4%. Standard error ≈ 0.0041, z ≈ 2.43, p ≈ 0.015. Now the difference can be accepted with confidence.

Notice that conversion rates did not change; only the amount of data grew. Significance is the joint result of the size of the difference and the volume of data. To work out in advance how much data you need, read [sample size for tests](/en/blog/sample-size-for-tests/).

## How to calculate it in Google Sheets

You do not need a calculator — one sheet is enough. Put clicks and leads in columns B and C:

| Cell | What | Formula |
|---|---|---|
| B2, C2 | A: clicks, leads | typed in |
| B3, C3 | B: clicks, leads | typed in |
| D2 | Pooled rate | =(C2+C3)/(B2+B3) |
| E2 | Standard error | =SQRT(D2*(1-D2)*(1/B2+1/B3)) |
| F2 | z | =(C3/B3-C2/B2)/E2 |
| G2 | p-value | =2*(1-NORM.S.DIST(ABS(F2),TRUE)) |

The formula works for yes/no metrics: conversion rate, CTR, lead-to-sale rate. If either group has fewer than 10–15 events (leads, sales), do not trust the result at all. More on calculating conversion correctly: [what is conversion rate](/en/blog/what-is-conversion-rate/).

## Which metric to test significance on

The same test gives different answers on different metrics. The rarer the event, the harder it is to reach significance, but the closer it is to money:

| Metric | Number of events | Closeness to money | When to make it primary |
|---|---|---|---|
| CTR | Many (thousands of clicks) | Far | Only when testing whether a creative grabs attention |
| Click-to-lead conversion | Medium | Close | Most ad tests |
| Share of qualified leads | Few | Very close | If you get hundreds of leads a month |
| Lead-to-sale rate | Very few | Closest | Large businesses or long tests |

A practical approach: choose the primary metric at lead level and watch sales as a guardrail metric. If B brings more leads but the lead-to-sale rate drops sharply, it is not a winner.

## False winners: 5 traps

### Small numbers

Illustrative example: on 200 clicks, A got 6 leads and B got 11. "B is 83% better!" — but p ≈ 0.21. A gap like this appears by chance about one time in five. Percentages on small numbers mislead more than anything else.

### Checking daily and stopping on the first "green" day

If you open the results every day and stop the test the first day p drops below 0.05, the chance of a false winner becomes far higher than 5%: random fluctuation will cross the threshold on some day. Rule: fix the sample size and duration in advance and draw a conclusion only at the end.

### Many variants at once

Test 10 creatives and call the best one the "winner", and even if all are identical, the chance that at least one stands out by luck is about 40% (1 − 0.95¹⁰). With many variants, use a stricter threshold (for example 0.01) or confirm the winner with a separate repeat test.

### Digging through segments

Overall there is no difference, but "B won among women aged 25–34 in Samarkand on Tuesdays". Slice the data into enough segments and a "winner" will appear somewhere. A segment hypothesis counts only if it was written down before the test.

### Statistically significant, practically irrelevant

With heavy traffic, even 3.00% versus 3.05% can be significant. But that gap moves cost per lead by a few hundred soums. Always ask two questions: is the difference real (p-value), and does it matter in money (size of the difference)?

## Significance and money: putting them together

Significance answers "is the difference real?", not "what is it worth?". So add a simple money calculation to every conclusion: how much cost per lead or revenue changes at your current budget. Illustrative example: lifting conversion from 3% to 4% on a budget of 20 million soums a month at 1,500 soums per click means about 13,300 clicks and roughly 133 extra leads a month. That number is clearer than any p-value and helps you decide whether to scale the winner.

## Decision rules

- Before the test, write down the hypothesis, primary metric, minimum meaningful difference, sample size and duration. A template is in [marketing experiments](/en/blog/marketing-experiments-ice/).
- The primary metric should be the one closest to money that still produces enough events: a lead or qualified lead, usually not CTR.
- p < 0.05 and a practically meaningful difference — accept the winner.
- p > 0.05 — record "no difference found". That is a result too: keep the cheaper or simpler variant.
- Confirm important decisions (price, website design) with a repeat test.
- Run every test for at least one full week: audiences differ by day of the week.

How to organise creative tests in practice: [A/B testing ad creatives](/en/blog/ab-testing-ad-creatives/).

## Questions and answers

### Can I trust the test result in the ad platform?

Built-in testing tools are useful, but they count the events of your optimisation goal. If sales are what matter, repeat the same calculation yourself with leads and sales from your CRM.

### Is 95% required, or is 90% enough?

A 90% threshold is also used, but the chance of a false winner doubles. For decisions that are cheap to reverse (swapping a creative), 90% is acceptable; for expensive ones (price, a new website), aim for 95% or higher.

### The test was not significant — was the money wasted?

No. You learned that this change does not make a big difference. That is a hint: next time, test bigger differences — the offer, price or format — instead of small details.

### Is this realistic for a small business?

Yes, if you run fewer, bigger tests. A business with 100 leads a month cannot detect a half-percent difference, but it can easily detect a twofold one.

## Conclusion

Statistical significance separates "B looks better" from "B really is better". Fix the sample size in advance, conclude once at the end, and look at the money value of the difference alongside the p-value. Level Marketing compares plan and actual in its monthly report, presented in the client's office. To find out how reliable your own tests are, book a free audit.

## More on this topic

- [Sample size for tests: how much traffic and how many leads](/en/blog/sample-size-for-tests/)
- [A/B testing ad creatives: how to run it](/en/blog/ab-testing-ad-creatives/)
- [Marketing experiments: hypotheses, ICE scoring and a test log](/en/blog/marketing-experiments-ice/)
