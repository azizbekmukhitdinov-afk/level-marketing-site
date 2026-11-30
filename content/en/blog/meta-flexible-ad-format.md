---
title: Dynamic creative vs flexible ad format in Meta Ads
description: How Meta combines assets in dynamic creative and the flexible ad format, how to read asset results correctly, and when separate ads are the better choice.
date: 2026-12-01
slug: meta-flexible-ad-format
type: article
tags: Meta Ads, creatives, dynamic creative, creative testing, paid social
key: dinamik-kreativ
rubric: target
---

Instead of one ad, you can give Meta several videos, images, texts and headlines and say "find the best combination yourself". There are two tools for this: dynamic creative and the flexible ad format. Both save time, and both lead to false conclusions if you read them wrongly. This guide covers how they work, how they differ, how to read the results and when to skip them.

## How Meta combines assets

In both tools you supply raw material: several media (images or videos) and several text variants. For each impression the system decides which combination to show to a specific person in a specific placement. For example, a vertical video with short text in Reels, and an image with longer text in Feed.

The key point: this is not an A/B test. The system does not split impressions evenly. In the first days the variant with a good signal gets more impressions and the rest barely run. So the conclusion "this video lost" is often wrong: it simply was not tried. If you need a fair comparison, run a separate [A/B test of ad creatives](/en/blog/ab-testing-ad-creatives/).

## Dynamic creative vs flexible format: the difference

| Criterion | Dynamic creative | Flexible ad format |
|---|---|---|
| Where it is switched on | Ad set level | Ad level |
| Media | Up to 10 images or videos | Media organised in groups |
| Text | Variants of primary text, headline, description, CTA | Up to 5 per text type |
| Testing CTA buttons | Yes | No, one type per group |
| Format choice | You choose | The system chooses (it may build a carousel, for example) |
| Main objectives | Many objectives, but being phased out | Sales and app promotion; others depend on your account |

