---
title: What is eCPM: comparing ads bought on different pricing models
description: eCPM is the cost of ads bought on any pricing model, converted to 1,000 impressions. Formulas, a worked comparison of a blogger, Telegram and Google, and pitfalls.
date: 2026-11-30
slug: what-is-ecpm
type: article
tags: eCPM, CPM, ad metrics, Telegram advertising, influencers
key: ecpm-nima
rubric: target
---

**eCPM (effective cost per mille)** is the real cost of 1,000 ad impressions, recalculated regardless of the pricing model you bought the ad on. On Meta you pay for impressions, on Google Search for clicks, and a blogger charges a fixed fee — eCPM brings all of these to one scale. This article covers how to calculate eCPM, when it is useful and when it misleads.

## The eCPM formula

The formula is the same as CPM, except that spend is taken regardless of how it was paid:

**eCPM = total spend ÷ impressions (or views) × 1,000**

If the ad was bought on CPM, eCPM equals ordinary CPM. The basics are in [what is CPM](/en/blog/what-is-cpm/). The value of eCPM lies elsewhere: when you pay for clicks, video views or a post.

A caution: for ad networks and app owners (publishers), eCPM means something else — **revenue** per 1,000 impressions. Google AdMob's help centre, for instance, defines eCPM as earnings ÷ impressions × 1,000 ([AdMob: eCPM](https://support.google.com/admob/answer/3016008)). Here we look at the advertiser's side — your costs.

## Converting different pricing models to eCPM

| Pricing model | Where you meet it | eCPM formula |
|---|---|---|
| CPM (1,000 impressions) | Meta, Telegram Ads, display | eCPM = CPM |
| CPC (click) | Google Search, Yandex Direct | eCPM = CPC × CTR × 1,000 |
| CPV (video view) | YouTube video ads | eCPM = CPV × view rate × 1,000 |
| Fixed price | Blogger, Telegram channel post, banner | eCPM = price ÷ views × 1,000 |
| CPA (action) | Affiliate programmes | eCPM = CPA × (actions ÷ impressions) × 1,000 |

