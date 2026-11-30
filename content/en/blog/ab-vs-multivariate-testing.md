---
title: A/B vs multivariate testing: which to use and when
description: How A/B and multivariate tests differ: how much traffic each needs, which to choose for landing pages and ad messages, a sample size formula and a worked example.
date: 2026-11-30
slug: ab-vs-multivariate-testing
type: article
tags: ab testing, multivariate testing, landing page, conversion rate, marketing analytics
key: ab-va-multivariant-test
rubric: biznes
---

An A/B test is an experiment in which two versions of one element are shown to random halves of an audience to see which performs better. A multivariate test changes several elements at once (headline, image, button) and tests every combination of them. Both answer "which version is better", but their traffic needs differ several times over. Below: when to choose which, how many visits you need, and practical rules for a small business in Uzbekistan.

## The key difference

| | A/B test | A/B/n test | Multivariate test |
|---|---|---|---|
| What changes | One element or a whole page | One element, 3–4 versions | Several elements at once |
| Number of versions | 2 | 3–4 | Product of combinations (e.g. 3 × 2 × 2 = 12) |
| Question it answers | "Which is better?" | "Which of several ideas wins?" | "How much does each element matter, and how do they interact?" |
| Traffic needed | Lowest | Medium | Highest |
| Who it suits | Almost everyone | Sites and ads with medium traffic | Sites with hundreds of thousands of visits a month |

An important nuance: an A/B test is not limited to "one small detail". Comparing two completely different landing pages is also an A/B test, and with little traffic, versions that differ this much are the most useful to test.

## Why multivariate tests need so much traffic

Each version needs enough visits for a reliable result. A widely used statistical approximation (95% confidence, 80% power) gives the visits needed per version:

**n ≈ 16 × p × (1 − p) ÷ d²**

Here p is the current conversion rate and d is the difference you want to detect (in absolute terms). It is a rough estimate; use an online sample size calculator for an exact figure.

Two conclusions follow. First, detecting a small difference is very expensive: halve the difference and you need four times the traffic. Second, in a multivariate test the required traffic is multiplied by the number of combinations. Twelve combinations means six times the visits of an A/B test.

## Illustrative example: a training centre's landing page

Illustrative example. An English language centre's landing page gets 300 visitors a day from ads and converts at 4%, which is 12 leads a day. We cover page structure block by block in [a landing page that converts](/en/blog/landing-page-that-converts/).

The team has ideas for three elements: 3 headlines, 2 photos and 2 form buttons. That is 12 combinations.

| Scenario | Needed per version | Versions | Total visits | Duration at 300 visits/day |
|---|---|---|---|---|
| A/B, detect 4% → 5% | 6,144 | 2 | 12,288 | ~41 days |
| Multivariate, 4% → 5% | 6,144 | 12 | 73,728 | ~246 days |
| A/B, detect 4% → 6% | 1,536 | 2 | 3,072 | ~10 days |
| Multivariate, 4% → 6% | 1,536 | 12 | 18,432 | ~61 days |

The maths: 16 × 0.04 × 0.96 ÷ 0.01² = 6,144; with d = 0.02 it is 1,536.

Conclusion: at this traffic level a multivariate test is practically impossible, since over eight months the offer, season and prices will all change. The right path is to A/B test the one idea with the biggest potential impact (for example, the offer in the headline: "Free level test" vs "30% off the first month") and choose a bold version that could plausibly lift conversion from 4% to at least 6%.

## What to choose based on traffic

| Visits per month (or ad audience) | What you can do | What to avoid |
|---|---|---|
| Up to 3,000 | A/B tests with big differences: another offer, page or form | Button colour and small copy tests |
| 3,000–20,000 | One A/B test a month, sometimes an A/B/n with 3 versions | Multivariate tests |
| 20,000–100,000 | Regular A/B tests; carefully, a small 4-combination multivariate | 10+ combinations |
| Over 100,000 | Full multivariate tests and studying how elements interact | Overlapping simultaneous tests |

The rule is simple: the less traffic you have, the more the versions must differ.