Sources: Meta Help Center [instructions for dynamic creative](https://en-gb.facebook.com/business/help/344106239654869) (up to ten images and videos) and the developer [documentation for the flexible ad format](https://developers.facebook.com/documentation/ads-commerce/marketing-api/flexible-ad-format) (at least one media item per group, up to 5 texts per type, the system picks the format). Meta changes these tools often: in sales and app campaigns the flexible format is now offered instead of dynamic creative. Check what is available in your account when you create a campaign.

The practical difference is simple: dynamic creative is "one ad set, one big mix"; the flexible format is "a group of assets inside one ad". With the flexible format an ad set can hold several such ads, so different ideas stay as separate ads.

## When to use them

These tools are useful when:

- **You need placement adaptation.** One idea, but vertical and square versions, short and long text. The system puts the right one in each placement.
- **You want to sort texts and headlines quickly.** You have one strong video but do not know which wording of the offer works better.
- **The team is small and placements are many.** There is no time to build every combination by hand.

They do not fit when:

- **You need to test one idea against another.** For example, "price video" vs "customer testimonial". These are two different ideas; mix them and the system will barely show one of them, so you get no answer.
- **Texts contradict each other.** One headline says "30% off", another "premium quality" — the system pairs them with different videos and produces nonsense ads.
- **Strict brand control is required.** If every combination must be approved in advance, automatic mixing is risky.

This logic also ties into [Meta Andromeda](/en/blog/meta-andromeda-creative-diversity/): the system distributes diverse ideas well, but not ten near-identical variants of one idea.

## How to prepare assets

| Asset | How many | Rule |
|---|---|---|
| Video or image | 3–5 | One idea, different hooks and formats |
| Primary text | 2–3 | Different length, same meaning |
| Headline | 2–3 | Each must fit any media |
| CTA | 1–2 | For leads, "Apply now" or a lead form, never a code word |

The main check: mentally pair every text with every media item. If any pair looks odd or misleading, remove it. How to get several hooks and formats out of one shoot is covered in [10 ad creatives from one video shoot](/en/blog/one-shoot-10-ad-creatives/).

Also review the Advantage+ creative settings separately: when they are on, Meta may change text and images itself. Details in [Advantage+ creative](/en/blog/advantage-plus-creative-ai-edits/).

## How to read the results

In Ads Manager, at the ad or ad set level, the Breakdown menu includes a split by asset: media, text, headline. Meta's developer documentation states that asset breakdowns support only a limited set of metrics — impressions, clicks, spend, reach, actions ([source](https://developers.facebook.com/documentation/ads-commerce/marketing-api/ad-creative/asset-feed-spec/insights)). Menu labels vary between versions.

Reading rules:

- **Look at impression share first.** If a variant got less than 10% of impressions, do not draw conclusions about it.
- **Judge assets, not combinations.** The breakdown shows each asset separately, not pairs.
- **Read cost per result comparatively.** A media item with a large impression share and low CPL is the base for the next round.
- **Give it time.** Do not edit until at least 7 days have passed or dozens of results have accumulated; each edit can restart learning.

## Worked example

Illustrative example. A language centre launched one ad in the flexible format: 4 videos, 3 primary texts, 3 headlines — 36 possible combinations. Over 10 days it spent $500 and got 125 leads at a CPL of $4.

Breakdown by media: video A — 62% of impressions, 70 leads; B — 25%, 40 leads; C — 9%, 11 leads; D — 4%, 4 leads. The first impulse is to switch off C and D as "losers". But together they got only 13% of impressions: the system had no time to test them.

The right conclusion: A is the working base. B is probably good as a second idea. There is no data on C and D. If C is a distinct idea (say, an interview with a teacher), test it in a separate ad with its own budget. How many results that takes is covered in [sample size for tests](/en/blog/sample-size-for-tests/).

## Workflow: from a mix to separate ads

In practice we use these tools as a cycle rather than a one-off setting:

- **Step 1.** One ad per idea, each with 3–5 media items and 2–3 text variants. The number of ideas matches the budget — each should get at least a few dozen results a week.
- **Step 2.** After 7–10 days, read the asset breakdown: which hook and which text earned both impressions and results.
- **Step 3.** Build the next round on the winning media and text, with new hooks. An idea that got almost no impressions but seems strong moves into its own ad.
- **Step 4.** When frequency rises and CTR starts to drop, refresh assets — one at a time, not all at once.

This order also helps plan creative production: you know in advance how many new videos each round needs.

## Common mistakes

- Using the flexible format or dynamic creative instead of an A/B test.
- Mixing different ideas into one set.
- Writing contradictory texts.
- Switching off an asset with a small impression share as a "loser".
- Adding new assets every two days and restarting learning again and again.
- Not replacing a fatigued asset: even a winning video weakens over time, see [creative fatigue](/en/blog/creative-fatigue/).

## Questions and answers

### Is the flexible format better than dynamic creative?

They work at different levels. The flexible format lets you keep several ideas as separate ads in one ad set, while dynamic creative turns the whole ad set into one mix. In sales campaigns Meta now mostly offers the flexible format.

### How many assets should I upload?

Not the maximum, a sensible number. Usually 3–5 media items and 2–3 text variants are enough. With more, most assets get almost no impressions and give no data.

### Can I see in the Ad Library which combination a competitor used?

The library may show several versions of one ad, but not which combination performed best. It is useful for ideas, not for conclusions about results.

## Conclusion

Dynamic creative and the flexible format are good tools for adapting one idea to placements and audiences, not for comparing ideas with each other. Prepare assets that fit together, read results with impression share in mind and test distinct ideas as separate ads. If you want to know whether the creative tests in your account give you the right answers, book a free audit with Level Marketing.

## More on this topic

- [A/B vs multivariate testing: which to use and when](/en/blog/ab-vs-multivariate-testing/)
- [Meta ad relevance diagnostics: reading the 3 rankings](/en/blog/meta-ad-relevance-diagnostics/)
- [Meta Ads reporting columns: sets for leads, messages and sales](/en/blog/meta-ads-reporting-columns/)
