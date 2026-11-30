---
title: Meta Reach and Frequency: reservation buying vs auction
description: How booking reach and frequency in Meta differs from the auction, what the requirements are, and when a brand actually needs it instead of auction buying.
date: 2026-12-01
slug: meta-reach-and-frequency
type: article
tags: Meta Ads, reach, frequency, brand advertising, media planning
key: reach-and-frequency
rubric: target
---

Almost all Meta advertising is bought through the auction: you set a budget and the system competes for every impression in real time. There is another route — booking reach and frequency in advance. It used to be called Reach and Frequency; in Ads Manager it now appears as the Reservation buying type. This guide covers how it differs from the auction, what it requires and which brands genuinely need it.

## How reservation buying works

In the auction the outcome is unknown in advance: CPM is one thing today and another tomorrow, and reach is only known once the campaign ends. Reservation reverses the order. You enter the audience, dates, frequency and budget, and the system returns a prediction: how many people it can reach, how many times, at what price. If you accept the prediction, Meta reserves that inventory for you.

According to Meta's developer documentation, these campaigns are meant for awareness and engagement goals, optimising for reach, ad recall lift or ThruPlay ([Meta for Developers — Reservation](https://developers.facebook.com/documentation/ads-commerce/marketing-api/reservation)). In other words it is not a tool for leads or sales — it is a way to show a brand to a set number of people a set number of times.

## Auction vs reservation: the main differences

| Criterion | Auction | Reservation |
|---|---|---|
| Price | Changes daily | Fixed when you book |
| Reach | Known afterwards | Predicted in advance |
| Frequency | Hard to control | Set in the prediction |
| Objectives | All | Mainly awareness and engagement |
| Small audience | Works | Usually not allowed |
| Pausing and edits | Any time | Limited after launch |
| Leads and sales | Core tool | Not suitable |

The second key difference is flexibility. In the auction you can stop an underperforming ad and move the budget. With a reservation most settings cannot be changed after launch, and a long pause cancels the guarantee.

## Requirements and limits

The rules below come from Meta's developer documentation ([source](https://developers.facebook.com/documentation/ads-commerce/marketing-api/reservation)); they can differ in the Ads Manager interface and by country, so check in your own account before planning a campaign:

- Default minimum audience is about 300,000 Accounts Center accounts and minimum reach 200,000. Some countries have higher thresholds.
- Only one country can be selected per reservation.
- Campaigns run 1 to 90 days by default; the exact range depends on the country.
- Predictions can be made up to 180 days before the campaign end.
- You are charged for impressions actually delivered, but by booking you agree to the proposed cost.
- If you pause a running campaign for more than 30 minutes, the delivery guarantee is void.
- Placements include Facebook and Instagram feeds, Stories, Reels, Explore and others; some only in certain combinations.

Availability is a separate question. Meta's Help Center says this buying type is for qualified advertisers and may not be available to you yet ([Meta Business Help Center](https://en-gb.facebook.com/business/help/251123081984768)). Whether it is available for an account targeting Uzbekistan cannot be known in advance: when creating a campaign, open the buying type list and try to get a prediction for your target country.

## Who needs it and who does not

Reservation makes sense when:

- **A launch is tied to a date.** A new branch opening, a product launch, an event — the right people must see the ad 3–4 times in that specific week.
- **A brand campaign targets a large audience.** A whole city or country, a job similar to TV advertising: maximum reach with controlled frequency.
- **You are telling a sequential story.** Several videos must be shown in order: problem first, then solution, then the offer.
- **The media plan must be approved upfront.** A large brand defends its budget at the start of the month with a promise of "this many people, this many times".

Reservation is not needed when:

- The main goal is leads, messages or sales. The auction with conversion optimisation is more efficient there.
- The audience is small: one district, a narrow professional segment or fewer than 300,000 people.
- The budget is small and the creatives are untested. Showing an untested video with guaranteed reach is a guaranteed way to lose money.

Small and medium businesses can control frequency inside the auction too: the Reach goal has a frequency cap, as covered in [Ad frequency](/en/blog/ad-frequency/).

## Worked example

