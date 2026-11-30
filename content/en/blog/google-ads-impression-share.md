---
title: Google Ads impression share: how to read lost IS
description: What impression share is in Google Ads: the formula, share lost to budget and to rank, top-of-page shares, an illustrative example and what to do when it is low or high.
date: 2026-11-30
slug: google-ads-impression-share
type: article
tags: Google Ads, impression share, search ads, ad metrics
key: korsatish-ulushi-impression-share
rubric: target
---

**Impression share (IS)** is a Google Ads metric that shows what part of the impressions your ads could have received they actually received. If IS is 40%, then out of every 10 searches where your ad could have appeared for your keywords, it appeared in only 4. The metric answers one question: "How much of the market's demand am I seeing, and why am I losing the rest?"

## Formula and logic

Google's help centre defines it as [impression share = impressions ÷ total eligible impressions](https://support.google.com/google-ads/answer/2497703).

Eligible impressions are the situations where your ad could have shown given your targeting (location, language, keywords, schedule), ad approval status and quality thresholds. Google estimates this number; you never see it directly.

The key point: IS on its own matters less than the two columns that explain **where the lost share went**:

| Metric | What it means | Where it is available |
|---|---|---|
| Search impression share | Share received on Search | Campaign, ad group, keyword |
| Search lost IS (budget) | Share of time ads didn't show because the budget ran out | Campaign level only |
| Search lost IS (rank) | Share of time ads didn't show because of low Ad Rank | Campaign, ad group, keyword |
| Search top IS | Share among ads at the top of the page | Campaign, ad group, keyword |
| Search abs. top IS | Share of impressions in the very first position | Campaign, ad group, keyword |

The budget and rank definitions are on Google's [impression share data page](https://support.google.com/google-ads/answer/7103314): lost IS (budget) exists only at campaign level, and the data updates within 1–2 days. The top-of-page shares are described [on a separate page](https://support.google.com/google-ads/answer/7501826): "absolute top" is the very first ad among the top ads.

One limitation: search partners are not included in impression share. Read IS for Google Search itself only.

## Read the three numbers together

IS alone misleads. Always put it next to the two loss columns and ask two questions:

- **Am I short of money?** High lost IS (budget) means ads stop mid-day or Google spreads them thin across the day to save budget.
- **Am I losing the auction?** High lost IS (rank) means your bid or ad quality (expected CTR, ad relevance, landing page experience) is below your competitors'. This is where [Google Ads Quality Score](/en/blog/google-ads-quality-score/) comes in.

