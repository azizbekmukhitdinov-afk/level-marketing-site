---
title: Advantage+ sales campaigns: requirements and customer share
description: Advantage+ sales campaigns (formerly Advantage+ shopping): the three automation levers, signal requirements, spend on existing customers and when to use them.
date: 2026-12-01
slug: advantage-plus-sales-campaigns
type: article
tags: Meta Ads, Advantage+, sales campaigns, ecommerce
key: advantage-plus-sotuv
rubric: target
---

Pick the Sales objective in Meta Ads Manager today and the campaign opens, almost by default, as an **Advantage+ sales campaign**. The old Advantage+ shopping campaigns have been moved to this format, and some legacy settings, including the existing customer budget cap, are not available in new campaigns. This guide covers how the campaign is built, what signal it needs, how to check how much budget goes to people who already bought, and which businesses should not use it.

## What an Advantage+ sales campaign is

In 2025 Meta simplified campaign creation: instead of a separate "shopping" flow for sales, apps and leads, there is now one path. A campaign counts as Advantage+ when three levers are on, as spelled out in [Meta's developer documentation](https://developers.facebook.com/documentation/ads-commerce/marketing-api/advantage-campaigns):

| Lever | Requirement | What you still control |
|---|---|---|
| Budget | Campaign-level budget (Advantage campaign budget) | Daily or lifetime amount, bid strategy |
| Audience | Advantage+ audience, or geography only | Locations, suggestions, exclusions |
| Placements | No placement restrictions | Only account-level exclusions |

Switch off any one of them and the campaign becomes a regular manual sales campaign. That is not a mistake, just a different mode. What matters is knowing which one you chose.

More on the audience part: [Advantage+ audience: when broad targeting works and when not](/en/blog/advantage-plus-audience/). On placements: [Meta ad placements](/en/blog/meta-ad-placements/).

## Where the existing customer budget cap went

Legacy Advantage+ shopping campaigns had an "existing customer budget cap": for example, no more than 20% of spend on people who had already bought. According to Meta's documentation, this setting is **not available for new Advantage+ campaigns**, and legacy campaigns that use it will be paused with API version v26.0.

Instead, Meta recommends **two ad sets** in one campaign:

- the first includes your existing customer audience (with no expansion);
- the second excludes that same audience;
- the budget sits at campaign level, and creatives are identical in both ad sets.

That way results for "new" and "returning" customers show separately. On top of that, you can define audience segments (engaged audience and existing customers) in your ad account settings and break reports down by audience segment. This is reporting, not a control, but it shows where the money goes. Menu names and availability change, so check your own account.

Why it matters: ads to existing customers are cheap and produce a "pretty" ROAS, because many of those people would have come back anyway. If half the budget goes to them, the reported ROAS is high while real growth is small. How to test that: [Incrementality and lift tests: would the sale happen anyway?](/en/blog/incrementality-lift-test/)

## Requirements: check before you launch

An Advantage+ sales campaign gives the system nearly full freedom, and the system only learns from the signal you send. So before launch, check:

| Requirement | Why | How to check |
|---|---|---|
| Pixel and Conversions API | Without the Purchase event the system finds the wrong people | Event quality and duplicates in Events Manager |
| Value and currency in Purchase | For ROAS and value optimisation | Make a test purchase and inspect parameters |
| Enough conversions | To exit the learning phase | Meta's learning-phase guideline is about 50 optimisation events per week |
| Existing customer list | For segments and the two ad sets | Custom Audience from your CRM with phones and emails |
| At least 4–6 different creatives | The system shows different messages to different people | Different formats, ideas and opening seconds |

Pixel setup: [Meta Pixel and Conversions API: 2026 setup guide and changes](/en/blog/meta-pixel-and-conversions-api/).

In Uzbekistan many sales close not on a website but in Telegram, Instagram Direct or over the phone. If your site has no real cart and checkout, there are almost no Purchase events. The sales campaign then optimises for extra visits rather than sales, and the budget burns. Solve measurement first: send CRM sales back to Meta, or work with a leads campaign.

## When to use it and when not

Decision table:

| Situation | Recommendation |
|---|---|
| Online store, on-site payment, 100+ purchases a month | Advantage+ sales as the main campaign |
| Online store, 20–50 purchases a month | Advantage+ sales, but test optimising for Add to cart or Initiate checkout |
| Catalogue of 50+ products | Advantage+ sales plus catalog ads |
| Sales close only in chat or by phone | Leads or messages campaign; send sales back via CRM |
| New product, no signal yet | Manual test first, then Advantage+ |
| One expensive service (clinic, real estate) | Advantage+ leads fits better |

The equivalent format for enquiries: [Advantage+ leads campaigns](/en/blog/advantage-plus-leads-campaigns/).

## Worked example: ROAS versus real growth

Illustrative example. A clothing online store spends 30 million soums a month on ads. Ads Manager reports 150 million soums of revenue for the Advantage+ sales campaign: ROAS = 150 / 30 = 5.0.

We open the breakdown by audience segment:

| Segment | Spend | Attributed revenue | ROAS |
|---|---|---|---|
| Existing customers | 12 mln | 84 mln | 7.0 |
| Engaged audience | 6 mln | 30 mln | 5.0 |
| New audience | 12 mln | 36 mln | 3.0 |
| Total | 30 mln | 150 mln | 5.0 |

40% of the budget went to people who had already bought. Some of them would have come back without ads. If we assume that, say, half of this segment's purchases would have happened anyway (an assumption you must test), the real incremental revenue is 42 + 30 + 36 = 108 mln, and the real ROAS is about 3.6.

Decision: move to the two-ad-set structure. Watch that the existing customer ad set takes, for example, around 15% of spend, and give the new audience ad set the new collection and a first-purchase offer. After two weeks, compare the number of new customers and the cost per new customer (CAC). If account ROAS drops from 5.0 to 4.2 while new customers per month grow by 40%, that is the better result for the business.

On ROAS versus ROMI: [What is ROAS: return on ad spend and how it differs from ROMI](/en/blog/what-is-roas/).

## Common mistakes

- **Treating Advantage+ as set-and-forget.** Creatives need refreshing every 2–3 weeks, or frequency rises and results fall.
- **Changing budget sharply.** Doubling it every day restarts learning. Raise it step by step.
- **Running many Advantage+ campaigns at once.** They compete for the same people. With small and medium budgets, one main campaign is enough.
- **Ignoring the attribution window.** 7-day click and 1-day view results are not the same; reconcile the report with your CRM.
- **Looking only at account ROAS.** Without a separate existing customer segment, you overestimate growth.

## The first 14 days: what to watch

After launching an Advantage+ campaign, avoid frequent edits in the first two weeks, but check these numbers every 2–3 days:

| Days | What to look at | When to step in |
|---|---|---|
| 1–3 | Is the budget spending, are Purchase events arriving | No events: check the Pixel and CAPI |
| 4–7 | Which creative takes the spend, CTR and add-to-carts | Replace a creative that gets no spend with a new one |
| 8–14 | Cost per purchase, spend by segment, frequency | Existing customer share above 30%: move to the two-ad-set structure |

The main rule: one change, then 3–4 days of observation. If you change budget, creatives and audience on the same day, you cannot tell what moved the result. Make decisions on real orders in your CRM, not on Ads Manager alone.

## Questions and answers

### Can't I restrict the audience at all in an Advantage+ sales campaign?

You can set geography (for example, Tashkent only), and exclusions work. Age, gender and interests are mostly treated as suggestions. If you need hard restrictions, the campaign becomes a regular sales campaign.

### Does it work on a small budget?

Yes, but with a weak signal the system learns slowly. If you get fewer than 10–15 purchases a week, try optimising for an earlier event (Add to cart) and verify ROAS against your CRM.

### I have a legacy Advantage+ shopping campaign. What now?

Meta recommends migrating legacy campaigns to the new format. Campaigns that used the existing customer cap need to be duplicated in Ads Manager and rebuilt in the new structure. Check Meta's documentation for current deadlines.

### Can I run it without a catalogue?

Yes. A catalogue helps when you have many products and need dynamic display. A store with a few products can work with ordinary video and image creatives.

## Conclusion

Advantage+ sales campaigns are a strong tool for online retail, but only with a clean Purchase signal and varied creatives. Control the share of spend on existing customers with two ad sets and segment reporting, and judge ROAS together with the number of new customers. If you want to know whether Advantage+ is set up correctly in your account, request a free audit from Level Marketing: we will review your signal, structure and budget split.

## More on this topic

- [Advantage+ audience: when broad targeting works and when not](/en/blog/advantage-plus-audience/)
- [Meta Pixel and Conversions API: 2026 setup guide and changes](/en/blog/meta-pixel-and-conversions-api/)
- [What is ROAS: return on ad spend and how it differs from ROMI](/en/blog/what-is-roas/)
