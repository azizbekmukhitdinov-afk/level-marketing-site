---
title: CAC by channel: how to allocate shared costs
description: Customer acquisition cost per channel: allocating salaries, content and agency fees, paid vs blended CAC, organic and referral channels, with a monthly table example.
date: 2026-12-01
slug: cac-by-channel
type: article
tags: CAC, marketing analytics, ad channels, unit economics
key: kanallar-kesimida-cac
rubric: biznes
---

"A customer from Instagram costs us 330 thousand soums" is something we hear a lot. Usually that number only contains the ad-account spend, while content, specialist salaries, the agency fee and the sales team stay out of the picture. As a result, the "cheap" channel can turn out to be the most expensive one. Using a monthly table, this article shows how to calculate CAC for each channel including shared costs, how paid CAC differs from blended CAC, and how to value organic channels.

## The three layers of CAC

Customer acquisition cost (CAC) is acquisition spend for a period ÷ new customers in the same period. For the basic concept, see [Customer acquisition cost (CAC): how to calculate and lower it](/en/blog/customer-acquisition-cost-cac/). When you work by channel, separate three layers.

| Layer | What it includes | Which question it answers |
|---|---|---|
| Paid (media) CAC | Only money paid into the ad account | Which campaign works better inside a platform |
| Marketing CAC | Media + content + specialists + agency + tools | What marketing itself spends per customer |
| Fully loaded CAC | Marketing CAC + sales team costs | What the business pays in total for a new customer |

All three numbers are correct; they just answer different questions. The mistake is mixing them up, for example comparing paid CAC with customer margin and concluding that "everything is profitable".

## How to allocate shared costs

Shared costs don't belong to one channel. To split them, you pick one logical "key" for each cost type. The main thing is to choose the key once and keep it for at least a year. Otherwise month-to-month differences come from the method, not the business.

| Cost | Suggested key | Why this one |
|---|---|---|
| Content production (Reels, design, shoots) | Across channels that use the content, by share of materials used | Whoever the content works for pays for it |
| Agency or ad specialist fee | Across paid channels, by share of media spend | Workload usually scales with budget |
| Sales team salaries | By number of leads | Reps' time goes into leads, not just sales |
| CRM, telephony, tools | By number of leads | Every lead takes up space in the system |
| Referral rewards, promo-code discounts | Directly to their own channel | This is that channel's price |

Splitting sales salaries by leads rather than by sales is the key point. If one channel brings many low-quality leads, it eats most of the reps' time. Split by sales, and that cost "hides" inside the good channels.

## A monthly table for five channels

Illustrative example. A service business acquires customers through five channels in a month. Total cost is 70 million soums: media 37 million (Meta 20, Google search 8, paid posts in Telegram channels 6, referral rewards 3), content 9 million (split evenly between Meta ads and organic Instagram), agency fee 8 million (across paid channels by media share), sales salaries 15 million and tools 1 million (both by leads).

| Channel | Leads | New customers | Media | Allocated | Total cost | Paid CAC | Full CAC |
|---|---|---|---|---|---|---|---|
| Meta ads | 600 | 60 | 20 mln | 18.8 mln | 38.8 mln | 333k | 647k |
| Google search | 150 | 25 | 8 mln | 4.3 mln | 12.3 mln | 320k | 492k |
| Telegram posts | 100 | 10 | 6 mln | 3.0 mln | 9.0 mln | 600k | 900k |
| Organic Instagram | 80 | 15 | 0 | 5.78 mln | 5.78 mln | 0 | 385k |
| Referrals | 70 | 20 | 3 mln | 1.12 mln | 4.12 mln | 150k | 206k |
| Total | 1,000 | 130 | 37 mln | 33 mln | 70 mln | 285k | 538k |

What the table shows:

- **Meta and Google are almost equal on paid CAC** (333k and 320k), but full CAC differs a lot (647k and 492k). The reason: Meta gives one customer per 10 leads, Google one per 6. Reps spend more time on Meta leads.
- **Organic is not "free".** Counting content and rep time, one organic customer costs 385 thousand soums.
- **Referrals are the cheapest channel,** but the volume is small and can't be scaled quickly.
- **Telegram posts are the most expensive.** That doesn't mean switching the channel off right away: first check the post format and the choice of channels.
- **Blended paid CAC (285k) is almost half of blended full CAC (538k).** If the owner only sees the first number, marketing looks much more profitable than it is.

## Blended CAC vs channel CAC: which to trust

