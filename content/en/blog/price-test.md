---
title: Price testing: how to test a new price on revenue and margin
description: Running a price test in practice: A/B by period, region or offer, sample size, measuring margin instead of conversion, break-even conversion, risks and ethics.
date: 2026-12-01
slug: price-test
type: article
tags: pricing, price testing, margin, A/B testing, business analysis
key: narx-testi
rubric: biznes
---

Many business owners are afraid to raise prices because "customers will leave". Others change the price overnight and then cannot tell what caused the result. A price test sits between these two mistakes: you try the new price on a limited part of your sales and decide based on the money that is left, not on conversion. Below is how to set up the test, how much data you need and which number to watch.

## What a price test actually checks

The question is not "will fewer people buy at the new price?". The answer to that is almost always "yes, a few fewer". The right question is different: **do we earn more margin from the same number of leads or visits?**

So the main metric is margin per lead (or per visit):

| Metric | Formula | What it answers |
|---|---|---|
| Conversion | Sales / leads | Does the price stop people |
| Average order value | Revenue / sales | Which package customers pick |
| Margin per sale | Price − variable costs | What each sale leaves |
| **Margin per lead** | Conversion × margin per sale | The decision metric |
| Repeat or renewal | Share still buying next month | Does the price hold over time |

Do not confuse margin with markup — the difference is covered in [margin vs markup](/en/blog/margin-vs-markup/). Pricing methods themselves are in [how to set prices](/en/blog/how-to-set-prices/).

## Break-even conversion: the number to calculate before the test

Before you start, calculate one number: how far conversion can fall at the new price before you lose.

**Break-even conversion = old conversion × old margin / new margin**

That is your line. If conversion stays above it, the new price wins. If it falls below, the old price is better.

### Worked example (illustrative example)

