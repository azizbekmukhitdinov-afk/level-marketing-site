---
title: Viral coefficient (K-factor): formula and calculation
description: What the viral coefficient (K-factor) is: invites × conversion formula, why K below 1 still pays, a delivery service example and how to track a referral programme.
date: 2026-11-30
slug: viral-coefficient
type: article
tags: viral coefficient, K-factor, referral programme, CAC, growth
key: virusli-koeffitsient
rubric: biznes
---

**The viral coefficient (K-factor)** is a number that shows how many new customers one existing customer brings in on average. It has two parts: how many people a customer invites and what share of those invites turns into a purchase. With K = 0.2, every 10 customers bring 2 more without any ads. Below we cover the formula, realistic values for an ordinary business and how to keep the calculation in Google Sheets.

## The formula: invites × conversion

The basic formula is the product of two factors:

**K = i × c**

- **i** is the average number of invites per customer (promo code, link, "give this to a friend" coupon);
- **c** is the share of invited people who make a first purchase.

One subtle point: i is calculated across all customers, not only those who shared. If 300 out of 1,000 customers shared and each sent the invite to 4 friends, i = 300 × 4 ÷ 1,000 = 1.2. This is where many people slip: they take "sharers sent 4 each" as i = 4 and overstate K threefold.

The second parameter is **cycle time**: the days between a customer's purchase, their invite and the friend's purchase. At the same K, a business with a 7-day cycle grows much faster than one with a 30-day cycle.

## K below 1 is normal

"Viral" implies K ≥ 1: each customer brings at least one new one and the base grows by itself. In practice, for an ordinary business (delivery, clinic, training centre, shop) K is almost always below 1. That is not a failure: even K < 1 "multiplies" every customer you get from advertising.

The multiplier formula is **1 ÷ (1 − K)**. The logic is simple: 100 customers come from ads, they bring 100 × K, those bring K times that again and so on; it is a shrinking geometric series.

| K | Multiplier 1 ÷ (1 − K) | Extra on top of 1,000 ad customers | Meaning (illustrative guide) |
|---|---|---|---|
| 0.05 | 1.05 | +53 | almost no referrals |
| 0.1 | 1.11 | +111 | noticeable but small |
| 0.2 | 1.25 | +250 | cuts CAC meaningfully |
| 0.3 | 1.43 | +429 | strong word of mouth |
| 0.5 | 2.00 | +1,000 | each ad customer becomes two |
| 1.0 and above | infinite (in theory) | the base grows by itself | usually temporary |

The thresholds in the table are not an industry norm, just an illustrative guide for decisions. Compare them with your own cohorts.

## How it differs from neighbouring terms

| Term | What it measures | When to use it |
|---|---|---|
| Viral coefficient (K) | how many new customers one customer brings | judging the economics of a referral programme |
| Referral rate | what % of customers invited someone | how visible the programme is |
| NPS | willingness to recommend (survey) | tracking service quality |
| [Viral marketing](/en/blog/viral-marketing/) | how content spreads | reach and awareness |
| [Word-of-mouth marketing](/en/blog/word-of-mouth-marketing/) | turning recommendations into a system | an ongoing process |

NPS can be high while K stays low: people like you, but there is no convenient tool to invite others (code, link, bonus). The opposite also happens: a big bonus lifts K, but the people who arrive never come back.

## Worked example: a food delivery service

**Illustrative example.** A food delivery service in Tashkent spends 30 million soums a month on ads and gets 1,000 new customers. CAC from ads = 30,000 soums — see [customer acquisition cost (CAC)](/en/blog/customer-acquisition-cost-cac/).

The service launches a referral programme: every customer gets a personal promo code in the bot, the friend gets a discount on the first order and the referrer gets a bonus. Together that costs 25,000 soums (paid only after the friend orders).

After a month:

- 30% of customers shared the code (300 people);
- each sent it to 4 friends on average: i = 300 × 4 ÷ 1,000 = 1.2;
- 12% of those who got the code placed an order: c = 0.12;
- **K = 1.2 × 0.12 = 0.144**.

The multiplier is 1 ÷ (1 − 0.144) ≈ 1.17. So 1,000 ad customers bring about 168 more along the chain. Total cost: 30,000,000 + 168 × 25,000 = 34,200,000 soums. Average CAC = 34,200,000 ÷ 1,168 ≈ **29,300 soums**, slightly cheaper than ads alone.

Next the service raises conversion: the discount is shown immediately on the first-order page and there is no code to type, because the link applies it automatically. c grows from 12% to 20%: K = 1.2 × 0.2 = 0.24, multiplier 1.32, about 316 extra customers. Cost 30,000,000 + 316 × 25,000 = 37,900,000 soums, CAC ≈ **28,800 soums**, and 1,316 customers instead of 1,000.

