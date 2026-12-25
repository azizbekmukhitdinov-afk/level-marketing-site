---
title: What is an RTB auction: how one ad impression is sold
description: RTB auctions explained: the steps of real-time bidding, first-price versus second-price rules, an example in soum and how to work out your maximum bid.
date: 2026-12-25
slug: what-is-an-rtb-auction
type: article
tags: RTB, ad auction, programmatic advertising, bidding
key: rtb-auksion-nima
rubric: target
cohort: biz
---

An RTB (real-time bidding) auction is a way of selling advertising in which a single impression is auctioned automatically while a user's page is loading. Advertisers' systems send bids for that slot and the winner's ad appears almost instantly. The person browsing never notices the sale taking place.

## The stages of an RTB auction

Every impression follows the same chain: request, evaluation, bid, winner and display. The open industry standard is IAB Tech Lab's OpenRTB protocol, where the auction type is set in the `at` field and the maximum response time in milliseconds in `tmax` ([OpenRTB 2.6](https://github.com/InteractiveAdvertisingBureau/openrtb2.x/blob/main/2.6.md)).

| Step | What happens |
|---|---|
| 1. Request | The site sends the slot size and general data |
| 2. Evaluation | The buying system checks whether this person suits you |
| 3. Bid | If so, it returns a price and an ad |
| 4. Winner | The exchange compares the offers |
| 5. Display | The ad is shown and the result recorded |

A response that arrives late does not take part.

## First-price and second-price auctions

In a first-price auction the winner pays the amount they bid; under second-price logic they pay roughly the second-highest bid. OpenRTB allows for both, so ask which one your platform uses.

| Bids per 1,000 impressions (illustrative) | A: 30,000 | B: 24,000 | C: 18,000 soum |
|---|---|---|---|
| First price | A pays 30,000 | — | — |
| Second price | A pays just above 24,000 | — | — |

With first price, an inflated bid turns straight into spend, so set your ceiling from the result you need.

## Does the highest bid always win?

Not always. Many ad platforms also weigh ad quality and the likelihood of a response. On a classic exchange price is the main criterion, but the publisher's floor price and category restrictions still apply. For a related idea in search, read about [cost per click](/en/blog/what-is-cpc/).

## From Level Marketing's experience: watch the lead cost, not the bid

Level Marketing has worked in Tashkent for three years and is trusted by more than 30 brands. Our daily work is mostly the Meta auction, which is not an RTB exchange, yet the lesson carries over: auction prices move, while a business cares about what one customer costs.

In our ad accounts a Tashkent-only audience is dearer than a country-wide one in most niches: a tools store pays $0.68 per lead against $0.45, and courses $1.58 against $0.55. Medicine is the exception. We advise splitting geography into separate groups and setting a limit for each from its own results instead of trusting one blended average. Our work with an electronics store is shown in [this public case](/en/blog/case-icomfort/).

To have your account reviewed, [request a free audit](/en/request/).

## How to work out a maximum bid

Calculate backwards. Maximum CPM = acceptable cost per enquiry × enquiries per impression × 1,000. Illustrative example:

| Input | Value |
|---|---|
| Acceptable cost per enquiry | 40,000 soum |
| Click-through rate | 0.5% |
| Website conversion to enquiry | 4% |
| Enquiries per impression | 0.02% |
| Maximum CPM | 40,000 × 0.0002 × 1,000 = 8,000 soum |

If the volume you need costs more on the exchange, improve the ad, landing page or offer before raising the bid.

## Are RTB and programmatic the same thing?

RTB is one form of programmatic buying, not all of it. Deals at an agreed price can run without an auction; the wider picture is in our article on [programmatic advertising](/en/blog/what-is-programmatic-advertising/). The role of each channel is planned through the [media mix](/en/blog/media-mix-basics/).

## What to check in the report

- the share of auctions won and the average CPM paid;
- the sites and apps where ads appeared;
- viewability and frequency;
- behaviour after the click and enquiry quality.

## What moves the price

The same slot does not always cost the same. The number of competitors, the season, the format, the position on the page and how narrow the audience is all change it. Before holidays and big sales more advertisers may join, making impressions dearer. So do not carry last month's price into next month unchecked: leave a reserve and recalculate after the first week.

| Symptom | Possible cause | First step |
|---|---|---|
| Few impressions | Low bid or narrow audience | Widen geography or formats |
| Impressions but no clicks | The ad does not interest people | Test a new banner |
| Clicks but no enquiries | Slow page or unclear offer | Open the page on a phone |

## Spreading the budget over the month

Bidding behaves differently across the day and week, so do not let a month's money go in a few days. Divide the budget by the number of days and set a daily limit: 9,000,000 soum over 30 days is 300,000 soum a day (illustrative). Then watch when enquiries arrive, and do not switch hours off before enough data has built up.

## Questions and answers

### Does a person place the bids?

No, a system bids on each impression. You set the goal, the price ceiling and the restrictions.

### Why is my budget not being spent?

Usually the bid is below the market, the audience is too narrow or the creative does not meet site requirements. Change one setting at a time.

### Will the largest bid always win?

No. Floor prices, category blocks, frequency caps and platform rules all matter.

### Does a small business need RTB?

Usually not directly, since social and search accounts run their own auctions. It becomes useful when you need broad display reach.

## In short

An RTB auction sells every impression separately. Your job is to calculate what one is worth from your acceptable cost per enquiry and to see where your ads run. A [free audit](/en/request/) is a good place to start.

## More on this topic

- [What is programmatic advertising: how it works, who needs it](/en/blog/what-is-programmatic-advertising/)
- [What is CPM: the cost of 1,000 impressions and what drives it](/en/blog/what-is-cpm/)
- [Ad frequency: how many times should one person see your ad?](/en/blog/ad-frequency/)