For example, in Telegram Ads the advertiser sets the price per 1,000 views (CPM) themselves ([Telegram Ads getting started](https://ads.telegram.org/getting-started)), so eCPM equals the bid there. When you buy a post from a channel owner, the price is fixed and you calculate eCPM yourself.

The CPC formula follows from simple logic: out of 1,000 impressions, CTR percent click, and each click costs CPC. With a CPC of 2,000 soums and a CTR of 8%, 1,000 impressions bring 80 clicks and cost 160,000 soums. On calculating CTR: [what is CTR](/en/blog/what-is-ctr/); on click cost: [what is CPC](/en/blog/what-is-cpc/).

## Illustrative example: five channels in one table

Illustrative example. An English language school in Tashkent advertised in five channels in one month, each with a different pricing model:

| Channel | Model | Spend, soums | Impressions / views | eCPM, soums | Leads | CPL, soums |
|---|---|---|---|---|---|---|
| Meta (feed, Reels) | CPM | 3,600,000 | 180,000 | 20,000 | 90 | 40,000 |
| Google Search | CPC | 4,000,000 | 25,000 | 160,000 | 100 | 40,000 |
| Telegram channel post | Fixed | 2,500,000 | 50,000 | 50,000 | 40 | 62,500 |
| Blogger, 3 stories | Fixed | 6,000,000 | 120,000 | 50,000 | 75 | 80,000 |
| YouTube video | CPV | 1,500,000 | 40,000 | 37,500 | 15 | 100,000 |

Two conclusions follow.

**First:** eCPM shows the price of attention. The Telegram channel and the blogger cost the same — 50,000 soums per 1,000 views. A Meta impression is 2.5 times cheaper. For reach and awareness, that matters.

**Second:** eCPM is not the price of a result. On Google Search 1,000 impressions cost 160,000 soums — eight times more than Meta. Yet the cost per lead is the same, because on search the person has already typed "English courses", so the intent is there. Switch off Google on eCPM alone and you lose the hottest audience.

## When eCPM is useful

**Judging a blogger's or channel's price.** A blogger asks for 6 million soums — is that expensive? eCPM answers: if you know the average views, you can work out a fair price yourself.

**Fair price = target eCPM × expected views ÷ 1,000**

Illustrative example: target eCPM 40,000 soums, the blogger's stories average 30,000 views, 3 stories = 90,000 views. Fair price = 40,000 × 90,000 ÷ 1,000 = **3,600,000 soums**. If they ask 6 million, you have a numerical argument for negotiation. On choosing bloggers: [influencer advertising](/en/blog/influencer-advertising-uzbekistan/).

**Choosing channels for a reach campaign.** When you need to tell many people about a new branch or a promotion, eCPM finds the cheapest pair of eyes. Watch frequency too: ten impressions to the same person make a low eCPM worthless — [ad frequency](/en/blog/ad-frequency/).

**Comparing Telegram channels.** Calculate eCPM on post views, not subscriber count. A channel with 100,000 subscribers where a post gets 8,000 views may be more expensive than a 30,000-subscriber channel with 15,000 views. More: [advertising in Telegram channels](/en/blog/buying-ads-in-telegram-channels/).

## When eCPM misleads

- **Different kinds of impressions.** A text ad in search, a video in Reels and a Telegram post view are not the same "impression". Compare eCPM between channels doing the same job: reach with reach, results with results.
- **Unverified views.** Blogger and channel statistics can be inflated. Ask for a statistics screenshot and watch the views of several posts in advance.
- **Extra costs left out.** Creative production, product sent to a blogger, agency fees — without them eCPM looks lower than it is. Put everything into "total spend".
- **Mistaking it for results.** "Low eCPM, so the ad is good" is wrong. The final decision rests on the cost per lead and per sale.

## How to calculate it in practice

One Google Sheets table is enough. Columns: channel, pricing model, total spend (including creative and other costs), impressions or views, leads, sales. Then three formulas: eCPM = spend ÷ impressions × 1,000, CPL = spend ÷ leads, cost per sale = spend ÷ sales.

Data sources:

- **Meta Ads Manager** — spend and impressions straight from the report columns.
- **Google Ads** — spend and impressions in the campaign report; search impressions are counted too, so eCPM is easy to derive.
- **Telegram channel** — the view count under the post; record it 24–48 hours after publishing, because views build up gradually.
- **Blogger** — a screenshot of stories and Reels statistics a day after publishing.

Two more technical rules. First, bring everything to one currency at one rate — if Meta is paid in dollars and the blogger in soums, convert spend at the rate on the payment date. Second, be consistent with taxes and fees — include VAT and bank fees either everywhere or nowhere, or one channel will look artificially cheaper.

Update the calculation monthly and build your own history. After three or four months you will know the "normal" eCPM range for each channel and can judge a new offer at a glance.

## Decision rules

| Situation | Decision |
|---|---|
| Low eCPM, low CPL | Scale the channel |
| Low eCPM, high CPL | Audience or offer is wrong — change targeting and creative |
| High eCPM, low CPL | High-intent audience (search) — keep it, ignore eCPM |
| High eCPM, high CPL | Renegotiate the price or stop the channel |
| A blogger's eCPM is twice that of others | Calculate a fair price and negotiate |

## Questions and answers

### How is eCPM different from CPM?

CPM is a pricing model of paying per 1,000 impressions, and the price within it. eCPM converts ads paid on any model into a cost per 1,000 impressions. For ads bought on CPM, the two are equal.

### What eCPM is normal for a Telegram channel post?

There is no universal figure: it depends on the topic, audience quality and season. Build a history from the posts you buy and compare every new channel against it.

### Is the channel with the cheapest eCPM always best?

No. eCPM only shows the price of attention. If the cheap views are not your customers, the cost per lead will rise. Decide on eCPM and CPL together.

### Should creative production costs be included in eCPM?

For a fair comparison of channels, yes. If a blogger shoots the video themselves while you commission a video for Meta, that cost should be added to Meta's spend.

## Conclusion

eCPM is a simple but powerful tool that puts ads bought in different ways on one scale. It helps you judge a blogger's or channel's price and choose reach channels, but it does not replace the cost of results. If you want to see your channels by eCPM, CPL and cost per sale in one table, book a free audit with Level Marketing.

## More on this topic

- [What is CPM: the cost of 1,000 impressions and what drives it](/en/blog/what-is-cpm/)
- [Advertising in Telegram channels: buying posts and measuring](/en/blog/buying-ads-in-telegram-channels/)
- [Influencer advertising: choosing a blogger and measuring results](/en/blog/influencer-advertising-uzbekistan/)
