---
title: Keyword match types: broad, phrase and exact explained
description: How Google Ads keyword match types work today: broad, phrase and exact match, close variants, and which match type fits your budget and bid strategy.
date: 2026-12-01
slug: keyword-match-types
type: article
tags: Google Ads, keywords, match types, search ads
key: kalit-soz-moslik-turlari
rubric: target
---

A keyword is a signal to Google: "show me for searches like this". The match type decides how broadly that signal is read. The same keyword, "air conditioner repair", brings only hot leads in one account and burns budget on "buy an air conditioner" in another. The difference is the match type and the bid strategy paired with it. For how to collect keywords in the first place, read [keyword research](/en/blog/keyword-research/).

## The three match types at a glance

Google Ads has three match types today: broad, phrase and exact. Their syntax and reach are described in Google's help centre ([about keyword matching options](https://support.google.com/google-ads/answer/7478529)).

| Match type | Syntax | Shows on searches that | Reach |
|---|---|---|---|
| Broad | air conditioner repair | relate to the keyword, even without its words | largest |
| Phrase | "air conditioner repair" | include the keyword's meaning, stated or implied | medium |
| Exact | [air conditioner repair] | have the same meaning or intent | smallest |

One important detail: a broader type captures all queries of the narrower types and adds more. Broad match sees everything phrase and exact see.

**Illustrative example**: which searches the keyword "air conditioner repair" might show on. Google always makes the final call, so check your search terms report. In Uzbekistan the same logic applies to Uzbek queries such as "konditsioner ta'miri" and to Russian ones.

| Search | Exact | Phrase | Broad |
|---|---|---|---|
| air conditioner repair | yes | yes | yes |
| repair air conditioner | yes | yes | yes |
| air conditioner repair Yunusabad price | no | yes | yes |
| call an AC technician | no | maybe | yes |
| air conditioner cleaning | no | no | maybe |
| buy an air conditioner | no | no | maybe |

The last two rows are the main risk of broad match: the search is related, but it is not your service.

## Close variants: exact match is not "exact"

