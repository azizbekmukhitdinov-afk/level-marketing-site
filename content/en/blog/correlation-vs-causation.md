---
title: Correlation vs causation: 5 traps in marketing decisions
description: Two numbers rising together doesn't mean one caused the other. Seasonality, simultaneous changes, selection bias, and how to check them with tests and holdout groups.
date: 2026-12-01
slug: correlation-vs-causation
type: article
tags: analytics, testing, holdout group, marketing decisions
key: korrelyatsiya-va-sababiyat
rubric: biznes
---

"We raised the ad budget, sales went up, so the ads worked." That may be true, but it doesn't have to be: sales might have grown that month anyway. Two numbers moving together (correlation) doesn't prove that one caused the other (causation). This article covers the five most common traps in marketing and how to check them with simple tests.

## What correlation is and why it isn't enough

Correlation means two metrics change at the same time: one goes up and the other goes up (or down). It is a useful signal because it tells you where to look. But a decision needs a different question: **what would have happened to Y if we hadn't done X?**

Without an answer to that question, a business makes two kinds of mistakes:

- it keeps paying for something that doesn't work, because it happened to coincide with growth;
- it switches off something that works, because its effect was hidden under another factor (a seasonal dip, for example).

## 5 traps in marketing

| Trap | What it looks like | How to check |
|---|---|---|
| Common cause (season) | Budget and sales rose together in November | Same month last year, seasonality index |
| Simultaneous changes | New website + new creatives + a promotion in one week | One change at a time, or an A/B test |
| Selection bias | Retargeting delivers the cheapest sales | Holdout group |
| Reverse causation | Months with high sales also have big budgets | Compare budget decision dates with sales dates |
| Regression to the mean | The worst creative was replaced and CPL fell | Compare with creatives that weren't changed |

### 1. Common cause: the season

Before holidays the budget goes up and so do sales. But both have the same cause: the season. To see what the ads contributed, compare with the same period last year or use a [seasonality index](/en/blog/seasonality-index/).

### 2. Simultaneous changes

In one week a new website went live, the creatives were refreshed and a discount was announced. Sales grew 30%, but which change worked? There is no way to know. Next month the discount ends, sales drop, and the team decides "the website is bad".

### 3. Selection bias

Retargeting almost always shows the cheapest sales in reports. The reason is simple: it is shown to people who already visited the site and filled a cart, people who were close to buying anyway. In the same way, loyalty card holders buy more, but the card didn't make them do it; frequent buyers are the ones who sign up for the card. There is one proper check here: don't show the ads to part of the audience and measure the difference. More in [incrementality and lift tests](/en/blog/incrementality-lift-test/).

### 4. Reverse causation

Sometimes sales drive the budget, not the other way round: in a good month the owner puts more money into ads. On a chart they move together, but the causation runs backwards. The check: put the dates side by side — when was the budget raised, and when did sales grow?

### 5. Regression to the mean

The worst-performing creative or salesperson usually improves on their own the next period, because part of the bad result was chance. If something was changed at exactly that moment, the improvement gets credited to the change. The check: did similar items that were not changed also improve?

## Illustrative example: budget up, sales up

Illustrative example. A furniture store spent 8 million soums on Instagram ads in October and got 120 sales. In November the budget went up to 12 million soums and sales reached 170. First conclusion: the extra 4 million soums brought 50 sales, so each extra sale cost 80,000 soums.

Now let's account for the season. Last year, with an unchanged budget, sales grew 30% from October to November. So even without the budget increase, you could expect about 120 × 1.30 = 156 sales.

| Metric | Simple calculation | Season-adjusted |
|---|---|---|
| Extra sales | 170 – 120 = 50 | 170 – 156 = 14 |
| Extra budget | 4,000,000 soums | 4,000,000 soums |
| Cost per extra sale | 80,000 soums | about 285,700 soums |

That is a gap of three and a half times. If the margin on one sale is 200,000 soums, the first calculation says raising the budget is very profitable; the second says it loses money. Even this estimate is rough: last year's growth may not repeat. So the next step is a real test.

## How to check: 4 methods

