---
title: Yandex Direct Unified Performance Campaign: setup and choices
description: What the Yandex Direct Unified Performance Campaign combines, how it is built, which ads and strategies it uses, and when to split search and network.
date: 2026-12-01
slug: yandex-direct-unified-performance-campaign
type: article
tags: Yandex Direct, contextual advertising, performance campaign, search ads
key: yandex-direkt-epk
rubric: target
---

In Yandex Direct, the Unified Performance Campaign (in Russian "Edinaya performans-kampaniya", usually shortened to EPK) is the campaign type built to do several jobs at once: search ads, network banners, Maps and product ads from a feed. For a business in Uzbekistan that advertises to Russian-language searchers, it is a central campaign type in the expert interface, and also the easiest way to spend a budget on the wrong placement without noticing. This guide explains what the campaign combines, how it is structured, and how to decide between one combined campaign and separate search and network campaigns. If you are still deciding whether Yandex is worth it at all, read [Yandex Direct in Uzbekistan](/en/blog/yandex-direct-in-uzbekistan/) first.

## What the Unified Performance Campaign combines

According to [Yandex Direct Help](https://yandex.com/support/direct/ru/unified-performance-campaign/about), the campaign is a tool for advertising on Yandex Search, Maps and the Yandex Advertising Network (YAN — partner sites and apps), solving performance tasks inside one campaign. Ads can show on desktop, tablet and mobile.

What makes it different from the older one-placement approach is that the same campaign can hold different kinds of ads and different targeting types, and the system decides where to show each impression. You can still narrow placements: the help page says the campaign can run on Search only or on the Advertising Network only, and placements can also be limited to specific sites.

## Structure: campaign, group, ad

The campaign has three levels, and knowing which setting lives where saves a lot of confusion:

| Level | What you set there |
|---|---|
| Campaign | Placements (Search, network, Maps, specific sites), bidding strategy, dates, schedule, settings common to all groups |
| Group | Targeting: geography, keyword phrases, autotargeting, thematic keywords, interests and habits, audience segments, content type of sites |
| Ad | Type, headlines, texts, images, video, sitelinks, callouts, contact details; for product ads, the feed and filters |

Two practical consequences. First, geography is set per group, so a campaign for Tashkent and a campaign for the regions can be one campaign with two groups — but see the budget note below. Second, the help page states that the budget cannot be split between groups. If one group eats the money, the only fix is moving it to its own campaign.

## Ad types inside the campaign

The help page lists four ad types:

- **Combinatorial ad.** You give the system several headlines, texts, images and videos, and it assembles many variants. Per the [ad creation page](https://yandex.com/support/direct/ru/unified-performance-campaign/create-comb-ad), you can add up to 7 headlines and up to 3 texts, up to 5 images (plus an optional carousel of 2 to 10 images) and up to 6 videos. These can show on Search, in the network, in the product gallery and on Maps.
- **Product ad.** Built automatically from a feed or from your site's pages, for products, services or catalogues.
- **Graphic ad.** A ready image. The help page states it is shown only in networks.
- **Neuro-ad** (beta at the time of writing). Generated from information on your site.

For a service business without a product catalogue, the combinatorial ad is the workhorse. Write headlines the way people search: "Kitchen to order Tashkent", "Kitchen from 15 days", "Free measuring". Use the full set of headlines and texts so the system has something to combine; one headline repeated in three forms gives it nothing to test.

## Targeting and negatives

Keyword phrases and autotargeting are the search side; interests, audience segments and offer retargeting work mainly in the network. Two details from the help page are easy to miss:

- **Negative phrases apply to both Search and the network.** A negative added because of a bad search query also limits network impressions.
- **In the network, all targeting types except geography work with OR logic.** Adding interests to a group with keywords does not narrow the audience; it widens it.

Build keyword groups the same way as for Google — by service and intent — using your [keyword research](/en/blog/keyword-research/) list. In Uzbekistan most Yandex search demand is in Russian, so write phrases and ads in Russian and keep Uzbek-language groups only where your data shows real volume.

## Strategies

The help page lists these strategies for the campaign:

| Strategy | When it fits |
|---|---|
| Maximum clicks | Start of a new account, no conversion data yet |
| Maximum clicks with manual bids | Search-only campaign where you want bid control |
| Maximum conversions | Goals in Yandex Metrica are set and receive regular conversions |
| Maximum profit | Revenue data is passed to Yandex and you optimise for profit |
| Portfolio strategy | Several such campaigns share one strategy |

Conversion strategies depend on clean goals in [Yandex Metrica](/en/blog/how-to-set-up-yandex-metrica/): a form submit, a call click, a Telegram click. If the main goal is a page view, the strategy will buy page views. Check the current requirements for each strategy (minimum conversions, payment options) in Direct Help before switching, because they change.

## One combined campaign or separate search and network

This is the main decision. Search ads catch people who are already looking; network banners reach people who are not. Their costs and lead quality usually differ a lot, and a combined campaign mixes them in one budget.

| Situation | Recommended setup |
|---|---|
| Small budget, no conversion history | Separate: search-only campaign first, network later |
| Lead business where search leads close much better | Separate, so the network cannot take the budget |
| Store with a feed, enough conversions in Metrica | Combined campaign with product ads and a conversion strategy |
| You need a clear report per placement for the owner | Separate campaigns, or at least a placement breakdown every week |
| Testing whether Yandex works at all in your niche | Search-only, 4–6 weeks, then decide |

Yandex's own help recommends moving traffic gradually: start with one product category or one region, and widen only after positive results. That is sound advice for any account.

## Worked example: one campaign vs two

Illustrative example. A kitchen furniture workshop in Tashkent spends 9,000,000 so‘m a month on Yandex in one combined campaign with keywords and autotargeting. After a month, the placement breakdown shows:

| Placement | Spend, so‘m | Leads | Cost per lead, so‘m | Leads that booked a measuring |
|---|---|---|---|---|
| Search | 3,600,000 | 30 | 120,000 | 12 |
| Network | 5,400,000 | 45 | 120,000 | 4 |
| Total | 9,000,000 | 75 | 120,000 | 16 |

By cost per lead the two placements look identical. By the CRM they are not: a measuring from search costs 3,600,000 / 12 = 300,000 so‘m, from the network 5,400,000 / 4 = 1,350,000 so‘m. The decision: split into a search-only campaign with 7,000,000 so‘m and a network campaign with 2,000,000 so‘m aimed at retargeting site visitors. If search keeps a similar cost per measuring, it gives about 7,000,000 / 300,000 ≈ 23 measurings, plus whatever retargeting adds, instead of 16. The lesson is not "the network is bad" — it is that only a CRM check shows which placement pays. Mark every campaign with [UTM tags](/en/blog/utm-tags/) so that leads in the CRM carry the placement.

## Launch checklist

- Metrica counter installed, goals for form, call and messenger clicks working.
- Placement decision made: search-only, network-only or combined — written down with the reason.
- Groups split by service and, if needed, by city; geography checked per group.
- Combinatorial ads with the full set of headlines and texts, in the language of the search.
- Sitelinks, callouts and contact details filled in; your Yandex Maps card up to date — see [Yandex Maps promotion](/en/blog/yandex-maps-promotion/).
- Starter negative phrases added (they also work in the network).
- Strategy chosen by data stage; weekly budget realistic for your niche.
- Weekly: search query report, placement breakdown, CRM check.

## Questions and answers

### Is the Unified Performance Campaign only for online stores?

No. Product ads need a feed or site catalogue, but combinatorial ads with keywords work for any service business.

### Can I run it only on Search?

Yes. The help page says you can choose Search only or the network only. For a first test in a lead business, search-only is the safer start.

### Why do my negatives reduce network impressions?

In this campaign type negative phrases apply to both Search and the network. If you need different negatives, use separate campaigns.

### How many headlines should I write?

Use what the system allows — up to 7 headlines and 3 texts for a combinatorial ad — and make them genuinely different: offer, price, timing, location, guarantee.

## Conclusion

The Unified Performance Campaign is convenient because one campaign covers Search, the network and Maps, and risky for the same reason. Start search-only or split placements, give the system clean Metrica goals and full ad sets, and judge placements by CRM results, not by cost per lead. Level Marketing's free audit includes a review of your Yandex Direct structure and goals.

## More on this topic

- [Yandex Direct in Uzbekistan: when it helps and how to start](/en/blog/yandex-direct-in-uzbekistan/)
- [How to set up Yandex Metrica: counter, goals and Webvisor](/en/blog/how-to-set-up-yandex-metrica/)
- [Search ads in Tashkent: when you need Google and Yandex](/en/blog/search-ads-tashkent/)