Many people still think exact match only fires on the exact words. That changed long ago. Google counts these as close variants ([close variants](https://support.google.com/google-ads/answer/9342105)):

- misspellings, singular and plural forms, stemming, abbreviations;
- reordered words that keep the meaning;
- added or removed function words (prepositions, conjunctions);
- implied words;
- synonyms and paraphrases with the same intent.

Google says all match types are eligible for close variants and there is no way to opt out. For Uzbek, suffixed forms ("ta'miri", "ta'mirlash") are often treated as the same meaning. But there is no guarantee Google links Latin and Cyrillic spellings, so it is safer to add your main keywords in both scripts and check the report. More in [Uzbek search](/en/blog/uzbek-search-latin-cyrillic/).

## Broad match today

Broad match is the default. It looks beyond the query itself at other signals: the user's previous searches, the other keywords in the ad group, the landing page content. That is why it finds searches "near the need" that you never thought of.

Google strongly recommends pairing broad match with Smart Bidding: the algorithm lowers or raises the bid for each query based on its likelihood to convert. Broad match with manual CPC is a car without brakes: you pay the same price for every related but useless search.

Broad match makes sense when:

- conversion tracking works and has been checked against sales in your CRM;
- the campaign gets at least a few dozen conversions a month;
- someone reviews search terms and adds negatives every week.

There is also a campaign-level "broad match" setting. When it is on, every keyword in the campaign behaves as broad. If someone switched it on without noticing, your "exact" keywords run broad too, so check the settings ([broad match keywords setting](https://support.google.com/google-ads/answer/13389795)).

## Phrase match

Phrase match requires the search to include the keyword's meaning, with other words allowed before or after. "air conditioner repair" in phrase match shows for "air conditioner repair Chilanzar" or "home visit air conditioner repair". If word order changes the meaning, it does not show.

For small and mid-size budgets phrase match is often the most balanced start: enough reach, control kept. But words like "free", "jobs" and "course" will still come through, and you need [negative keyword lists](/en/blog/negative-keyword-lists/) for them.

## Exact match

Exact match is the narrowest type: the search must share the keyword's meaning or intent. It gives the most control and the fewest impressions. It works well for:

- your most profitable, highest-converting searches ("implant price Tashkent");
- brand searches;
- niches with small demand, a small budget and expensive clicks.

One useful fact on prioritisation: if a search is identical to an exact match keyword in your account, Google prioritises that keyword over the others ([prioritization rules](https://support.google.com/google-ads/answer/2756257)). Add your most important search in exact match and you control which ad and which landing page appear.

## Which match type for which budget and strategy

Do not pick a match type on its own; pick it together with your bid strategy and data volume. The table is a practical guide, not a Google rule:

| Situation | Bid strategy | Match types |
|---|---|---|
| New account, no conversions yet | manual CPC or Maximize clicks | exact + phrase |
| 15–30 conversions a month | Maximize conversions | phrase + exact, broad in a test ad group |
| 30+ conversions a month, checked against CRM | Target CPA or Maximize conversions | broad + exact, phrase as needed |
| Small niche, very little demand | any | phrase or broad, otherwise no impressions |

The last row is often forgotten: a narrow B2B service in Tashkent may have only a few dozen exact-match searches a month. Narrow match types then strangle the campaign and the budget does not spend.

## Illustrative example: three match types, one budget

Illustrative example. An air conditioner repair service with a 4.5 million soum monthly budget.

| Metric | Exact | Phrase | Broad (manual CPC) |
|---|---|---|---|
| Cost per click | 3,000 soums | 2,500 soums | 1,800 soums |
| Clicks | 1,500 | 1,800 | 2,500 |
| Share of irrelevant searches | 5% | 20% | 45% |
| Site conversion rate (of relevant clicks) | 8% | 8% | 8% |
| Leads | 114 | 115 | 110 |
| Cost per lead | 39,500 soums | 39,100 soums | 40,900 soums |

The numbers are illustrative, but the logic is clear: broad match buys cheaper clicks and irrelevant searches eat the difference. Broad only pulls ahead when Smart Bidding and weekly negatives push the junk share down. Exact delivers the same result on lower volume and cannot grow when demand runs out. That is why a combination usually works: key searches in exact, the rest in phrase or broad.

Do not compare on one week of data; you need enough clicks and leads to conclude anything ([sample size for tests](/en/blog/sample-size-for-tests/)).

## Common mistakes

- **Launching everything in broad match with manual CPC.** The algorithm has no direction and the budget goes to related but useless searches.
- **Everything in exact match in a small niche.** No impressions, followed by "the budget isn't spending".
- **One keyword in three match types in one ad group.** Statistics split for no gain; if needed, put match types in different ad groups.
- **Never looking at search terms.** A match type is a guess; only the search terms report shows the truth.
- **Not checking the campaign-level broad match setting.**

How to split campaigns and ad groups is covered in [Google Ads account structure](/en/blog/google-ads-account-structure/).

## Questions and answers

### Is broad match dangerous?

Without conversion tracking and with manual bids, yes. With Smart Bidding, correct conversions and regular negatives, it can find extra demand.

### Does broad match modifier (+keyword) still work?

No. Google retired it and phrase match now does its job. Such keywords left in old accounts behave like phrase match.

### Which match type is best for a small budget?

Usually a mix of phrase and exact. If demand is very low you will need phrase or broad as well, or the ads simply won't show.

### Can Uzbek and Russian searches share one ad group?

Technically yes, but the ad copy will be in one language. Splitting languages into separate ad groups is better, as also recommended in [how to set up Google Ads](/en/blog/how-to-set-up-google-ads/).

## Conclusion

A match type is not syntax; it is a decision about how much control you hand to the algorithm. Little data: phrase and exact. Plenty of verified conversions: broad with Smart Bidding. Either way, search terms and negatives remain weekly work. If you want to know which searches your campaign is paying for, book a free audit with Level Marketing.

## More on this topic

- [Google Ads account structure: campaigns and ad groups](/en/blog/google-ads-account-structure/)
- [Negative keyword lists: block wasted searches in Google Ads](/en/blog/negative-keyword-lists/)
- [Keyword research: building a keyword list for Google Ads and SEO](/en/blog/keyword-research/)
