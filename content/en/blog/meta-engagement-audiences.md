---
title: Meta engagement audiences: warm people from Instagram
description: Meta engagement audiences: profile visitors, people who messaged, video viewers and lead form openers. A warmth ladder, retention windows and a warm ad setup.
date: 2026-12-01
slug: meta-engagement-audiences
type: article
tags: meta ads, instagram, retargeting, custom audiences
key: faollik-auditoriyasi
rubric: target
---

In Uzbekistan many businesses sell in Instagram Direct rather than on a website. For them the most valuable list of warm people is the engagement audience: profile visitors, people who messaged, people who watched a video to the end, people who opened a lead form and closed it. This article covers how warm each signal is, how to choose the window, and a warm ad setup for a business without a website.

## What an engagement audience is

It is a custom audience built from actions inside Meta. You need neither a Pixel nor a website: the data comes from your Instagram account, Facebook Page, videos and lead forms. In Ads Manager go to Audiences → Create custom audience → Meta sources. Comparison with the other types: [Meta custom audiences: 5 types, sizes and where to use them](/en/blog/meta-custom-audiences/).

Main sources and maximum retention according to [Meta's documentation](https://developers.facebook.com/docs/marketing-api/audiences/guides/engagement-custom-audiences):

| Source | Actions | Maximum retention |
|---|---|---|
| Instagram account | Profile visit, Direct message, saved post or ad, ad button click, any engagement | 730 days |
| Facebook Page | Page visit, message, button click, post interaction | 730 days |
| Lead form | Opened the form, opened but didn't submit, submitted | 90 days |
| Instant Experience | Opened, clicked a link inside | 730 days |
| Video | View threshold: 3 seconds, ThruPlay, 25/50/75/95% | The maximum Ads Manager shows |

The documentation notes that some actions (for example, people who messaged) aren't available in every region; check the list in your own ad account.

## The warmth ladder: how strong each signal is

Not all engagement is equal. Someone who watched 3 seconds of a video was most likely just scrolling, while someone who messaged you came with a question. So split audiences by warmth:

| Level | Signal | What to show |
|---|---|---|
| Cool | 3-second video views, "any engagement" over 365 days | Brand and trust content; often a lookalike seed rather than retargeting |
| Warm | 50–75% video views or ThruPlay, profile visitors in 30 days, people who saved a post | Results, reviews, price, answers to objections |
| Hot | Messaged in Direct in 30 days, opened a lead form and didn't submit | A specific offer, a time-limited deal, "finish your request" |
| Already a customer | Submitted the lead form, buyers from the CRM | Excluded from cold and warm campaigns |

The ladder mirrors the logic of splitting leads into hot, warm and cold: [Hot, warm and cold leads: how to tell them apart and follow up](/en/blog/hot-warm-cold-leads/).

## How to choose the window

Instagram and Page sources allow up to 730 days, but a long window doesn't make a person warm. Practical rules:

- **Short windows for hot signals.** People who messaged — 7–30 days; people who abandoned a lead form — 7–14 days. After a month they need a different message.
- **Medium windows for warm signals.** Profile visitors and 50% video viewers — 30–90 days, depending on the buying cycle.
- **Long windows for seeds.** "Any engagement" over 365 days is too mixed for retargeting, but useful as a lookalike seed or as an "existing audience" boundary.

Lead form audiences are kept for no more than 90 days. To exclude people who left a request for longer, upload them from your CRM as a customer list.

## Illustrative example: a beauty salon without a website

Illustrative example. A beauty salon sells through Instagram Direct and a lead form and has no website. One month of Reels ads produced:

| Audience (30 days) | Approximate size |
|---|---|
| 3-second video viewers | 120,000 |
| Video ThruPlay | 15,000 |
| 50% video viewers | 9,000 |
| Instagram profile visitors | 12,000 |
| Messaged in Direct | 1,400 |
| Opened the lead form, didn't submit (14 days) | 600 |

Retargeting the 120,000-person "3 seconds" audience is like paying for a cold audience twice. So the plan is different:

- **Warm campaign:** 50% video viewers + profile visitors (~16,000 after removing overlap). Ad: before/after results, the specialists, prices. Budget: 1 impression a day at a CPM of 15,000 soums is 16,000 × 15,000 / 1,000 = 240,000 soums a day. If that is too much for the salon, drop to 0.3 impressions a day: ~72,000 soums.
- **Hot campaign:** people who messaged and people who abandoned the form (~2,000). Ad: a specific offer for this month and a lead form. 2,000 × 1.5 × 15,000 / 1,000 = 45,000 soums a day.
- **Exclusion:** people who submitted the form and customers from the CRM are removed from both campaigns.

In total, warm and hot retargeting costs about 117,000 soums a day, and each person gets a message matched to their level.

## How to use video audiences

Video is the largest engagement source for a business without a website, because Reels ads deliver thousands of views. Rules for choosing a threshold:

- **3 seconds** — too broad, rarely useful for retargeting.
- **ThruPlay or 50%** — the main retargeting level.
- **75–95%** — the most interested people, but in a short video that can still be many people, and in a long one very few.

On cost per view and ThruPlay: [What is CPV: cost per view, ThruPlay and platform differences](/en/blog/what-is-cpv-cost-per-view/). You choose specific videos when building the audience, so remember to update it when new videos come out.

## How organic content feeds the warm audience

The Instagram account source counts engagement not only with ads but with regular posts, Reels and Stories. That matters for a business without a website: publish 3–4 useful Reels a week and the warm audience grows without ad spend. Conversely, if the account goes quiet, the "profile visitors in 30 days" audience shrinks and the retargeting budget has nowhere to deliver.

So the content plan and retargeting are linked. Direct conversations tell you what the warm audience needs answered: customers' frequent questions about price, timing and guarantees become both organic posts and ads in the hot campaign.

## Weekly checklist

| What to check | Where | When to act |
|---|---|---|
| Size of warm and hot audiences | Audiences section | A sharp drop means content or cold ads stopped |
| Retargeting frequency | Campaign report, Frequency | Above 4–5 a week — cut the budget or change the creative |
| Exclusions | Ad set settings | A new lead form or CRM list isn't in the exclusions |
| Videos in the video audience | Audience details | Reels from the last 2 weeks aren't included |
| Requests from the hot campaign | CRM | Requests arrive, but the manager doesn't reply within 30 minutes |

## Common mistakes

- **One "any engagement" audience.** Someone who left a negative comment under an ad and someone who asked for the price in Direct get the same message.
- **People who messaged aren't excluded.** Someone already chatting with a manager keeps seeing "message us in Direct" ads.
- **New videos aren't added.** A video audience is built from selected videos; when new Reels come out it needs updating.
- **Engagement only, not combined with the website.** If you have a website, combine its warm audiences with Instagram ones: [Meta website custom audiences: pages, events and time on site](/en/blog/meta-website-custom-audiences/).
- **"Comment below" as the call to action.** Send warm people to a lead form or a message button too; we compared the two here: [Lead form or Direct messages: which brings more sales](/en/blog/lead-form-or-messages/).

## Questions and answers

### What kind of Instagram account do I need for engagement audiences?

A professional account (business or creator) connected to the ad account in your business portfolio. Then it appears in the list of audience sources.

### Does engagement with organic posts count?

Yes, the Instagram account source covers engagement with both ads and organic posts. So organic content also feeds your warm audience.

### Can I build a lookalike from an engagement audience?

You can, but it isn't the best seed: engagement doesn't mean a purchase. Use a buyer list if you can; if not, people who messaged or submitted a form: [Lookalike audiences: how to find people like your customers](/en/blog/lookalike-audiences/).

### What budget should a warm audience get?

Calculate it from audience size, not as a percentage of the total: size × impressions per day × CPM / 1,000. For a small business this is often several times less than the cold campaign.

## Conclusion

Engagement audiences are the main retargeting tool for a business without a website. Build them as a warmth ladder, not a single "any engagement" list: 50% video viewers and profile visitors are warm, people who messaged or abandoned a form are hot, customers go into exclusions. If you want to see what setup the warm people on your Instagram can support, request a free audit from Level Marketing.

## More on this topic

- [Meta custom audiences: 5 types, sizes and where to use them](/en/blog/meta-custom-audiences/)
- [Retargeting: how to bring back people who didn't buy](/en/blog/how-retargeting-works/)
- [Lead form or Direct messages: which brings more sales](/en/blog/lead-form-or-messages/)