Google lists what makes up Ad Rank on its [Ad Rank page](https://support.google.com/google-ads/answer/1722122): your bid, ad and landing page quality, Ad Rank thresholds, auction competitiveness, the context of the search (location, device, time) and the expected impact of assets such as sitelinks or a phone number. So a loss "by rank" doesn't always mean "raise the bid".

## Illustrative example: air-conditioner installation

Illustrative example. An air-conditioner installation service in Tashkent runs Google Search ads. Daily budget $20, average CPC $0.40, so roughly 50 clicks a day. The website form converts at 8%, giving 4 leads a day at $5 per lead.

The campaign report shows:

| Metric | Value |
|---|---|
| Search impression share | 40% |
| Search lost IS (budget) | 45% |
| Search lost IS (rank) | 15% |
| Search top IS | 55% |

Reading: 45% of demand is lost purely for lack of money. If CPC and conversion rate stay roughly the same, closing the budget loss lifts impressions from 40% to 85%, about 2.1 times. That's ~106 clicks, ~$42 a day and ~8–9 leads.

But this is linear arithmetic. In reality the extra traffic is usually a bit more expensive and colder: evening hours, less precise searches. It's safer to raise the budget in 20–30% steps and check cost per lead at each step. We covered what to check first in [a separate article](/en/blog/before-increasing-ad-budget/).

If cost per lead in this campaign had been above the allowable level (say $8), the conclusion would flip: adding money would only multiply bad economics.

## IS and neighbouring terms

| Metric | Question | How to read it |
|---|---|---|
| Impression share | What share of demand did I show for? | 40% means 4 out of 10 possible |
| Top IS | When I show, am I at the top? | Top positions get more clicks |
| Abs. top IS | Am I first? | Matters most for brand searches |
| CTR | How many who saw it clicked? | Shows the strength of the ad |
| Auction insights | Who am I competing with? | Overlap with competitors |

A local nuance: in Tashkent, search volume in many niches is small. So IS is more stable at campaign level and jumps quickly at keyword level. Targeting the whole of Uzbekistan raises the number of eligible impressions and pushes IS down artificially — if you only serve Tashkent, limit targeting to Tashkent.

## How to measure it in practice

1. In Google Ads, open the **Campaigns** table, then **Columns → Modify columns → Competitive metrics**, and add Search impr. share, Search lost IS (budget), Search lost IS (rank), Search top IS and Search abs. top IS.
2. Use a date range of at least 14–30 days: a single day is too noisy for IS.
3. At keyword level, look at IS and lost IS (rank) to see which keywords are losing the auction.
4. In the **Auction insights** report, see how often competitors show alongside you and who ranks above.
5. Export weekly to Google Sheets and track IS, CPC and cost per lead in one table: the trend says more than any single number.

## Decision rules

| Situation | What is happening | What to do |
|---|---|---|
| High lost IS (budget), good cost per lead | Not enough money | Raise budget in steps, or narrow schedule/location to concentrate spend on the best hours |
| High lost IS (budget), poor cost per lead | Bad economics | Fix keywords, negatives, landing page and lead quality first, then budget |
| High lost IS (rank) | Losing the auction | Match ad copy to searches, speed up the site, add assets, then bids |
| High IS (say above 85%), few leads | Demand is exhausted | New keywords, adjacent services, other channels |
| Low IS on a brand campaign | A competitor shows on your name | A separate brand campaign with enough budget |

A simple rule: **on brand searches, IS should be as high as possible**, because clicks are cheap and intent is hottest. On generic searches, chasing 100% is often pointless: the last 10–15% of share can be the most expensive and least converting traffic.

## Common mistakes

- **Making IS the goal.** 100% IS isn't efficiency. The goal is leads and sales at an allowable cost; IS only shows where growth is left.
- **Looking for lost IS (budget) at keyword level.** It exists only at campaign level. If one campaign mixes expensive and cheap keywords, the budget may flow to the wrong ones — split campaigns by intent.
- **Trusting low-volume keywords.** A keyword with a couple of searches a day can jump from 20% to 70% IS in a week. That's noise.
- **Confusing IS with other metrics.** IS is a share of impressions; [CTR](/en/blog/what-is-ctr/) is a share of clicks. High IS with low CTR means the problem is the ad itself, not reach.
- **Comparing with Performance Max.** IS in PMax combines Search and Shopping impressions, so it can't be compared directly with a regular Search campaign.

## Questions and answers

### What is a good impression share?

There's no universal norm. On brand searches, around 90% and above is a typical target. On generic service searches, a good IS is the highest share at which cost per lead stays within your allowable range: for one business that's 50%, for another 80%.

### I raised the budget and IS barely moved. Why?

Most likely the main loss isn't budget but rank (lost IS rank). Money only closes budget losses. Rank losses are solved through ad quality, the landing page and bids.

### When does IS data update?

According to Google, impression share metrics update within 1–2 days. Don't judge yesterday's change today.

### Is there impression share in Meta ads?

Meta has no such metric, because ads are shown to audiences rather than in response to a search query. In Meta you judge reach through [frequency](/en/blog/ad-frequency/) and reach.

## Conclusion

Impression share is a diagnostic metric: it shows how much of Google Search demand you capture and how much you lose to money or competition. Never read it alone: decide together with lost IS (budget), lost IS (rank) and cost per lead. In a free audit, Level Marketing will review the lost impression share in your Google Ads account and show where more money is needed and where it isn't.

## More on this topic

- [Google Ads Quality Score: what 1–10 means for your CPC](/en/blog/google-ads-quality-score/)
- [How to set up Google Ads: a step-by-step search campaign](/en/blog/how-to-set-up-google-ads/)
- [Keyword research: building a keyword list for Google Ads and SEO](/en/blog/keyword-research/)
