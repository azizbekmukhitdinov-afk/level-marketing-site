---
title: Google Ads search terms report: a weekly review routine
description: How to read the search terms report every week: which queries to add as keywords, which to exclude, how much is hidden, and an illustrative example with costs.
date: 2026-12-01
slug: search-terms-report
type: article
tags: Google Ads, search terms, negative keywords, search advertising
key: qidiruv-sorovlari-hisoboti
rubric: target
---

A keyword is what you tell Google. A search term is what a person actually typed. The gap between the two usually eats 10–30% of a budget, and the only place you can see it is the **search terms report**. This article covers how to read it in 20 minutes a week, a decision table for every query, and an illustrative example with real-looking costs.

## What the report shows and where to find it

According to the [Google Ads Help page on the search terms report](https://support.google.com/google-ads/answer/2472708), it shows the **actual searches** that triggered your ads on the Search Network and how the ads performed for them. To open it: in the left menu go to **Campaigns → Insights and reports → Search terms**.

The most useful columns:

- **Search term** — what the person typed.
- **Match type** — how closely the term relates to your keyword: whether it came in through exact, phrase or broad match.
- **Keyword** — which of your keywords caught the search. This column is hidden by default; turn it on via Columns → Attributes. Without it, decisions are guesswork: the problem is often not the search term but the keyword that let it in.
- **Clicks, Cost, Conversions, Cost/conv.** — money and outcome.

One important limitation: for privacy reasons Google **omits search terms that not enough people searched for**. Part of your spend is always "invisible". More on that below.

## Why weekly, not monthly

Two reasons. The first is money. If a small account spends $100–200 a week, one irrelevant query can easily take $30–50 over a month. The second is automated bidding. When a conversion-focused strategy gets a lucky lead from an irrelevant query, it starts looking for more traffic like it. Stopping that early is cheaper than repairing it at the end of the month.

In the first two weeks of a new campaign, check the report every 2–3 days: that is when most junk queries appear. After that, once a week is enough.

We covered how to build the keyword list in our [keyword research guide](/en/blog/keyword-research/). The search terms report is that list's reality check.

## The 20-minute routine

Work in the same order every week, otherwise the review turns into "whatever caught my eye".

1. Set the date range to **last 7 days** and sort search terms by **Cost**, descending.
2. Turn on the Keyword and Match type columns.
3. Review the 20–30 most expensive terms: they carry most of the spend.
4. Then filter for terms with conversions that are not yet keywords ("Added/Excluded" shows "None").
5. Make a decision for each term using the table below.
6. Add negatives and place new keywords in the right ad group.
7. Note the "Other search terms" row at the bottom and the hidden share.

## Decision table: keyword, negative or leave

This is a starting rule. Adjust the numbers to your niche and order value.

| Situation | Signal | Decision |
|---|---|---|
| Term is on target and converts | 1+ conversion, CPA below target | **Add as keyword** (exact or phrase) to the matching ad group |
| Term is completely off topic | "job", "free", "DIY", another city, another service | **Negative keyword** (campaign level or shared list) |
| Term is relevant but data is thin | 1–5 clicks, no conversions | **Leave it**, check again next week |
| Term is relevant, many clicks, no conversions | Spend above 2–3× target CPA | Check landing page and ad; if that fails, **negative** |
| Term is relevant but in the wrong ad group | A price query triggered from the "location" group | Add as keyword to the right group, **negative** in the old one |
| Competitor brand name | Search for another company's name | A strategic call: usually **negative**, unless you run a separate campaign |

The most common mistake is excluding a whole query. Exclude "air conditioner technician job tashkent" in exact match and tomorrow "air conditioner technician job chilanzar" shows up. The right move is to add the single word **"job"** (in Uzbekistan, also the Uzbek "vakansiya" and its Russian equivalent) as a broad-match negative.

The opposite mistake: a short negative cuts good traffic. Exclude "cheap" and you lose ready buyers searching "cheap ac cleaning tashkent". Before adding any negative, ask yourself: could someone using this word become a customer?

## Hidden terms: how much you can't see

Because Google omits rare queries, the total cost in the report is lower than the campaign's cost. The gap is easy to calculate:

**Hidden share = (Campaign cost − Cost of terms in the report) / Campaign cost**

Log this number every week. If it jumps (say, from 15% to 40%), it usually means keywords have drifted into overly broad matching or the strategy has started chasing long, rare queries. You can't see hidden terms, but you can influence them:

- move broad-match keywords that don't convert to phrase or exact match;
- apply a ready negative list up front (free, job, course, download, plus their Uzbek equivalents such as bepul, vakansiya, o‘qish and the same words in Russian);
- make the landing page copy more specific — Google also uses page content when matching queries.

## Illustrative example: air conditioner repair

*Illustrative example.* An air conditioner repair service in Tashkent spends $80 a week on a search campaign. Target cost per lead is $8. The most expensive terms in the report:

| Search term | Clicks | Cost | Leads | Decision |
|---|---|---|---|---|
| konditsioner ta’mirlash toshkent (ac repair tashkent) | 38 | $26 | 4 | Already a keyword, leave |
| konditsioner sotib olish (buy an ac) | 22 | $15 | 0 | Negative: "sotib olish", "sotiladi" |
| ac repair yunusabad, typed in Russian | 6 | $5 | 2 | Add as an exact-match keyword |
| konditsioner freon zapravka narxi (ac gas refill price) | 11 | $8 | 1 | Add to a separate "refill" ad group |
| konditsioner ustasi vakansiya (ac technician job) | 7 | $4 | 0 | Negative: "vakansiya", "ish" |
| konditsioner ta’mirlash o‘zim (repair ac myself) | 9 | $6 | 0 | Negative: "o‘zim", "o‘zi", "video" |

The report's total cost is $64; the campaign cost is $80. Hidden share: (80 − 64) / 80 = **20%**.

Now the maths. The three excluded terms ($15 + $4 + $6) spent **$25** in a week without a single lead. That is 31% of the weekly budget. Before the changes, 7 leads cost $80, or $11.40 each. After the negatives, the same $80 goes to relevant queries. If their conversion rate holds ($55 for 7 leads, or $7.90 each), the same budget could bring about 10 leads. That is not guaranteed: if relevant searches are limited, the budget may simply not spend — [impression share](/en/blog/google-ads-impression-share/) will show you that.

Notice also that the Russian-language query brought two leads. That is a signal: Russian queries may need their own ad group and a Russian ad. In Tashkent, searches arrive mixed — Uzbek Latin, Uzbek Cyrillic and Russian — as we explain in [Uzbek search: Latin, Cyrillic and Russian-language queries](/en/blog/uzbek-search-latin-cyrillic/).

## Five decision-making mistakes

- **Concluding from one lead.** One lead a week can be luck. Look at 2–3 weeks of data before adding a keyword.
- **Not checking conversions.** If a page view or button click counts as a "lead", the report lies. Check conversion tracking first.
- **Sorting by clicks only.** Fifty cheap-click terms may do less damage than five expensive ones. Sort by cost.
- **Typing negatives into each campaign by hand.** Create a shared negative keyword list and attach it to all campaigns — you update it in one place.
- **Leaving the Keyword column off.** If you don't know which keyword brings the junk, you clean up the symptom, not the source.

## Questions and answers

### What if the report shows very few terms?

Widen the range to 30 days. With a small budget, weekly data is thin and many terms don't pass the privacy threshold. If the hidden share is above 50%, consider tightening your broad-match keywords.

### Should negatives go at campaign level or ad group level?

Completely off-topic words (job, free, course) belong in a shared list or at campaign level. Negatives used to steer traffic from one ad group to another belong at ad group level.

### Do I need separate keywords for Russian and Uzbek searches?

Yes, if they bring meaningful traffic. Google may match queries with similar meaning automatically, but an ad in the searcher's language gets clicked more often. Give Russian queries their own ad group and a Russian ad.

### Can this be automated?

Partly: Google Ads scripts or automated rules can export the terms as a list. But the decision — does this query fit your business — is still made by a person.

## Conclusion

The search terms report is the cheapest optimisation in Google Ads: it costs no money, just 20 minutes a week. Sort by cost, turn on the Keyword column, decide with the table, and track the hidden share. If you want to know how much of your budget goes to irrelevant searches, book a free audit with Level Marketing — we will review the account and answer with specific numbers.

## More on this topic

- [How to set up Google Ads: a step-by-step search campaign](/en/blog/how-to-set-up-google-ads/)
- [Keyword research: building a keyword list for Google Ads and SEO](/en/blog/keyword-research/)
- [Google Ads Quality Score: what 1–10 means for your CPC](/en/blog/google-ads-quality-score/)
