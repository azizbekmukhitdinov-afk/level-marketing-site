---
title: Lead forecasting: budget, CPL trend and seasonality ranges
description: How to forecast next month's leads from budget, CPL trend and seasonality: low, base and high scenarios, and how to check the forecast against actuals during the month.
date: 2026-12-01
slug: lead-forecasting
type: article
tags: leads, forecasting, CPL, seasonality, analytics
key: lidlar-prognozi
rubric: target
---

"How many leads will we get next month?" The answer drives the sales team's schedule, the cash plan and the ad budget. Most businesses answer with a simple sum: last month's CPL and the new budget. That approach ignores the season, the way leads get more expensive as the budget grows, and the forecast's own error. In this article we build a lead forecast from five components, express it as three scenarios rather than one number, and show how to check it against actuals as the month goes on.

## The core forecasting formula

The number of leads from ads is the product of two numbers:

**Leads = budget × leads per 1 million soums**

Leads per 1 million soums is simply CPL turned upside down (1,000,000 / CPL). It is easier to work with in a forecast because the effects of season and budget can be added as multipliers. Five factors drive it:

| Component | Question | Data source |
|---|---|---|
| Base efficiency | How many leads does 1 million soums bring, ignoring the season? | Last 3 months, adjusted for seasonality |
| Trend | Is efficiency rising or falling month to month? | Direction of the adjusted series |
| Seasonality | How different is the forecast month from a typical month? | Monthly index from past years |
| Budget effect | How does efficiency change when the budget changes? | Past budget steps |
| One-off factors | Holidays, price changes, a new website, a promotion | Marketing calendar and plan |

Leads that come without ads (referrals, organic search, people messaging your profile directly) are forecast separately and added at the end. Mixing them into the ad formula overstates the effect of the budget.

## Count leads the same way

A forecast depends on which leads you count. Leads in the ad account, leads in the CRM and unique contacts without duplicates are three different numbers. The forecast and the actuals must come from the same source, ideally the CRM, because those are the leads that reach the sales team. If the numbers do not match, first [reconcile the ad account and the CRM](/en/blog/ad-leads-vs-crm-mismatch/), then forecast.

## Removing the season: what a CPL "increase" really means

If CPL has risen in recent months, the first question is: trend or season? To separate them, divide each month's efficiency by that month's seasonality index. The index is the month's efficiency divided by the yearly average, calculated from 2–3 past years of data; the method is laid out step by step in the article on the [seasonality index](/en/blog/seasonality-index/).

Illustrative example. A training centre spent 9 million soums a month from September to November:

| Month | Leads (CRM) | CPL, soums | Leads per 1 mln | Season index | Adjusted efficiency |
|---|---|---|---|---|---|
| September | 297 | 30,303 | 33.0 | 1.10 | 30.0 |
| October | 279 | 32,258 | 31.0 | 1.03 | 30.1 |
| November | 270 | 33,333 | 30.0 | 1.00 | 30.0 |

In the raw numbers, CPL rose 10% over three months, and the obvious conclusion is "the ads are burning out". The adjusted series is flat: about 30 leads per 1 million. The decline was seasonal and ad quality did not change. There was no need to rush new creatives or cut the channel.

The trend comes from the adjusted series. If it is falling by, say, 3% a month, carry that forward to the forecast month. Do not extrapolate far from three points: a trend is reliable a month or two ahead, not half a year.

## The budget effect: more money, more expensive leads

When the budget goes up, efficiency usually goes down as the platform moves into broader, colder audiences. How much varies by business, and only your own data can tell you: what happened to efficiency when you raised the budget by 20–30% before? The measurement method is in the article on [marginal CAC](/en/blog/marginal-cac/). Without such data, make the base scenario more cautious in a month with a sharp budget increase, then refine the adjustment from next month's actuals.

## Worked example: a forecast for January

Illustrative example, continuing with the training centre. The owner wants to raise the January budget from 9 to 12 million soums.

- **1. Base efficiency:** the adjusted series is ~30.0 leads per 1 million, with a flat trend.
- **2. Season:** past years put the January index at 1.20, as interest rises with the start of a new study term. 30.0 × 1.20 = 36.0 leads per 1 million.
- **3. Budget effect:** previously, a budget increase of about 30% cut efficiency by ~10%. 36.0 × 0.9 = 32.4 leads per 1 million.
- **4. Ad leads:** 12 million × 32.4 = **389 leads**, expected CPL ≈ 30,850 soums.
- **5. Organic leads:** about 40 a month on average, added separately. Total ≈ 429.

For comparison, the "simple" method: November CPL was 33,333 soums, so 12 million / 33,333 = 360 leads. The gap is 29 leads, which is several extra working days of load for the sales team. The simple method ignored both the January season and the budget effect; by chance they partly cancel out, but you cannot know that in advance.

