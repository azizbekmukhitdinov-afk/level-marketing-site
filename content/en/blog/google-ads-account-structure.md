---
title: Google Ads account structure: campaigns and ad groups
description: Google Ads account structure: how many campaigns and ad groups a small budget needs, splitting by service and city, a naming system, and when to consolidate.
date: 2026-12-01
slug: google-ads-account-structure
type: article
tags: Google Ads, account structure, search ads, campaigns
key: google-ads-akkaunt-tuzilmasi
rubric: target
---

In Google Ads, results often depend less on the ad copy than on how the account is split. Spread the same budget across ten tiny campaigns and the algorithm has nothing to learn from; put everything into one campaign and you cannot see which service actually makes money. This guide covers how to structure an account on a small or mid-size budget, when to split and when to consolidate. The step-by-step launch of a first campaign is covered separately in [how to set up Google Ads](/en/blog/how-to-set-up-google-ads/).

## Three levels: what is set where

A Google Ads account is a hierarchy: account → campaign → ad group → keywords and ads. Each level has its own settings, and structure really answers one question: "which setting needs to differ, and where?"

| Level | What you set here | What it means in practice |
|---|---|---|
| Account | billing, currency, time zone, conversion actions, shared negative lists | set once, set correctly |
| Campaign | budget, bid strategy, location, language, schedule, networks | different budget or location means a separate campaign |
| Ad group | keywords, ads, some assets | different user intent means a separate ad group |
| Keywords and ads | queries and copy | must fit the ad group's theme |

Google's limits are generous: up to 10,000 campaigns per account and up to 20,000 ad groups per campaign ([Google Ads account limits](https://support.google.com/google-ads/answer/6372658)). So the problem is never running out of room. The problem is fragmentation.

## The core rule: small budget, few campaigns

Every campaign lives with its own budget and its own statistics. Automated bidding (Maximize conversions, Target CPA) learns from the conversions inside each campaign. Split the budget and you split the conversions too.

**Illustrative example.** A monthly budget of 6 million soums and an average cost per click of 2,500 soums buy about 2,400 clicks. At a 5% site conversion rate that is 120 leads a month.

- One campaign: 120 conversions. The strategy learns steadily and you can draw conclusions.
- Six campaigns: about 20 each on average, 5 to 8 in some. Each sits in learning and results swing at random.

Use the table below as a practical guide (it is not a Google rule; it is a working rule of thumb from our own practice):

| Monthly search budget | Campaigns | How to split |
|---|---|---|
| up to 5 million soums | 1–2 | one main service; brand queries can be separate |
| 5–20 million soums | 2–4 | services with different margins and demand separated |
| over 20 million soums | 4 or more | by service, region, brand vs non-brand |

The target is simple: each campaign should get at least a few dozen conversions a month. If your estimate comes out under 10 to 15, think about merging.

## When you need a separate campaign

One question is enough before opening a new campaign: **does a campaign-level setting differ here?**

- **The budget needs its own control.** Dental implants are expensive and profitable; teeth cleaning is cheap. In one campaign the cheap, high-volume service eats the budget.
- **The location differs.** You have a branch in Tashkent but serve the regions only by delivery, so bids and copy differ too.
- **The schedule differs.** An urgent service (towing, plumbing) runs at night; a consultation only during business hours.
- **The goal or bid strategy differs.** Brand queries (your company name) are cheap and convert well. Leave them inside a general campaign and the CPA looks great while hiding the real picture.

If the only difference is the words, it is an ad group question, not a campaign question.

## Ad groups: one intent, one group

An ad group is a set of people searching with the same question. One ad and one landing page fit them all. For a dental clinic, for example:

- "Implant" group: implant price, dental implant Tashkent, getting an implant;
- "Braces" group: getting braces, braces price;
- "Kids dentist" group: children's dentist, pediatric dentistry.

In Uzbekistan the same groups are built twice, for Uzbek and for Russian queries, each with ads in that language.

The "single keyword ad group" (SKAG) approach used to be popular. Today Google matches close variants (plurals, misspellings, synonyms) across all match types, so that level of splitting adds management work without benefit. Match types are explained in [keyword match types](/en/blog/keyword-match-types/).

A practical test: 5 to 20 keywords on one theme and 1 or 2 responsive search ads per group. If the headline does not fit half of the keywords, split the group in two. The cleaner the group, the closer the ad matches the query, which helps your [Quality Score](/en/blog/google-ads-quality-score/).

## Splitting by service, city and language

In Uzbekistan the same three questions come up almost every time: services, regions and languages.

| Situation | Recommended split |
|---|---|
| 1 city, 3–5 services, small budget | 1 campaign, one ad group per service |
| 1 city, very different service margins | the high-margin service gets its own campaign |
| Tashkent + regions, same offer | 1 campaign, location bid adjustments |
| Tashkent + regions, different offer and price | separate campaigns by region |
| Uzbek and Russian queries | one campaign, separate ad groups by language |