## What to test first on a landing page

A rough order by impact:

- **1.** The offer: what you give and on what terms (free consultation, discount, guarantee).
- **2.** Headline and first screen: what someone understands in 3 seconds.
- **3.** The form: number of fields and questions. There is a trade-off between lead volume and quality; see [lead form questions](/en/blog/lead-form-questions/).
- **4.** Trust elements: reviews, results, licences.
- **5.** Design details: colour, photos, button text.

First make sure conversions are counted correctly: [what is conversion rate](/en/blog/what-is-conversion-rate/). With a mis-measured conversion, even the best test produces a false result.

## For ad messages and creatives

In advertising, a test is limited by audience and budget rather than visits. The A/B test tool in Meta Ads Manager splits the audience between versions so one person does not see both; how to set up a creative test is covered in [A/B testing ad creatives](/en/blog/ab-testing-ad-creatives/).

In Google Ads, experiments take a share of the original campaign's traffic and budget, and you choose the percentage. In Search campaigns the split can be cookie-based or search-based, and only one experiment can run at a time ([Google Ads Help](https://support.google.com/google-ads/answer/6261395)).

For Telegram and SMS messages you build the test yourself: randomly split your customer list into two halves (for example, by even or odd last digit of the phone number), send each half its own message and compare sales in the CRM. The call to action in each message is a website link or a lead form, so the result can be tracked fully.

Multivariate logic in ads is often automated: platforms combine several headlines and images themselves. That is convenient, but it is not a test: the algorithm quickly moves budget to one version and the others do not get an equal chance.

## Testing rules

- **One primary metric.** Choose it in advance: lead, qualified lead or sale. Watch eight metrics and one of them will "win" by chance.
- **Full weeks.** Monday and Saturday audiences differ; run tests in 7-day cycles.
- **Fix the duration up front.** Calculate the sample you need and do not stop before reaching it. Checking daily and stopping at the first "difference" is the mistake that most often produces a false winner.
- **Check the group ratio.** If you planned 50/50 and got 58/42, the split has a technical fault; do not trust the result.
- **Track through to the sale.** The version with cheaper leads may also bring worse ones. Log every test in a hypothesis journal; the method is in [marketing experiments](/en/blog/marketing-experiments-ice/).

## Common mistakes

- **Multivariate tests on low traffic.** You wait for months and the result is still blurry.
- **Testing tiny details.** At 300 visits a day, you will not detect a button colour difference.
- **Several tests at once.** If the landing page and the ads change together, you cannot tell which one worked.
- **Confusing an A/B test with a lift test.** A/B shows which version is better, not whether the ads are needed at all. That question needs [incrementality and lift tests](/en/blog/incrementality-lift-test/).

## Questions and answers

### What is the minimum number of leads for an A/B test?

The exact number depends on your conversion rate and the expected difference. As a practical guide, if each version does not reach at least a few dozen target actions, the result is too close to chance. Use the formula above.

### Can I run several A/B tests in a row instead of a multivariate test?

Yes, with little traffic that is the best approach. The downside is that you will not see how elements interact, which usually does not matter much for a small business.

### How long should a test run?

Until it reaches the required sample, and at least one full week. If that takes more than a month or two, make the hypothesis bolder or increase traffic.

### Should I switch the winner to 100% straight away?

Yes, but keep watching the result for the next 2–4 weeks. Sometimes the difference shrinks once the novelty effect wears off.

## Conclusion

A/B testing suits almost any business, especially with versions that differ a lot. Multivariate testing needs a great deal of traffic and is impractical for most small sites in Uzbekistan. Work out your traffic first, then choose the test type. If you want to know which test to start with on your site or in your ads, book a free audit with Level Marketing.

## More on this topic

- [A/B testing ad creatives: how to run it](/en/blog/ab-testing-ad-creatives/)
- [Incrementality and lift tests: would the sale happen anyway?](/en/blog/incrementality-lift-test/)
- [A landing page that converts: the structure, block by block](/en/blog/landing-page-that-converts/)
