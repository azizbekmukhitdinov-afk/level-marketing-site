---
title: Checking a Telegram channel before ads: ERR, bots and real price
description: How to vet a Telegram channel before buying an ad post: the view curve, ERR, fake views, subscriber spikes, the price of 1,000 real views and a test post.
date: 2026-12-01
slug: checking-a-telegram-channel-before-ads
type: article
tags: Telegram, advertising, channel vetting, ERR, ad posts
key: reklama-oldidan-kanalni-tekshirish
rubric: target
---

When you buy an ad post in a Telegram channel, you are not paying for a subscriber count. You are paying for living people who will see the post. A channel can boast 100,000 subscribers while half of them are bots or long-dormant accounts. This article walks through a 20–30 minute check worth doing before you pay: the view curve, ERR, subscriber spikes, the price of 1,000 real views and your first test post.

## What to ask the admin for

Only admins can see channel statistics, and Telegram enables them for channels above a certain size ([core.telegram.org/api/stats](https://core.telegram.org/api/stats)). So the data has to come from the admin. Screenshots are easy to edit, so ask for a screen recording (video) showing:

- **Overview statistics** for the last 30 days: subscribers, average views, shares, and the share of subscribers with notifications enabled.
- The **follower growth** chart and the **new followers by source** chart.
- The **languages** chart, to see whether the audience reads in Uzbek or Russian.
- The view graph of **one recent post** (every post has its own statistics).
- Links to **past ad posts** and, if possible, contacts of previous advertisers.

If the admin refuses to show this, you already have your answer. The basic steps of choosing a channel and preparing the post are in [Advertising in Telegram channels: buying posts and measuring](/en/blog/buying-ads-in-telegram-channels/); here we go deeper into vetting.

## The view curve: organic versus fake

The eye icon under every post is public. If you write down the views of 2–3 day old posts a few times, a couple of hours apart, the shape of the curve tells you a lot.

| Signal | Usually in a living channel | Often with fake views |
|---|---|---|
| First hours | Fast growth, then slowing | A big chunk in one minute, or "steps" |
| Following days | Slow but still growing | Stops; the number "freezes" |
| Difference between posts | Interesting posts get more, dull ones less | Almost identical numbers on every post |
| Reactions and shares | In proportion to views | Many views, almost no reactions |
| Old posts | Keep adding slowly for weeks | Never change |

Note that these are general signals, not exact norms. One signal is not enough; suspicion grows when two or three show up together. In a news channel, fast growth in the first hour is normal, while a slow-read expert channel will show a flatter curve.

## ERR and engagement

Two formulas are enough:

| Metric | Formula | What it shows |
|---|---|---|
| ERR | Average 24-hour views ÷ subscribers × 100% | What share of subscribers sees a post |
| Engagement | (reactions + shares + comments) ÷ views × 100% | What share of viewers takes an action |

Calculate ERR over the last 20–30 posts and look at ad posts separately. Do not look for a universal "good ERR": it depends on the topic, the channel's age and its size. Compare 4–5 channels on the same topic; if one has an ERR 2–3 times higher or lower than the others, ask why. A very high ERR with few reactions may point to bought views. All the metrics are explained in [Telegram channel statistics: how to read them and report monthly](/en/blog/telegram-channel-statistics/).

Another useful number in the statistics is the share of subscribers with notifications on. It shows people who genuinely wait for and read the channel, and it is harder to fake.

## Subscriber spikes and sources

A few thousand new subscribers in one day is not bad in itself: the channel may have advertised elsewhere. The question is where they came from.

- **The spike shows up in the sources chart** (invite link, another channel, search): normal, especially if ERR rose on those days too.
- **There is a spike, the source is unclear, and ERR dropped**: low-quality or bot subscribers were added.
- **A big outflow in the days after the spike**: subscribers were gathered artificially or through a dishonest giveaway.

How to calculate growth rate and spot bots is covered in [Follower growth rate: formula, net growth and signs of bots](/en/blog/follower-growth-rate/).

## Ad load and placement terms

Even a clean channel will not help if it carries too many ads: your post gets lost among the others. Scroll through the last 7 days and note:

- **Ad posts per day.** There is a big difference between 1–2 ads a day and 5–6: in the second case subscribers have learned to scroll past ads.
- **ERR of ad posts.** Compare how much less ad posts are viewed than regular posts. If the gap is more than twofold, the audience is tired of ads.
- **Placement format.** Agree in writing how long the post stays at the top of the feed and when it will be deleted. For a post removed after 24 hours, calculate expected views over 24 hours as well.
- **Posting time.** Using the active hours chart in the statistics, ask for the post to go out when the audience is most active.

Keep these terms in the chat history: if the result comes in below what was promised, they give you grounds to ask for a discount or a repeat placement.

## The price of 1,000 real views

Comparing channels by subscriber count is a mistake. The right measure is the price of 1,000 real, relevant views, essentially [CPM](/en/blog/what-is-cpm/) adapted for Telegram.

Formula: **post price ÷ (expected real views × share of relevant audience) × 1,000**.

**Illustrative example.** An IELTS education centre in Tashkent is choosing between three channels:

| Channel | Subscribers | Post price | 24-hour views | Suspicious share | Relevant audience | Price per 1,000 relevant views |
|---|---|---|---|---|---|---|
| A: general city channel | 120,000 | 1,800,000 soums | 9,600 | 30% | 60% | ≈ 446,000 soums |
| B: student channel | 45,000 | 900,000 soums | 8,100 | 5% | 80% | ≈ 146,000 soums |
| C: English tips | 20,000 | 500,000 soums | 5,000 | 0% | 50% | ≈ 200,000 soums |

The maths for channel B: 8,100 × 0.95 ≈ 7,700 real views, 80% of which are relevant, about 6,160. 900,000 ÷ 6,160 × 1,000 ≈ 146,000 soums. The biggest channel, A, turned out to be the most expensive, even though it looked cheapest per subscriber.

## The test post: start small

Before buying a large package in one channel, buy one test post and measure it:

1. Separate tracking for each channel: an invite link, [UTM tags](/en/blog/utm-tags/) or its own promo code.
2. A call to action that leads to a lead form or a bot link, not a code word in the comments.
3. Record views, clicks and leads for 48 hours.
4. Compare the result with a threshold you set in advance.

**The illustrative example continued.** The centre ran a test post in channel B: in 48 hours it got 7,900 views, 96 clicks to the bot, 23 leads and 5 enrolments. Cost per lead was 900,000 ÷ 23 ≈ 39,000 soums, and per enrolled student 180,000 soums. The centre's threshold was 60,000 soums per lead, so it agreed two more posts with channel B, each with a new creative.

Decision rules:

| Result | Decision |
|---|---|
| Cost per lead below the threshold | 2–3 more posts, a new creative each time |
| Cost per lead 1–1.5 times the threshold | Change the copy and offer, run one more test |
| Real views below 70% of what was promised | Ask for a discount or a repeat placement |
| No leads in two tests | Drop the channel from the list |

## Common mistakes

- **Accepting statistics as screenshots.** Ask for a video or a live walkthrough.
- **Looking at ERR alone.** Bought views make ERR look good too; read it together with reactions, shares and the curve.
- **Giving the whole budget to one channel.** Test at least three.
- **Not adapting the post to the channel's style.** An ad that sounds very different from the channel's usual tone gets read less.
- **Posting without measurement.** Without a tracked link you cannot tell which channel worked.

## Questions and answers

### What if the admin will not show the statistics?

Use public data: views under posts, how they change over a few days, and reactions. But do not pay a significant amount to a channel without statistics.

### Can I trust third-party analytics services?

They collect public data and are handy for spotting trends, but they do not replace the admin's statistics. Their counting methods differ, so pick one service and compare every channel in it.

### How does this compare with Telegram Ads?

Telegram Ads is the official platform with its own rules. We compared the two options in [Advertising on Telegram: Telegram Ads or channel placements](/en/blog/telegram-advertising/).

### How many channels should I check?

Start with 10–15 candidates. After vetting, usually 3–5 remain, and 1–2 of those work in testing.

## Conclusion

Vetting before you advertise takes half an hour and protects you from wasted spend. Ask for statistics on video, read the view curve and ERR together, compare the price of 1,000 real, relevant views, and always start with a small test post. If you want to put your Telegram advertising in order, book a free audit with Level Marketing and we will review your channel list and results together.

## More on this topic

- [Advertising in Telegram channels: buying posts and measuring](/en/blog/buying-ads-in-telegram-channels/)
- [What is CPM: the cost of 1,000 impressions and what drives it](/en/blog/what-is-cpm/)
- [UTM tags: how to know where every customer came from](/en/blog/utm-tags/)