A training center sells a monthly course for 1,200,000 soums. Variable cost per student (the teacher's share, materials) is 500,000 soums. 30% of people who come for a consultation enrol. The new price is 1,350,000 soums.

| | Old price | New price |
|---|---|---|
| Price | 1,200,000 | 1,350,000 |
| Margin per student | 700,000 | 850,000 |
| Sales per 100 consultations | 30 | 26 (test result) |
| Revenue | 36,000,000 | 35,100,000 |
| Margin | 21,000,000 | 22,100,000 |
| Margin per lead | 210,000 | 221,000 |

Break-even conversion: 30% × 700,000 / 850,000 ≈ 24.7%. The test showed 26%, above the line. Note that **revenue actually fell** while margin grew. Had the center looked only at revenue or only at conversion, it would have rejected a good price.

A small price rise puts the line close; a big one pushes it further away. In a low-margin business such as retail, a 10% price increase can lift margin per sale by 30–50%, so the test can win even when conversion drops noticeably.

## How to set up the test: 4 methods

Showing one customer two prices at the same time is the "cleanest" A/B design, but in practice the riskiest. For a small business these options are more workable.

| Method | How it works | Upside | Risk |
|---|---|---|---|
| By period | 2–4 weeks at the old price, then 2–4 weeks at the new one | Simple, same for everyone | Seasonality and ad changes distort the result |
| By region or branch | New price in one branch, old in another | Two groups at once | Branches may not be comparable |
| By offer | Add a new package or tier, keep the old one | Tests value, not just price; ethically safe | Packages are harder to compare |
| New customers only | Existing customers keep the old price | Loyal customers are not upset | New and old customers get mixed |

If you have one location and few leads, the best choice is often an **offer test**: for example, next to the "Standard" package you add a pricier "Premium" with an extra service. You measure willingness to pay rather than just a number on a price tag. The same logic runs through the steps in [how to raise prices](/en/blog/how-to-raise-prices/).

## Sample size: how many leads you need

Honesty matters here: a small business often cannot run a statistically "proven" price test. A rough rule (for 80% power and a 5% significance level):

**Leads per group ≈ 16 × p × (1 − p) / d²**

Here p is the old conversion and d is the difference you want to detect (as a share). In the example above, with p = 0.30 and d = 0.05: 16 × 0.30 × 0.70 / 0.0025 ≈ 1,344 leads per group. For a center with 200 leads a month, that is a lot.

What you can do:

- **Make the difference bigger.** Test a 15–20% price change rather than 5% — the effect is larger and you need less data.
- **Prove the right thing.** You do not need to prove that conversion did not change — only that it stays above the break-even line.
- **Limit the risk.** Run the test on one channel, one branch or one product.
- **Treat the decision as a direction** and keep monitoring over the next months.

We cover p-values and "false winners" in [statistical significance](/en/blog/statistical-significance/), and choosing a test design in [A/B vs multivariate testing](/en/blog/ab-vs-multivariate-testing/).

## Running a price test: 6 steps

1. **Write the hypothesis.** "If we raise the course price by 12.5%, conversion will not fall from 30% to below 25%, and margin per lead will grow."
2. **Calculate break-even conversion** and put it on the first line of the test document.
3. **Freeze everything else.** Ad budget, creatives, sales scripts and promotions should not change during the test. Otherwise the result comes from something other than price.
4. **Set the duration.** At least 2 full weeks and longer than your sales cycle: if customers decide within 10 days, run the test for 3–4 weeks.
5. **Collect the right numbers:** leads, sales, average order value, refunds, discounts, margin per lead. Check that salespeople are not quietly discounting the new price.
6. **Decide and write it down.** Date, result and next step go into one log.

## Mistakes that break the result

- **Looking only at conversion.** It almost always drops; that alone is not a loss.
- **Stopping too early.** Two fewer sales in the first week can be pure chance.
- **Changing ads at the same time.** A new price plus a new creative — nobody can separate the effects.
- **Forgetting the long-term effect.** In subscriptions and courses a higher price can raise churn in month two. Check retention 1–2 months after the test.
- **Not briefing the sales team.** If a salesperson does not believe in the new price, the customer will feel it and the test is spoiled.

## Risks and ethics

A price test should not damage customer trust. Core rules:

- Do not quote different people different prices for the same product under the same conditions. If there is a difference, it needs a clear reason: another package, another branch, another term.
- Honour the price you quoted. If a customer heard the old price yesterday, sell at that price.
- Do not inflate a price only to show a "discount" later — it is deception and destroys trust.
- Tell existing customers about a price change in advance and give them a transition period.
- Check the current rules on price display and consumer protection with a lawyer.

## The test log: what to record

One row per price test is enough. A year later this log becomes one of your most valuable documents: you see in numbers, not guesses, where customers are price-sensitive and where they are not.

| Column | Example |
|---|---|
| Product and segment | Monthly course, new customers |
| Old and new price | 1,200,000 → 1,350,000 |
| Method and period | Offer test, 1–28 November |
| Break-even conversion | 24.7% |
| Result: conversion and margin per lead | 26%, 221,000 |
| Decision and date | New price adopted, 1 December |
| Next check | Retention after 2 months |

Share the log with your sales and marketing teams: when they understand why a price changed, they explain it to customers with confidence.

## Questions and answers

### How long should a price test run?

At least 2 full weeks and at least one full sales cycle. In strongly seasonal months, such as before holidays, avoid period-based tests — the result will reflect the season, not the price.

### Can I show two prices in Instagram ads?

Technically yes, but different prices for the same product quickly surface in comments and in customers' conversations. A safer route is to show two different packages or offers and give each its own lead form.

### Is a test worth it if I have few leads?

Yes, if you decide against break-even conversion. The result will not be "proven", but if it lands far above or far below the line, the direction is clear.

### Can I test a price cut the same way?

Yes, the formula is the same. But a price cut sharply reduces margin per sale, so conversion has to rise a lot. Calculate first, then test.

## Conclusion

A price test measures not conversion but the margin left from each lead. Calculate break-even conversion in advance, pick one test method, freeze everything else and log the decision. If you want to look at prices, margins and ad numbers together, book a free audit with Level Marketing — we will show where you stand today and where the growth is.

## More on this topic

- [Pricing review: margins, competitors and price elasticity](/en/blog/pricing-review/)
- [The discount trap: how to learn to sell without promotions](/en/blog/discount-trap/)
- [Contribution margin per customer: what is left after costs](/en/blog/contribution-margin-per-customer/)
