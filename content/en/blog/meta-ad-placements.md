---
title: Meta ad placements: Advantage+ placements or manual choice
description: Meta ad placements: Feeds, Stories, Reels, Threads and Audience Network, the 2026 changes, creative for each placement, and when a placement is worth excluding.
date: 2026-12-01
slug: meta-ad-placements
type: article
tags: Meta Ads, placements, Advantage+, Reels ads
key: meta-reklama-joylashuvlari
rubric: target
---

A single Meta ad can appear in more than ten places: the Instagram feed, Stories, Reels, Facebook Marketplace, Threads, partner apps. These are **placements**, and each has its own price, its own audience behaviour and its own creative needs. In 2026 Meta removed manual placement selection for most campaign objectives. This guide covers where control has moved, how to adapt creative, and when excluding a placement actually makes sense.

## Placement groups

Ads Manager groups placements together. The exact list depends on the objective and the account, but the main groups are:

| Group | Examples | Creative format | The person's state |
|---|---|---|---|
| Feeds | Facebook and Instagram feeds, Threads feed, Marketplace | 4:5 or 1:1 | Scrolling, may read text |
| Stories and Reels | Instagram and Facebook Stories, Reels | 9:16, full screen | Swipes fast, sound often on |
| In-stream and video | Ads inside Facebook videos | 16:9 or 1:1 | Watching content, not expecting an ad |
| Search | Facebook search results | Feed creative | Looking for something |
| Messages | Messenger | Image and text | In a conversation |
| Apps and sites | Audience Network | Various sizes | In another app, often a game |

