---
title: Meta video ad metrics: hook rate, hold rate and ThruPlay
description: How to diagnose video ads by the numbers: 3-second plays, hook rate, hold rate, ThruPlay and the retention curve, with a decision table for each metric and a worked example.
date: 2026-12-01
slug: meta-video-ad-metrics
type: article
tags: video ads, meta ads, ad creatives, ad analytics
key: meta-video-metrikalari
rubric: target
---

When a video ad doesn't deliver, many people replace the whole video. In reality the problem usually sits in one place: the first seconds, the middle or the final call to action. Meta's video metrics show exactly which part is breaking. Below are the main metrics, how to calculate them, and what to do when each one is weak.

## The core video metrics

Ads Manager has several ready-made columns for video. Their official definitions are in Meta's Help Center.

| Metric | What it counts | Source |
|---|---|---|
| 3-second video plays | Plays of at least 3 seconds, or nearly the full length for very short videos | [Meta Help Center](https://www.facebook.com/business/help/1792720544284355) |
| ThruPlay | Plays to completion or of at least 15 seconds; for videos under 15 seconds, only complete plays | [Meta: About ThruPlay](https://www.facebook.com/business/help/2051461368219124) |
| Video plays at 25%, 50%, 75%, 95%, 100% | Plays that reached that point; may include people who skipped ahead | [Meta: Video plays at 25%](https://www.facebook.com/business/help/279891745529019) |
| Average play time | Average seconds watched per play | Ads Manager columns |

One important detail: in watch-time metrics Meta doesn't count replaying the same segment within a single impression as extra time ([Meta: video metrics calculation](https://www.facebook.com/business/help/1868286323447328)). So short looping Reels don't get an artificially inflated average play time.

## Hook rate and hold rate: not in Meta, but the most useful

These two numbers are not among Ads Manager's standard columns; they are calculations that ad specialists use. You can create them once in Ads Manager as custom metrics and add them to your column set.

| Metric | Formula | What it shows |
|---|---|---|
| Hook rate | 3-second plays ÷ impressions | Did the first seconds make people stop? |
| Hold rate | ThruPlays ÷ 3-second plays | What share of those who stopped kept watching? |
| Completion | 100% plays ÷ 3-second plays | Did the video reach its final call to action? |

You will also see other hold rate formulas (based on 15-second plays or 50% plays, for example). Which one you choose matters less than comparing every video with the same formula.

What counts as a "good" number? There is no general norm: figures differ between Reels, Feed and Stories, between niches and between audiences. The fairest benchmark is the average for videos in your own ad account over the last 3 months. A new video clearly above it is strong; below it, weak.

## The retention curve

Divide plays at 25%, 50%, 75%, 95% and 100% by 3-second plays and you get the video's retention curve. It shows where exactly people leave.

The curve usually takes one of three shapes:

- **A sharp drop at the start, then flat.** The hook is weak, but those who stay find the content interesting. Replace the first 3 seconds and keep the rest.
- **A "step" at one point.** For example, half the audience leaves between 25% and 50%. Watch that part: it is usually a long intro, a logo, a slow shot or a detour from the topic.
- **A smooth, steady decline.** That's normal. Shortening the video may help; choosing a length is covered in [Video ad length: 6, 15, 30 or 60 seconds?](/en/blog/video-ad-length/).

It helps to keep the curve in a simple sheet: rows are videos, columns are the share of viewers at second 3, 25%, 50%, 75% and 100%. Add new videos every week and mark where each one loses the most people. After a month you will see which editing choices hold your audience and which consistently lose it, which is worth more than any one-off check of a single video.

Remember: the 25% point is second 3.75 in a 15-second video and second 15 in a 60-second video. Compare videos of different lengths in seconds, not percentages.

## Decision table: what to do when a metric is weak

| Signal | Where the problem is | What to do |
|---|---|---|
| Low hook rate | The first 1–3 seconds | Change the first frame, first line and on-screen text; make 2–3 hook variants with the same body |
| Good hook rate, low hold rate | The hook and content don't match, or the middle is slow | Deliver the hook's promise straight away, cut pauses, change the shot every 2–3 seconds |
| One "step" on the curve | A specific segment | Cut or shorten that segment |
| Good views, low CTR | The offer or call to action | Sharpen the offer, move the call to action earlier, show on screen where to tap |
| Good CTR, few leads | Not the video but the form or website | Check the lead form, page speed and offer match |
| Used to work, all metrics slowly falling | Creative fatigue | Prepare a new hook or a new creative |

Ready-made hook ideas: [10 Reels hooks: how to hold attention in the first 3 seconds](/en/blog/reels-hooks/). Signs of fatigue and how to rotate creatives: [Creative fatigue: when ads burn out and how to replace them](/en/blog/creative-fatigue/).

## Illustrative example: comparing three videos

The figures below are an illustrative example. A dental clinic ran three videos with the same offer, 1,500,000 soums each.

| Metric | Video A | Video B | Video C |
|---|---|---|---|
| Impressions | 60,000 | 55,000 | 58,000 |
| 3-second plays | 9,000 | 19,800 | 17,400 |
| Hook rate | 15% | 36% | 30% |
| ThruPlays | 3,150 | 3,960 | 6,960 |
| Hold rate | 35% | 20% | 40% |
| Leads | 25 | 30 | 50 |
| Cost per lead | 60,000 soums | 50,000 soums | 30,000 soums |

The analysis:

- **Video A** holds viewers well (hold rate 35%), but the hook is weak. There's no need to switch it off: re-edit the first 3 seconds in the style of video B's opening.
- **Video B** has a strong hook, but only 20% of those who stopped keep watching. Most likely the opening makes an interesting promise that the video doesn't keep. Rework the middle.
- **Video C** is balanced on both metrics and has the cheapest leads. Move budget to it and build new variants from its hook.

Note that video B leads on hook rate, video C on hold rate, and C again on cost per lead. No video metric names the winner on its own; it only points to the part of the video to improve. The winner is decided by cost per lead, and ideally by cost per sale from your CRM.

Without this analysis the owner would look only at cost per lead and switch off A and B. Yet combining A's strong body with B's strong hook could produce a new winning creative. How to test such a combination properly: [A/B testing ad creatives: how to run it](/en/blog/ab-testing-ad-creatives/).

## Common mistakes

- **Concluding too early.** After a few hundred impressions hook rate is random. Let each video collect at least several thousand impressions.
- **Mixing placements.** Hook rate differs between Reels and Feed; use the placement breakdown.
- **Looking only at video metrics.** A video people watch but that doesn't sell is pretty but useless. The final test is always cost per lead and per sale.
- **Confusing ThruPlay with a sales goal.** Optimising for ThruPlay finds viewers, not buyers. If you need leads, choose a leads objective.
- **Mixing Instagram insights with Ads Manager.** Organic Reels insights use different formulas; how to read them is covered in [Instagram Reels insights: how to diagnose a weak Reel](/en/blog/instagram-reels-insights-analysis/).

## Questions and answers

### What should my hook rate be?

There is no universal norm. Calculate the average of recent videos in your own ad account and compare each new video with it. Placement and niche have a big effect.

### Why can 25% plays exceed 3-second plays?

In a short video the 25% point comes before the third second, and Meta may also count people who skipped ahead. Read percentage metrics on short videos with care.

### When should I optimise for ThruPlay?

For brand awareness and for later retargeting people who watched the video. If you need leads or sales, optimise the campaign for those results.

### When should a video be switched off completely?

When both hook and hold are below average and cost per lead is well above plan. In other cases it is cheaper to replace the weak segment. General rules are in [When to turn off an ad: 6 decision rules for your campaigns](/en/blog/when-to-turn-off-an-ad/).

## Conclusion

Video metrics are a diagnostic tool for creatives: hook rate shows the opening, hold rate the content, the retention curve the exact weak spot, and CTR the offer. Instead of throwing away a whole video, replace the weak part and check the result by cost per lead. At Level Marketing Reels are produced in 48 hours, so hook and edit variants can be tested quickly. If you want to know where your videos lose their audience, book a free audit.

## More on this topic

- [10 Reels hooks: how to hold attention in the first 3 seconds](/en/blog/reels-hooks/)
- [Creative fatigue: when ads burn out and how to replace them](/en/blog/creative-fatigue/)
- [When to turn off an ad: 6 decision rules for your campaigns](/en/blog/when-to-turn-off-an-ad/)