## Three scenarios, not one number

Every forecast is wrong. The question is by how much, and your own history answers it: keep a log of the gap between forecast and actuals.

Illustrative example, a 6-month log:

| Month | Base forecast | Actual | Error |
|---|---|---|---|
| June | 250 | 205 | −18% |
| July | 220 | 231 | +5% |
| August | 300 | 273 | −9% |
| September | 265 | 297 | +12% |
| October | 290 | 279 | −4% |
| November | 303 | 270 | −11% |

Errors range from −18% to +12%, averaging −4%. Two conclusions follow:

- **Range:** setting aside the single most extreme month, we take −15% as the lower bound and +10% as the upper bound.
- **Bias:** an average error of −4% means the forecast is slightly optimistic. If it repeats for another 2–3 months, lower the base forecast by 4% as a rule.

January scenarios (ad leads, budget 12 million soums):

| Scenario | Leads | CPL, soums | Sales (20% conversion) |
|---|---|---|---|
| Low | 331 | 36,250 | 66 |
| Base | 389 | 30,850 | 78 |
| High | 428 | 28,040 | 86 |

Tie a decision to each scenario: in the low case, can the sales team cope without extra staff; in the high case, can it still answer leads within 30 minutes? Level Marketing answers its own leads to the same 30-minute standard, which is exactly why a forecast matters for staffing.

## Checking against actuals during the month

A forecast is useful during the month, not just at the end. Build a daily plan line: spread each scenario's total across the days of the month (give holidays and weekends a smaller share if they are weaker) and compare the cumulative actuals with those lines.

Illustrative example. On 10 January:

| Metric | Low | Base | High | Actual |
|---|---|---|---|---|
| Cumulative leads after 10 days | 107 | 125 | 138 | 104 |

Actuals are below even the low scenario line. That is a signal, but not yet a reason to panic. The order of checks:

- **1.** Are all leads reaching the CRM (form connection, duplicate filter)?
- **2.** Is spend on pace, or is budget going unspent?
- **3.** Has CPL risen, or have leads fallen together with spend?
- **4.** Is there a new factor: the website went down, the price changed, creative frequency climbed?

If the cause is found, fix it and leave the forecast as it is. If not, plan for the low scenario until the month ends. Turning such bounds into automatic alerts is covered in the article on [metric alerts](/en/blog/metric-alerts-thresholds/).

At month-end, log the actuals, calculate the error, and use [plan vs actual analysis](/en/blog/plan-vs-actual-analysis/) to break the gap into components: did the budget differ from plan, did CPL, or did the season behave differently than expected? That way the model learns from its own error every month.

## Common mistakes

- **Forecasting ad-account leads but comparing them with CRM leads.** Part of the gap is not forecast error but a difference in sources.
- **Basing the forecast on one month's CPL.** A single month can be random; use at least three, adjusted for the season.
- **Twice the budget, twice the leads.** Because of diminishing returns, this almost never happens.
- **Crediting organic leads to ads.** Later, when ads pause, leads fall less than expected and the wrong conclusion gets drawn.
- **A forecast without a range.** A single number creates false precision and turns every deviation into a "problem".

## Questions and answers

### What if I have no seasonality data?

With only one year of data, pull the index towards 1 (for example, average your index with 1). With no data at all, set the seasonal component to 1 but widen the range.

### How far ahead can I forecast?

For leads, one month ahead is reasonably reliable. A quarter is possible, but the range widens and it needs updating monthly. Annual numbers call for a [sales forecast](/en/blog/sales-forecast/) and a budget plan.

### How do I forecast a new channel?

You don't. A new channel is a test: it gets a budget, but its leads stay out of the main forecast. After two months of data it joins the model.

### What forecast error is normal?

There is no universal norm; it depends on volume. At 30 leads a month, ±25% is ordinary; at 500 leads the error is smaller. What matters is not the size of the error but that it shrinks over time and does not keep leaning one way.

## Conclusion

A lead forecast is built from five parts: base efficiency adjusted for the season, trend, seasonality index, budget effect and one-off factors. Present it as three scenarios, compare it with a daily line during the month and log the error at the end, and within three months your forecast will be noticeably more accurate. If you want help building such a model from your ad and CRM data, book a free audit with Level Marketing.

## More on this topic

- [Sales forecasting: pipeline, run-rate and seasonality](/en/blog/sales-forecast/)
- [Media plan: what it is and how to build one, with a template](/en/blog/media-plan/)
- [Cost per lead (CPL): what it is and how to lower it](/en/blog/cost-per-lead-cpl-how-to-lower/)