**A/B test.** The audience is split at random: one half sees version A, the other version B. Random assignment removes selection bias. It suits creatives, copy, landing pages and forms. Types and how to choose: [A/B vs multivariate testing](/en/blog/ab-vs-multivariate-testing/).

**Holdout group.** Part of the base gets nothing — no message, no ads. The difference is your effect. It is the easiest method for broadcasts, cashback and win-back campaigns.

**Geo test.** Ads run in one city or district and not in a similar one. The districts must be comparable, and nothing else should differ between them during the test.

**On/off periods.** The channel runs for two weeks, pauses for a week, then runs again. It is the cheapest method but the noisiest: seasons and holidays get mixed in.

A holdout example (illustrative example): a clinic sends an offer for a preventive check-up through a Telegram bot to a base of 5,000 people. 4,000 receive it, and 1,000 stay in a holdout group. After a month, 6.0% of the messaged group booked, versus 4.5% of the holdout. The real effect of the broadcast is 1.5 percentage points, or 4,000 × 1.5% = 60 extra bookings. Without the holdout, the report would have credited the broadcast with all 240 bookings, although 180 of them would have happened anyway.

## Rules before you run a test

- **Write the hypothesis down first.** "What changes, which metric, by how much", before the test starts. A template: [marketing experiments](/en/blog/marketing-experiments-ice/).
- **One change at a time.** Nothing else changes during the test.
- **Enough volume.** Each group needs hundreds of observations, not dozens. At small numbers a difference can be pure chance.
- **Fix the duration in advance.** Don't stop the test on the day you like the result; that also turns chance into a "cause".
- **The target metric is sales or margin.** Not clicks or likes. Why: [vanity metrics](/en/blog/vanity-metrics/).

Attribution reports don't show causation either: they share credit between touchpoints on the customer path, but they don't answer "what would have happened without the ads". More on that difference: [last click vs first click](/en/blog/last-click-vs-first-click/).

## 6 questions before you credit a result

When the monthly report raises the question "what drove this growth?", go through this list. Every "yes" lowers your confidence in the conclusion:

1. Was there a season or a holiday in this period?
2. Did two or more things change at once (price, creative, website, sales team)?
3. Is the audience showing the result made up of people who were close to buying anyway?
4. Was the budget raised after the growth rather than before it?
5. Does the comparison start from an unusually bad or unusually good period?
6. Are the numbers small — dozens of leads and sales rather than hundreds?

If three or more answers are "yes", label the conclusion a hypothesis and plan a test for next month. This also changes the team culture: instead of arguing about who is right, people ask how to check it. Be especially careful with averages: one large deal can reshape a whole month's chart, as explained in [average vs median](/en/blog/average-vs-median/).

## Questions and answers

### Does every decision need a test?

No. A test costs money and time. Use it for large and repeated decisions: a big budget increase, closing a channel, a permanent promotion. Small, easily reversible changes can be judged by plain observation.

### What if our base is too small for a holdout group?

Run several broadcasts in a row with the same setup and add up the results. If one test gives an unreliable difference, the sum of three or four tests gives a clearer picture.

### Can platform lift reports be trusted?

They are more reliable than ordinary attribution because they are built on a random holdout group. But they measure conversions inside the platform; check the result against real sales in your CRM.

### What if a test is impossible?

Do at least three checks: compare with the same period last year, compare with a channel or branch where nothing changed, and mark the date of the change on the chart. This doesn't prove causation, but it protects you from the worst mistakes.

## Conclusion

Correlation tells you where to look; causation tells you where to put money. Conclusions that ignore the season, simultaneous changes and selection bias send budget to the wrong channels. A simple A/B test and a holdout group answer many questions cheaply. If you want to know what your ads really contribute, start with Level Marketing's free audit.

## More on this topic

- [Incrementality and lift tests: would the sale happen anyway?](/en/blog/incrementality-lift-test/)
- [A/B vs multivariate testing: which to use and when](/en/blog/ab-vs-multivariate-testing/)
- [Marketing experiments: hypotheses, ICE scoring and a test log](/en/blog/marketing-experiments-ice/)
