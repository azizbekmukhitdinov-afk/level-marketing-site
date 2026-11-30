---
title: What is CPV: cost per view, ThruPlay and platform differences
description: What CPV is: the cost per view formula for video ads, how YouTube and Meta count a view, what ThruPlay means, and when CPV is useful or misleading, with a worked example.
date: 2026-11-30
slug: what-is-cpv-cost-per-view
type: article
tags: CPV, video ads, ThruPlay, YouTube, Meta Ads
key: cpv-nima
rubric: video
---

**CPV (cost per view)** is the average price paid for one view of a video ad. You calculate it by dividing video ad spend by the number of views. The difficulty lies in the word "view": on YouTube, on Meta and in a Telegram channel it means completely different things, so comparing the CPV of two platforms is often comparing apples with pears. Below: the formula, how each platform counts a view, what ThruPlay is, and when CPV helps or misleads.

## The formula

**CPV = video ad spend ÷ number of views**

Illustrative example: 2,000,000 soums spent, 20,000 views received. CPV = 2,000,000 ÷ 20,000 = **100 soums**.

CPV is used in two senses: as a report metric (average cost of a view) and as a pricing model (the advertiser pays for views, not impressions). In the second case, whatever the platform counts as a view directly affects your bill.

## What counts as a view on each platform

