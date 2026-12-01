---
title: Google Ads bidding strategies: which to choose and when
description: Google Ads bidding strategies explained: Maximize clicks, Maximize conversions, target CPA and ROAS, manual CPC. Learning period and a choice table by account stage.
date: 2026-12-01
slug: google-ads-bidding-strategies
type: article
tags: Google Ads, bidding strategies, Smart Bidding, CPA, ROAS
key: google-ads-stavka-strategiyalari
rubric: target
---

Two Google Ads campaigns with the same keywords and ads can deliver completely different results, and the difference is the bidding strategy. The strategy tells Google what to aim for in every auction: clicks, leads or revenue. The wrong choice spends the budget on cheap but useless traffic, or chokes the campaign altogether. Below are the main strategies, when each works, and a table for choosing one based on the stage your account is at.

## The main strategies in brief

[Google Ads Help](https://support.google.com/google-ads/answer/2472725) groups strategies by goal. For a search campaign, the key ones are:

| Strategy | What it aims for | What it needs |
|---|---|---|
| Maximize clicks | As many clicks as possible within budget | Only an average daily budget |
| Manual CPC | You set maximum bids per keyword or ad group | Time and regular management |
| Maximize conversions | As many conversions as possible for the full budget | Working conversion tracking |
| Target CPA | Conversions around a set cost per action | Tracking and enough history |
| Maximize conversion value | As much total value (revenue) as possible | Values assigned to conversions |
| Target ROAS | Value around a set return on ad spend | Valued conversions and history |
| Target impression share | Share of impressions at the top or anywhere on the page | A specific job, such as branded searches |

In the interface, target CPA is usually set as an optional target inside Maximize conversions, and target ROAS inside Maximize conversion value. Enhanced CPC, once popular, is no longer available for Search and Display campaigns since March 2025; those campaigns were moved to manual CPC ([Google Ads Help](https://support.google.com/google-ads/answer/2464964)).

A quick reminder of terms: [CPC](/en/blog/what-is-cpc/) is cost per click, [CPA](/en/blog/what-is-cpa/) is cost per action (a lead or call), and [ROAS](/en/blog/what-is-roas/) is how much revenue came back for each unit spent on ads.

## How Smart Bidding works and why it needs data

Maximize conversions, target CPA and target ROAS are automated strategies, known as Smart Bidding. In every auction they adjust the bid based on signals such as device, location, time and query. But the algorithm learns only from the conversions you feed it.

Three practical conclusions follow:

- **Wrong conversion, wrong strategy.** If a page view or a tap on the phone number counts as a conversion, Google will multiply exactly that, not sales.
- **Few conversions, and the algorithm guesses.** With five leads a month it can't reliably tell good queries from bad ones. Here [micro-conversions](/en/blog/micro-conversions/) or a click-based strategy help.
- **Every major change restarts learning.** Switching strategy type, target or conversion settings starts a new learning period.

## The learning period: how long to wait

According to [Google Ads Help](https://support.google.com/google-ads/answer/13020501), a strategy can need up to around 50 conversion events or 3 conversion cycles to calibrate to a new objective, and less when there is plenty of data. Manual CPC has no learning period.

A conversion cycle is the usual time from click to lead. If customers leave a request five days after seeing the ad, three cycles are about 15 days. Unstable results during this time are normal.

Rules for the learning period:
- don't change the strategy or target in the first 1–2 weeks;
- don't raise or cut the budget sharply;
- judge results by week at least, not by day;
- don't make several big changes at once, or you won't know which one mattered.

## Choice table by account stage

The thresholds below are not Google requirements; they are practical decision rules for small and mid-sized business accounts.

| Stage | Sign | Strategy | What to do |
|---|---|---|---|
| 0. No tracking | Conversions aren't counted | Maximize clicks (with a max CPC limit) or manual CPC | Set up conversion tracking first |
| 1. New campaign | Tracking works, fewer than 15 conversions a month | Maximize clicks or manual CPC; with enough budget, Maximize conversions without a target | Clean search terms, collect data |
| 2. Steady leads | More than 30 conversions a month, CPA is known | Maximize conversions, then target CPA | Set the target at your actual CPA |
| 3. Values differ | Orders vary in size, value comes from the CRM | Maximize conversion value, then target ROAS | Start ROAS at the actual figure |
| Special job | Not falling below competitors on branded searches | Target impression share with a CPC limit | Watch the [impression share](/en/blog/google-ads-impression-share/) report |

Stages go in order. Setting target CPA straight away in an account with few conversions is the most common mistake: the campaign loses impressions and the complaint becomes "the budget isn't spending".

## Worked example

**Illustrative example.** A furniture maker in Tashkent runs a search campaign at 9,000,000 soums a month.

**Months 1–2.** Conversion tracking is set up, the strategy is Maximize clicks with a 3,000-soum max CPC limit. Result: 4,000 clicks, 60 leads. CPA = 9,000,000 ÷ 60 = 150,000 soums. Search terms are cleaned every week.

**Month 3.** Sixty leads a month is enough to switch to Maximize conversions. No target is set. Result: 75 leads, CPA = 120,000 soums.

**Month 4.** A target CPA is added. Which value?

| Target CPA | Expected result |
|---|---|
| 60,000 soums ("make it half the price") | The algorithm drops out of many auctions, budget doesn't spend, fewer leads |
| 120,000 soums (actual level) | Volume holds, the algorithm runs steadily |
| 105,000 soums (after 2–3 weeks, ~10–15% lower) | CPA declines gradually, volume stays under control |

Rule: start from the actual figure and change the target step by step, waiting for learning to finish each time. If the sales team turns only 30% of leads into sales, one sale costs 120,000 ÷ 0.3 = 400,000 soums. Choose the target CPA by comparing it with that number and the product margin, not by wishing it were cheaper.

## How to tell the strategy is working

Look at a set of metrics over the 2–4 weeks after learning ends, not at a single number:

| Metric | Good sign | Warning sign |
|---|---|---|
| Number of conversions | Growing or stable | Falling at the same budget |
| CPA or ROAS | Moving towards the target | Far from the target for weeks |
| Budget spend | Almost fully spent | 30% or more left unspent |
| Search terms | Relevant to the service | Many generic or random queries |
| Leads in the CRM | Match conversions in the ad account | Noticeably fewer than the ad account shows |

The last row matters most: if the ad account shows 80 conversions but the CRM received 50 real leads, the strategy is optimising for noise. Fix tracking first, then judge the strategy.

## Common mistakes

- **Optimising for the wrong conversion.** Only a real lead, call or purchase should be a primary conversion. Secondary actions are for observation.
- **Switching strategy every three days.** Each change restarts learning, and the account never settles.
- **Maximize clicks with no limit.** On a small budget, a few expensive clicks eat the whole day. Set a max CPC limit.
- **Target CPA too low or target ROAS too high.** The campaign almost stops serving.
- **Ignoring Quality Score.** Automated bidding also pays more when [Quality Score](/en/blog/google-ads-quality-score/) is low. Ad and landing page quality still matter.

Meta's strategy logic is similar but has differences — see [Meta bid strategies](/en/blog/meta-bid-strategies/).

## Questions and answers

### Which strategy should a new account start with?

If tracking works but there's no history, use Maximize clicks (with a CPC limit) or manual CPC. Once leads are steady, move to Maximize conversions.

### Impressions dropped sharply after I set a target CPA. What now?

The target is probably far below your actual CPA. Raise it to the actual CPA of the last 2–4 weeks and wait for learning to finish.

### Is manual CPC outdated?

No. It is useful for control in campaigns with small budgets, few conversions or very narrow keyword sets. But it takes time: bids need checking every week.

### How often can I change the strategy?

There's no hard rule, but respect the learning period: up to around 50 conversions or 3 conversion cycles. In practice, leave at least two weeks between major changes.

## Conclusion

The bidding strategy should match the account's stage: no tracking means clicks and manual control; steady leads mean Maximize conversions and then target CPA; differing order values mean conversion value and ROAS. Set targets from real numbers and give the algorithm time to learn. In a free audit, Level Marketing checks the strategies and conversion settings in your Google Ads campaigns.

## More on this topic

- [What is CPA: cost per action, formula and target CPA](/en/blog/what-is-cpa/)
- [Google Ads Quality Score: what 1–10 means for your CPC](/en/blog/google-ads-quality-score/)
- [Google Ads impression share: how to read lost IS](/en/blog/google-ads-impression-share/)