The lesson: the cheapest way to raise K is often not a bigger bonus but removing friction when the invite is accepted (raising c).

## The bonus ceiling: when the programme loses money

A referral programme follows one rule: **the total bonus per acquired customer must be lower than your ad CAC and lower than the customer's margin-based LTV**. In the example 25,000 < 30,000 soums, so the programme lowers average CAC. With a 40,000-soum bonus you would get more customers, but each would cost more.

The second check is the quality of referred customers. If they don't reorder, a cheap CAC is misleading. Track them as a separate cohort — see [cohort analysis](/en/blog/cohort-analysis/) and the [LTV:CAC ratio](/en/blog/ltv-to-cac-ratio/).

## How to measure it in practice

To calculate K you need to record every invite and the source of every new customer. Three options for an ordinary business:

- **Personal promo codes.** Each customer has their own code; when it is entered in the CRM or at the till, you see who referred them — see [promo codes in marketing](/en/blog/promo-codes-marketing/).
- **A Telegram bot link.** The bot gives every user a personal link with a `start` parameter; when a friend opens it, the bot records the referrer. This relies on Telegram's official [deep linking](https://core.telegram.org/bots/features#deep-linking) mechanism.
- **A question in the lead form.** "Who told you about us?" is the weakest option, but better than nothing.

A monthly sheet in Google Sheets is enough:

| Column | Example value |
|---|---|
| Monthly cohort (new customers) | 1,000 |
| Customers who shared | 300 |
| Invites sent | 1,200 |
| New customers from invites | 144 |
| i = invites ÷ cohort | 1.2 |
| c = new customers ÷ invites | 0.12 |
| K = i × c | 0.144 |
| Average cycle, days | 9 |

If you can't count invites, use the shortcut: K ≈ new customers from invites ÷ cohort. It doesn't separate i and c, but it shows the trend.

## Decision rules

- **K below 0.05**: fix the service and the offer first. If customers don't recommend you, a bonus only hides the problem.
- **Low i, high c**: people aren't sharing. Change when you ask: the best moment is right when the customer is happy with the result (order delivered, first lesson done).
- **High i, low c**: people share, but friends don't come. Simplify the offer: one tap, a clear benefit, no code to type.
- **High K but few repeat purchases**: the bonus attracts deal hunters. Tie the bonus to the second order.
- **Long cycle**: add a reminder, such as a bot message 3–5 days after the order saying "send your code to a friend".

## Common mistakes and myths

- **"If K is below 1, the programme is pointless."** No: even K = 0.2 adds 250 customers for every 1,000 from ads.
- **Counting i only among sharers.** The result is inflated several times.
- **Not comparing the bonus with CAC.** The programme "works", but each customer costs more than an ad customer.
- **Mixing channels.** Ad customers often use referral codes too. Make the code valid only for a first purchase and only for a new phone number.
- **Confusing affiliates with referrals.** Selling through bloggers or partners is a different model, covered in [affiliate programmes](/en/blog/affiliate-program-for-business/).

## Questions and answers

### Is the viral coefficient the same as word of mouth?

Word of mouth is the process; K is how you measure it. You can feel that word of mouth works, but without K you don't know how much you can afford to pay for it.

### What counts as a good K?

There is no universal norm. The practical question is different: is a referred customer cheaper than your ad CAC, and do those customers come back? If yes, investing in a higher K makes sense.

### How does K connect to advertising?

In unit economics, average CAC = (ads + bonuses) ÷ (ad customers + referred customers). The higher K is, the more you can afford to pay for ads — see [unit economics](/en/blog/unit-economics-for-small-business/).

### Does a small business need a complex system?

No. Personal promo codes and one Sheets table are enough to start. A bot and automatic tracking become useful once you have hundreds of new customers a month.

## Conclusion

The viral coefficient turns referrals from a feeling into a number: i shows the habit of sharing, c the quality of the offer, and the cycle the speed. In an ordinary business K stays below 1, but with the right bonus ceiling it becomes one of the cheapest ways to lower your ad CAC. If you want to review your referral programme together with your ad economics, book a free audit with Level Marketing.

## More on this topic

- [Word-of-mouth marketing: turning recommendations into a system](/en/blog/word-of-mouth-marketing/)
- [Customer acquisition cost (CAC): how to calculate and lower it](/en/blog/customer-acquisition-cost-cac/)
- [Water delivery marketing: subscriptions, bots and repeat orders](/en/blog/water-delivery-marketing/)