| Platform and format | What counts as a view | Source |
|---|---|---|
| YouTube, in-stream ads | 30 seconds watched (or the whole ad if shorter) or an interaction with the ad, whichever comes first | [Google Ads Help](https://support.google.com/google-ads/answer/2382888) |
| YouTube, in-feed ads | clicking the thumbnail to watch, or 10 seconds of autoplay | same page |
| YouTube Shorts ads | 10 seconds watched or a click on the call to action | same page |
| Meta, ThruPlay | video played to completion or for at least 15 seconds | [Meta Help](https://www.facebook.com/business/help/471190536725647) |
| Meta, 3-second video plays | at least 3 seconds (almost the whole video if it is very short) | [Meta Help](https://www.facebook.com/business/help/743427195703387) |
| Telegram post, blogger | usually post views, which say nothing about how much of the video was watched | channel statistics |

According to [Google's help centre](https://support.google.com/google-ads/answer/2375431), such views are not counted for bumper and non-skippable in-stream ads: viewers cannot skip them, so these formats are judged on impressions. Exact rules change, so check the current description in the help centre before launching a campaign.

The key takeaway from the table: a 100-soum view on YouTube in-stream (30 seconds) and a 100-soum 3-second play on Meta are products of different value. In the first case the person heard most of your message; in the second they paused for a moment while scrolling.

## What ThruPlay is

On Meta, ThruPlay is both an optimisation goal for video views and a report metric. According to [Meta's Business Help Center](https://www.facebook.com/business/help/2051461368219124), the ThruPlay goal helps show your video to people more likely to watch it and is available in 15-second and 6-second versions. Cost per ThruPlay = spend ÷ ThruPlays.

An important subtlety: for a video longer than 15 seconds, a ThruPlay is counted at the 15-second mark. A ThruPlay on a 60-second video means the person watched a quarter of it, not the whole thing. For a 10-second video, a ThruPlay is a full view. So comparing the cost per ThruPlay of videos of different lengths directly is a mistake.

## When CPV matters

- **Awareness campaigns.** When the goal is to get a brand message to as many people as possible, cost per view is the main efficiency measure. It is part of the work on [brand awareness](/en/blog/brand-awareness/).
- **Building retargeting audiences.** People who watched 50% or 75% of a video are a warm audience. With a cheap CPV you can build a large warm audience and then show it lead ads.
- **Comparing creatives.** At the same length and on the same platform, CPV and completion rates show which video holds attention better. The first seconds decide everything here; see [10 Reels hooks](/en/blog/reels-hooks/).
- **Promoting a YouTube channel.** If the video is the product itself (expert content, a course), the view is a real result. More in [YouTube for business](/en/blog/youtube-for-business/).

## When CPV misleads

**Illustrative example.** A training centre in Tashkent tests two videos on Meta with the ThruPlay goal, spending 5,000,000 soums on each.

| Metric | Video A (10 seconds) | Video B (40 seconds) |
|---|---|---|
| ThruPlays | 50,000 | 25,000 |
| Cost per ThruPlay | 100 soums | 200 soums |
| Clicks to site | 300 | 600 |
| Leads | 30 | 70 |
| Cost per lead | 166,667 soums | 71,429 soums |

By CPV, video A is half the price. But video A's ThruPlay is the full 10 seconds, while video B's is only 15 of 40, so the metrics measure different things. Video B explained the course programme, the teacher and the price, so fewer people finished it but more of them applied. If the business goal is leads, the decision is made on [CPA](/en/blog/what-is-cpa/), not CPV.

Other cases where CPV misleads:

- **Cross-platform comparison.** If one table holds the cost of a 30-second YouTube view and a 3-second Meta play, the conclusion "Meta is cheaper" is almost always wrong.
- **Autoplay.** A video scrolled past silently in the feed may still count as a short view.
- **Showing the ad to the same people repeatedly.** A cheap CPV can come from high frequency, with the same people watching the video again and again. Track [ad frequency](/en/blog/ad-frequency/) alongside it.

## How to measure it in practice

- **Meta Ads Manager.** Columns: ThruPlays, cost per ThruPlay, 3-second video plays, and video plays at 25%, 50%, 75% and 95%. The percentages show where people drop off.
- **Google Ads.** Views, average CPV, view rate (views ÷ impressions) and video played to 25–100%. YouTube Studio adds watch time.
- **Google Sheets.** Your own single measure, such as "cost per 75% view" or "cost per click", which can be compared across platforms and video lengths.

A useful formula: **view rate = views ÷ impressions**. CPV = [CPM](/en/blog/what-is-cpm/) ÷ (1000 × view rate), so CPV changes for two reasons: impressions got more expensive or the video holds attention less well. Check both numbers separately to see which.

## Decision rules

| Situation | What to do |
|---|---|
| CPV up, CPM unchanged | the video holds attention less: re-edit the opening |
| CPV up, CPM up too | competition or season: broaden the audience, reallocate budget |
| CPV low, but very few 75% views | people leave after the first seconds: shorten the middle |
| CPV good, but no leads | a views goal does not bring leads: run a separate lead campaign to the warm audience |
| Choosing between videos of different lengths | decide on cost per 75% view and the next action, not cost per ThruPlay |

## Common mistakes

- **Comparing different "views" in one table.** Write down the definition of a view first, then the price.
- **Optimising for views when you need leads.** The system delivers exactly what you asked for: people who watch but do not click.
- **Ignoring video length.** A short video always gives a cheaper CPV; that does not make it better. On choosing length, see [video ad length](/en/blog/video-ad-length/).
- **Treating blogger or channel views as ad views.** Post view counts do not tell you how much of the video was watched.

## Questions and answers

### How is CPV different from CPM?

CPM is the cost of 1,000 impressions, and an impression is the video appearing on screen. CPV is the cost of a view, and a view is a minimum watch time or an interaction defined by the platform. Within one campaign CPV is always higher than CPM ÷ 1000, because not every impression becomes a view.

### Are ThruPlay and a "video view" the same?

No. ThruPlay is Meta's specific definition: the video played to completion or for at least 15 seconds (a 6-second version also exists). A YouTube view is defined differently: 10 or 30 seconds or an interaction, depending on the format.

### What is a good CPV?

There is no universal norm: it depends on the definition, length, audience and season. Record a baseline CPV from your own history for videos of the same format and compare each new video against it.

### Can I compare CPV for Shorts and Reels?

Only with care: in Shorts ads a view counts from 10 seconds, while on Meta it depends on the metric you choose. For comparison, a single measure such as cost per 75% view or cost per click is easier. On the differences, see [YouTube Shorts for business](/en/blog/youtube-shorts-for-business/).

## Conclusion

CPV is a useful but highly definition-dependent video ad metric. Always note what "view" means, compare within one length and one platform, and when the business goal is leads or sales, decide on the cost of the next action. If you want to know where your video ads are losing money, book a free audit with Level Marketing.

## More on this topic

- [7 types of video ads: which one will sell your product](/en/blog/types-of-video-ads/)
- [Video ad length: 6, 15, 30 or 60 seconds?](/en/blog/video-ad-length/)
- [What is CPM: the cost of 1,000 impressions and what drives it](/en/blog/what-is-cpm/)