Channel CAC depends on attribution, that is, how you decide where a customer came from. In practice a person sees an Instagram ad, visits the profile, asks a friend and finally searches your name on Google and calls. Google search then gets credit for a customer it didn't bring. More on the models: [Attribution models: from last click to data-driven](/en/blog/attribution-models/).

So track two numbers together:

- **Blended CAC**: all acquisition costs ÷ all new customers. It doesn't depend on attribution and is the most reliable number at business level. Its revenue-side twin is the [Marketing efficiency ratio (MER): blended ROAS explained](/en/blog/marketing-efficiency-ratio-mer/).
- **Channel CAC**: for comparing channels with each other. Treat it as a direction, not a precise answer.

Decision rule: if channel CACs improve after you switch a channel off but blended CAC gets worse, the channel you cut was helping the others.

## How to count organic and referral channels

These channels have no ad account, so the source is recorded in the CRM by hand. Three rules:

- **A mandatory "How did you hear about us?" field.** Use a fixed list of answers (Instagram ad, Instagram profile, Google, friend's recommendation and so on), not free text.
- **Record the full price of a referral:** the reward, the discount, any gift and the time spent handing them out. How to design the programme: [Referral program rewards: sizing, tracking and fraud rules](/en/blog/referral-program-rewards/).
- **Split organic content costs between channels.** If one Reel runs both as an ad and on the profile, its cost lands on both channels.

If more than 20% of "How did you hear about us?" answers are "don't remember" or blank, channel CACs are unreliable. Fix data quality first, then draw conclusions.

## What to compare CAC with

CAC on its own is neither good nor bad. It gains meaning when compared with the margin a customer brings. Two main checks:

- **LTV:CAC ratio.** How many times a customer's lifetime margin exceeds CAC. In detail: [LTV:CAC ratio: calculating it on margin and what 3:1 means](/en/blog/ltv-to-cac-ratio/).
- **Payback period.** How many months a customer takes to return their cost. For cash flow this often matters more than LTV.

If customer quality differs by channel (for example, referred customers buy again more often), calculate LTV per channel. Otherwise a channel with cheap but one-off customers gets overrated.

## Monthly routine for channel CAC

- **1.** After the month closes, pull all acquisition costs from accounting and ad accounts into one sheet.
- **2.** Export leads and new customers per channel from the CRM (excluding repeat buyers).
- **3.** Allocate shared costs using the agreed keys.
- **4.** Calculate paid and full CAC per channel and blended CAC for the business.
- **5.** Compare with the last three months: the trend matters, not a one-month jump.
- **6.** Write down one decision: which channel gets more budget and what to check in which.

Numbers without a decision just become an archive, so the sheet should always end with a "what we do next month" line.

## Common mistakes

- Leaving the agency or specialist fee out of CAC.
- Splitting sales salaries by sales and making a low-quality channel look "cheap".
- Counting repeat purchases as new customers.
- Changing the allocation key every month.
- Cutting a channel based on its own CAC without checking blended CAC.
- Drawing firm conclusions from one month of small numbers (10 customers).

## Questions and answers

### Do I have to include sales team costs in CAC?

For comparing channels and understanding business economics, yes, in fully loaded CAC. For judging the marketing team's work, marketing CAC is enough. The key is to label clearly in the report which layer is shown.

### Can I trust CAC if a channel brings 5–10 customers a month?

Not a single month's number; chance has too much influence. Judge such channels on a 2–3 month total, or look at intermediate metrics (CPL, share of qualified leads) alongside CAC.

### Where should brand advertising and image content go?

If it doesn't bring leads directly into a channel, put it on a separate "brand" line and include it only in blended CAC. Forcing it onto channels breaks their comparability.

### Which CAC should the owner see?

Both: blended full CAC as the main business number, and the per-channel table for decisions. A report with paid CAC only flatters the result.

## Conclusion

CAC by channel shouldn't stop at ad-account spend. Allocate shared costs with fixed keys, separate paid, marketing and fully loaded CAC, record the cost of organic and referral channels, and check channel numbers against blended CAC. Only then can you really move budget towards cheaper channels. If you'd like us to check your numbers, book a free audit with Level Marketing.

## More on this topic

- [Customer acquisition cost (CAC): how to calculate and lower it](/en/blog/customer-acquisition-cost-cac/)
- [CAC payback period: how many months to earn back a customer](/en/blog/cac-payback-period/)
- [Marketing efficiency ratio (MER): blended ROAS explained](/en/blog/marketing-efficiency-ratio-mer/)