Language has a subtlety: Google determines a user's language from their settings and other signals, while you choose the query language through your keywords. That is why "Russian queries" and "Uzbek queries" usually become separate ad groups, each with ads in its own language. For Uzbek queries in Latin and Cyrillic script, see [Uzbek search](/en/blog/uzbek-search-latin-cyrillic/).

## A naming system

In three months nobody will remember what "Campaign 4" and "New ad group 2" mean. Agree on a naming rule up front and make everyone follow it.

| Element | Template | Example |
|---|---|---|
| Campaign | Type_Service_Geo_Language_Strategy | S_Implant_TSH_UZRU_tCPA |
| Ad group | Service_intent_language | Implant_price_RU |
| Ad | Offer_date | Free-consultation_2612 |

Here S is Search, TSH is Tashkent and tCPA is Target CPA. Keep the list of abbreviations in one file. Good names make reports faster to filter and make it easier to hand the account to another specialist.

## When to consolidate

A structure is not built once and left forever. If you see any of these signs, consider merging:

- campaigns get fewer than 10 to 15 conversions a month and the strategy never leaves learning;
- one campaign is "limited by budget" while its neighbour cannot spend its own, which shows clearly in the [impression share](/en/blog/google-ads-impression-share/) report;
- the same keyword sits in several campaigns and they "compete";
- reviewing reports takes over 30 minutes and still produces no decision.

On duplicates: Google prioritises an exact match keyword that is identical to the search term; otherwise it picks the most relevant ad group with the higher Ad Rank ([ad group prioritization rules](https://support.google.com/google-ads/answer/2756257)). So duplicates do not bid against each other, but they split the statistics and make it unpredictable which ad shows.

How to consolidate:

1. Pick the campaign that stays, the one with the longest conversion history.
2. Move working keywords and ads from the other campaigns into it as new ad groups.
3. Do not delete old campaigns; pause them so the history is kept.
4. Make no big changes for the first 2 weeks while the strategy relearns.

## Illustrative example: a furniture maker

Illustrative example. A maker of kitchens and wardrobes with a 9 million soum monthly budget. Starting point: 9 campaigns (3 services × 3 regions), each around 33,000 soums a day. 72 leads a month in total, but half the campaigns have fewer than 5 conversions; CPA is 125,000 soums.

After the rebuild:

| Campaign | Budget/month | Ad groups |
|---|---|---|
| S_Kitchens_TSH_UZRU | 5 million | kitchens, kitchen prices, corner kitchens (uz/ru) |
| S_Wardrobes_TSH_UZRU | 3 million | sliding wardrobes, walk-in closets, kids' wardrobes |
| S_Brand | 1 million | company name |

The regions moved from separate campaigns to location adjustments because few leads came from them. In this illustrative calculation, if concentrating conversions in three campaigns lets the strategy stabilise within a month and CPA drops from 125,000 to 100,000 soums, the same budget yields 90 leads. That is not a promise; it is the mechanism: more data, more accurate automation. Check the result not only by [cost per lead](/en/blog/cost-per-lead-cpl-how-to-lower/) but also by sales in your CRM.

## Common mistakes

- **A campaign for every service**, even on a 3 million budget. None of them ever learns.
- **Everything in one ad group.** A "Furniture" group with kitchens, wardrobes and sofas has an ad that fits none of them.
- **Brand and non-brand mixed.** Brand queries pull the overall CPA down and hide a weak campaign.
- **Typing negatives into each campaign by hand.** Use shared lists, see [negative keyword lists](/en/blog/negative-keyword-lists/).
- **Rebuilding the structure every week.** Every big change forces the strategy to learn again.

## Questions and answers

### How many campaigns are right for a small business?

On a budget up to 5 million soums a month, 1 or 2 search campaigns are usually enough: the main service and, if needed, brand. Separate services with ad groups.

### Do I need a separate campaign for each city?

Only if the offer, price or budget differs by city. Otherwise one campaign with location bid adjustments is enough.

### How many keywords should an ad group have?

There is no fixed number. In practice 5 to 20 keywords with one intent work well. What matters is that one ad fits all of them.

### Is it better to delete an old campaign and start a new one?

Usually not. Rebuilding a campaign with history is faster than training a new one from zero. Pause old campaigns instead of deleting them.

## Conclusion

Good structure is simple: split campaigns only when budget, location, schedule or bid strategy differ, and split ad groups by user intent. On a small budget, fewer campaigns mean more data and steadier results. If you want to check how your account is split, book a free audit with Level Marketing: we will review the structure, keywords and conversion setup and tell you what is worth merging.

## More on this topic

- [How to set up Google Ads: a step-by-step search campaign](/en/blog/how-to-set-up-google-ads/)
- [Keyword match types: broad, phrase and exact explained](/en/blog/keyword-match-types/)
- [Negative keyword lists: block wasted searches in Google Ads](/en/blog/negative-keyword-lists/)