A note on Threads: according to [Meta's developer blog](https://developers.facebook.com/blog/post/2025/05/19/introducing-ads-in-threads/), the Threads feed is a placement in the Feeds group, selecting it requires the Instagram feed to be selected too, and standalone Threads-only campaigns are not supported.

## Advantage+ placements versus manual

With **Advantage+ placements**, the system spreads the budget across all available placements itself: more money goes wherever results are cheaper. With **manual placements**, you choose where ads run.

From autumn 2026 Meta changed the rules. According to the [Meta Business Help Center page "What's new in placement settings"](https://www.facebook.com/business/help/1546753450586085/) and trade coverage:

| Campaign objective | Manual selection at ad set level |
|---|---|
| Awareness | Still available for now |
| Traffic | Still available for now |
| Engagement | No, Advantage+ only |
| Leads | No, Advantage+ only |
| App promotion | No, Advantage+ only |
| Sales | No, Advantage+ only |

The change is rolling out gradually, so your account may still show the old interface. Instead of manual selection, Meta offers three tools:

- **Account-level exclusions.** In ad account settings you can switch off certain placements (for example Audience Network, Marketplace, the right column) for the whole account; in the updated version this can also be set per objective. It affects every campaign in the account.
- **Placement value rules.** Instead of switching a placement off, you value its conversions lower or higher, so the system bids less or more there.
- **Placement asset customisation.** Upload several images and videos into one ad and give each placement its own file.

The overall logic of Advantage+ campaigns: [Advantage+ leads campaigns](/en/blog/advantage-plus-leads-campaigns/) and [Advantage+ sales campaigns](/en/blog/advantage-plus-sales-campaigns/).

## Creative for each placement

Once placements belong to the system, the biggest risk is badly cropped creative. A 4:5 video shows up in Reels with empty bars above and below, or the system crops it automatically and cuts off part of the text. Practical rules:

| Placement | File | What to watch |
|---|---|---|
| Reels and Stories | 9:16 video | Keep text and logo away from the edges: the profile name sits on top, the button and caption at the bottom |
| Feeds | 4:5 video or image | The first frame must make sense without sound |
| In-stream | 16:9 or 1:1 | Brand and offer in the first seconds |
| Audience Network | Image, simple text | No small text, a big offer |

In Ads Manager, placement asset customisation lets you give each placement its own file, text and link. According to Meta, an ad will not deliver in a placement that has no suitable asset, so provide at least one file per group. More on sizes: [Ad video sizes: where to use 9:16, 4:5, 1:1 and 16:9](/en/blog/ad-video-sizes/). Opening seconds for Reels: [10 Reels hooks: how to hold attention in the first 3 seconds](/en/blog/reels-hooks/).

## Traffic and awareness: when manual selection still helps

Traffic and awareness campaigns still offer manual selection for now, and in some cases it genuinely helps:

| Task | Logic of manual selection |
|---|---|
| Show a new Reel to a broad audience | Reels and Stories only: the creative was made for that format |
| Quality traffic to the website | Without Audience Network: fewer accidental clicks |
| Test a single placement | For example, Threads feed plus Instagram feed in a separate ad set |
| Announce a local promotion | Feeds and Stories for a short period |

The rule is the same, though: narrow placements mean a higher CPM. Before narrowing, compare Advantage+ and a manual variant on the same creative for 1–2 weeks, and look beyond cost per click at what visitors do on the site next.

## When to exclude a placement

Excluding is the last resort. First open the breakdown by placement and compare it with CRM data. Decision rules:

- **Low lead quality tied to a placement.** If the share of qualified leads from one placement in your CRM is half that of the others, and this repeats for 2–3 weeks, first lower its value with a value rule; if that doesn't help, exclude it at account level.
- **Brand safety.** If appearing in certain apps harms the brand, switch off Audience Network and use block lists.
- **No creative.** If you can't produce a 9:16 video, making a simple vertical version is cheaper than giving up Reels.
- **Small budget.** With a very small daily budget, cutting placements won't improve results; give the system more room and strengthen your creatives.

There is a risk of misreading the breakdown: the system gives more money to cheap placements, so the conclusion "this placement is expensive" often rests on a tiny sample. On mismatches between Ads Manager and the CRM: [Ads Manager leads don't match your CRM: 7 causes and a check](/en/blog/ad-leads-vs-crm-mismatch/).

## Worked example

Illustrative example. A furniture store spends 12 million soums a month on a leads campaign. Placement breakdown plus CRM:

| Placement | Spend | Leads | CPL | Qualified (CRM) | Cost per qualified |
|---|---|---|---|---|---|
| Instagram Reels | 5,400,000 | 180 | 30,000 | 72 (40%) | 75,000 |
| Instagram feed | 3,600,000 | 100 | 36,000 | 45 (45%) | 80,000 |
| Facebook feed | 1,800,000 | 60 | 30,000 | 18 (30%) | 100,000 |
| Audience Network | 1,200,000 | 80 | 15,000 | 8 (10%) | 150,000 |
| Total | 12,000,000 | 420 | ≈ 28,600 | 143 | ≈ 83,900 |

In Ads Manager, Audience Network brings the cheapest leads, but on cost per qualified lead it is the most expensive. If we exclude it and the 1.2 million soums spread across the other placements at their average efficiency (an assumption), 135 qualified leads for 10.8 million cost about 80,000 soums each; at 12 million that is ≈ 150 qualified leads. Result: about 150 qualified leads instead of 143, at ≈ 80,000 instead of ≈ 83,900 soums.

Important: this is an assumption. Extra budget may perform worse in the other placements, so watch for 2–3 weeks after the change.

## Common mistakes

- Running one 4:5 video across every placement.
- Switching off a placement based on Ads Manager CPL without checking CRM quality.
- Forgetting that an account-level exclusion applies to every campaign.
- Leaving text under the interface in Stories and Reels.
- Changing placements every week and restarting the learning phase.

## Questions and answers

### So I can't switch off Reels any more?

For leads, sales, engagement and app campaigns, manual selection at ad set level is being removed. Awareness and traffic campaigns still allow it for now. Check the list of account-level exclusions in your settings: it keeps changing.

### Can I run ads only on Threads?

According to Meta's developer blog, no: the Threads feed is selected together with the Instagram feed. In Advantage+ placements it is included automatically.

### Should I always switch off Audience Network?

No. For some businesses it delivers cheap reach and decent traffic. Decide based on quality in your CRM, not on general opinion.

### Do I need a separate video for each placement?

Three formats are enough: 9:16, 4:5, and 1:1 or 16:9. If you frame shots with all three in mind during filming, editing stays cheap.

## Conclusion

Meta is handing placements to the system more and more, so your job is to supply the right creative for each place and check results against CRM quality. Use exclusions and value rules only when the data supports them. If you want to see how placements perform in your account, request a free audit from Level Marketing.

## More on this topic

- [Advantage+ creative: when Meta's AI edits your ads](/en/blog/advantage-plus-creative-ai-edits/)
- [Creative fatigue: when ads burn out and how to replace them](/en/blog/creative-fatigue/)
- [What is CPM: the cost of 1,000 impressions and what drives it](/en/blog/what-is-cpm/)