Illustrative example. A furniture brand is opening a new showroom in Tashkent and wants adults aged 25–55 to hear about it in the 14 days before opening. The prediction shows an audience of 1.2 million accounts.

Reservation option: target 400,000 people at an average frequency of 3. Impressions needed = 400,000 × 3 = 1,200,000. At a predicted CPM of $1.50, budget = 1,200,000 ÷ 1,000 × 1.5 = $1,800. The brand knows this number upfront and can be confident the right people will see the ad three times before opening day.

Auction option: the same $1,800 under the Reach goal. At a CPM of $1.30 there are more impressions — about 1.38 million. But how the system distributes them is unknown in advance: 300,000 people at 4.6 times each, or 500,000 at 2.8. The choice is between price and predictability: the auction may be cheaper, the reservation is more predictable.

Decision rule: if the predicted reach and frequency solve a date-bound business task, reservation is worth it. If the task is "the cheaper the better", use the auction. To compare ads bought on different models on one scale, use [eCPM](/en/blog/what-is-ecpm/).

## How to measure a reservation

A reservation is not judged by CPL. The right indicators:

| Indicator | What it checks |
|---|---|
| Actual reach vs prediction | Was the guarantee met |
| Average frequency | Did it stay in the planned range |
| ThruPlays and their cost | Was the video watched, not just served |
| Branded searches and direct enquiries | Did awareness reach the business |
| Ad recall lift (if available) | Do people remember the ad |

How to read cost per view is covered in [What is CPV](/en/blog/what-is-cpv-cost-per-view/). To know how many sales a brand campaign actually added you need a control group — that is the subject of [incrementality and lift tests](/en/blog/incrementality-lift-test/).

## Preparing a reservation: checklist

A reservation is hard to fix once it starts, so everything must be ready beforehand:

- **Creatives have been tested in the auction.** Book only videos that ran for at least a week on a small budget and proved themselves on ThruPlay and CTR.
- **There is a format for each placement.** 9:16 for Reels and Stories, 4:5 for Feed. Booking with one horizontal video makes reach more expensive.
- **Ads are approved in advance.** Review can take several hours, so do not leave it for launch day.
- **The audience is not too narrow.** Every extra filter makes the minimum harder to reach and raises the price.
- **The sequence is written down.** Which video goes first, which next, and after how many exposures you move to the offer.
- **Measurement is agreed upfront.** Reach, frequency, ThruPlays and branded searches — before launch, so there is no argument over the report later.

If even one item is not done, starting with the auction is safer.

## Common mistakes

- Comparing a reservation with a lead campaign on the same criteria.
- Booking four weeks with one video: above a frequency of 3–4 the creative fatigues. Plan several videos and a sequence.
- Missing ad review before launch: with no active ad, Meta can delete the reservation.
- Pausing mid-campaign "to check something" and losing the guarantee.
- Booking late in the holiday season. On planning for high-demand months, see [December ad budget](/en/blog/december-ad-budget/).

## Questions and answers

### Can a small business in Uzbekistan use reservation buying?

Technically it depends on whether the option appears in your account and on audience size. In practice a small business's audience and budget usually fall short of the minimums, and its goal is leads or sales. In that case the auction is better.

### Is reservation more expensive than the auction?

Not always, but you often pay a premium for predictability. To compare, get predictions for both options with the same audience and dates and compare eCPM.

### What frequency should I choose?

For a familiar brand and a simple message, 1–2 times a week is enough. For a new brand or a complex offer, 3–4 times over the campaign. More than that usually means spending on a tired audience.

## Conclusion

Reservation buying is "TV for a big brand": you give up flexibility in exchange for a known price, known reach and controlled frequency. It is useful for a large, date-bound campaign; for leads and sales the auction remains the tool. If you want to know which buying type fits your task, book a free audit with Level Marketing.

## More on this topic

- [Meta bid strategies: which one should a small business pick](/en/blog/meta-bid-strategies/)
- [7 types of video ads: which one will sell your product](/en/blog/types-of-video-ads/)
- [Meta Ads reporting columns: sets for leads, messages and sales](/en/blog/meta-ads-reporting-columns/)
