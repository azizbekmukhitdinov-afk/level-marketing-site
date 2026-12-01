---
title: Google Display Network ads: campaign setup in 2026
description: Running ads on the Google Display Network: the move to Demand Gen, audience and contextual targeting, responsive display ad specs, app and placement exclusions, budgets.
date: 2026-12-01
slug: google-display-network-ads
type: article
tags: Google Ads, Display Network, Demand Gen, display ads
key: google-display-reklama
rubric: target
---

The Google Display Network (GDN) is banner advertising across millions of websites and apps that partner with Google. It looks cheap: a thousand impressions cost about the same as one or two clicks on Search. But an untuned Display campaign spends the budget on children's games and accidental taps. Whether you need display ads at all is covered in a separate article, [Display advertising: when banner ads work and when they don’t](/en/blog/display-advertising/). This one is about setting up a Google Display campaign in practice.

## The big 2026 change: Display is moving into Demand Gen

As Google states on its [official help page](https://support.google.com/google-ads/answer/17051545), standalone Display campaigns are moving into the Demand Gen campaign type. You can still advertise on the Display Network; the campaign is simply built inside Demand Gen now. Key facts:

- from June 2026 a migration tool is rolling out in phases to eligible accounts;
- later, new Display campaigns can only be created inside Demand Gen, and remaining campaigns will be migrated automatically (Google has not given an exact date);
- Display-only campaigns remain possible;
- migrated campaigns cannot be reverted, and ads go through review again;
- the migration tool keeps up to 42 days of performance history;
- campaign-level content exclusions must be moved to account level first.

Bidding changes too. Display in Demand Gen supports target CPA, Maximize conversions, Maximize conversion value, target ROAS and Maximize clicks. Manual CPC, viewable impression bidding and bid adjustments are not supported. In other words, the era of the cheap manual click is ending, and conversion tracking becomes essential here as well.

If your account has an old Display campaign, export your placement exclusions and working audiences before migrating. The interface is changing fast, so check the current help pages while you set things up.

## Targeting: who and where

Display has two kinds of targeting: **who** (audiences) and **where** (context).

| Targeting | What it is | When it helps a small business |
|---|---|---|
| Remarketing | People who visited your site without submitting a lead | Almost always; the most profitable Display use |
| Customer Match | Your own list uploaded by phone or email | Repeat sales, winning back past customers |
| Lookalike | People similar to your list | If the list is large and good quality |
| Topics | Sites on a given subject | Broad; use with care |
| Placements | Specific sites or channels you pick | If there are large sites in your niche |

The safest start for a small business is remarketing. The person already knows you, and the banner reminds them why to come back. On choosing an audience window: [Retargeting windows: 1, 7, 30 or 180 days, which to choose](/en/blog/retargeting-windows/).

An important detail: Demand Gen may have optimized targeting switched on. Your chosen audience then becomes a starting point rather than a limit, and Google shows ads to other people too. Check this setting for remarketing campaigns, or warm-audience results will be mixed with cold traffic.

## Responsive display ads

The main Display format is the responsive display ad: you provide text and images and Google assembles them to fit each placement. [Google's specs](https://support.google.com/google-ads/answer/7005917):

| Element | Requirement |
|---|---|
| Short headline | 1–5, up to 30 characters each |
| Long headline | up to 90 characters |
| Description | 1–5 |
| Landscape image 1.91:1 | 1200×628 recommended, min 600×314, up to 5 MB |
| Square image 1:1 | 1200×1200 recommended, min 300×300, up to 5 MB |
| Logo 4:1 | 1200×300 recommended, min 512×128 |
| Logo 1:1 | 1200×1200 recommended, min 128×128 |
| Required | Business name and final URL |

Practical tips:

- do not put much text on the image; Google shrinks it to small sizes and the text becomes unreadable;
- show the product or result clearly (a finished kitchen, white teeth, a full hall);
- give each headline a distinct job: offer, benefit, trust, action;
- write different copy for remarketing: "Still thinking? Free measurement this week."

How to test creatives. Upload 4–5 images and all 5 short headlines at once, then after 2–3 weeks open the asset report: which images and headlines Google shows most, and which bring clicks that turn into leads. Replace the weak ones, but no more than two or three at a time, or you will not know what worked. In remarketing the same person sees one image many times, so refresh the visuals every 4–6 weeks even if the numbers still look fine: banner fatigue sets in before CTR drops.

## Exclusions: apps, kids' content and junk sites

A large share of Display money is often lost in mobile apps, where a child playing a game or someone trying to close an ad taps by accident. Google's [page on app placements](https://support.google.com/google-ads/answer/1722057) says app inventory can no longer be controlled through device settings; you exclude apps through placement exclusions, by individual app or app category.

[Placement exclusions](https://support.google.com/google-ads/answer/2454012) can be added by URL, app ID or video ID, at campaign, ad group or account level. A weekly routine:

- **1.** Open the "where ads showed" report and sort by cost.
- **2.** Flag placements with spend but no conversions.
- **3.** Apps with an abnormally high CTR (say above 3–5%) and zero conversions signal accidental taps; exclude them.
- **4.** Add kids' games, wallpaper, VPN, flashlight and similar apps to your exclusion list in one go.
- **5.** At account level, exclude sensitive content categories (for example violence or gambling).

An account-level list applies to every campaign, so build it carefully once and keep adding to it.

## Budget and results: a worked example

Illustrative example. A furniture store's website gets 4,000 visitors a month and 3% submit a lead. The remarketing audience (last 30 days) is about 3,000 people. The Display remarketing campaign costs 2,000,000 soums a month.

| Metric | Value |
|---|---|
| Impressions (CPM ~8,000 soums) | 250,000 |
| Clicks (CTR 0.4%) | 1,000 |
| Cost per click | 2,000 soums |
| Leads from returning visitors (2.5%) | 25 |
| Cost per lead | 80,000 soums |
| Sales (20% per CRM) | 5 |
| Cost per sale | 400,000 soums |

Now compare: the same 2,000,000 soums on broad topic targeting may produce a higher CTR but several times fewer leads, because those people do not know you. So give Display budget to remarketing first, and move to cold audiences only when Search and remarketing are fully running.

Do not judge results by last click alone: someone who saw a banner may later search for your brand by name. GA4 path reports and micro-conversions help: [Micro-conversions: how to judge ads when sales are few](/en/blog/micro-conversions/).

## Display or Performance Max?

Performance Max also serves on the Display Network, but it picks placements itself and gives you less control. If you need precise remarketing, specific placements and strict exclusions, use a Display campaign inside Demand Gen. If the goal is conversions across all channels and you have enough data, see [Performance Max campaigns: when they fit a small business](/en/blog/performance-max-campaigns/).

## Common mistakes

- **Starting with cold, broad targeting.** Cheap impressions, zero leads.
- **Never checking apps.** Much of the budget goes on accidental taps.
- **One banner, one text.** Google has nothing to choose from.
- **Search and Display in one campaign.** The data mixes and decisions become impossible.
- **Not checking optimized targeting.** Remarketing turns into cold traffic.

## Questions and answers

### Can I still create a classic Display campaign?

It depends on your account and the migration stage. Google has announced that new Display campaigns will be created only inside Demand Gen, so it makes sense to build any new campaign in Demand Gen straight away.

### What is the minimum Display budget?

For remarketing, 1–2 million soums a month may be enough because the audience is small. Cold audiences need more and results come slower. This is an illustrative guide; the right figure depends on audience size.

### Who makes the banners?

Responsive display ads do not need separate banners: good images, a logo and text are enough. Google assembles them.

### Is Display cheaper than Search?

Impressions and clicks are cheaper, but leads are usually more expensive. Display complements Search rather than replacing it.

## Conclusion

Google Display advertising is moving into Demand Gen in 2026, but the logic stays the same: remarketing first, then context; ongoing placement and app exclusions; results judged by your CRM. Level Marketing can check where your Display campaign spends its budget in a free audit.

## More on this topic

- [What is search advertising: search and display ads explained](/en/blog/what-is-search-advertising/)
- [Retargeting: how to bring back people who didn't buy](/en/blog/how-retargeting-works/)
- [How to set up Google Ads: a step-by-step search campaign](/en/blog/how-to-set-up-google-ads/)
