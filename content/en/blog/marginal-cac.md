---
title: Marginal CAC: why the next 100 customers cost more than average
description: Marginal CAC: why extra customers cost more than the average as you scale ad budget, how to measure it with budget steps and when to stop scaling.
date: 2026-12-01
slug: marginal-cac
type: article
tags: CAC, ad budget, scaling, unit economics, analytics
key: marjinal-cac
rubric: target
---

When ads are working well, a natural thought follows: "Let's double the budget and we'll double the customers." In practice the second half almost never comes true. Average CAC still looks good, yet each additional customer costs more than the last, and past a certain point those customers lose you money. This article uses numbers to explain what marginal CAC is, how to measure it with budget steps, and when to stop scaling.

## Average CAC vs marginal CAC

Average CAC is total spend ÷ all new customers. It answers "how much does a customer cost us on average". For the basic concept, see [Customer acquisition cost (CAC): how to calculate and lower it](/en/blog/customer-acquisition-cost-cac/).

Marginal CAC answers a different question: "How many extra customers did the extra money buy?"

| Metric | Formula | Which decision it supports |
|---|---|---|
| Average CAC | Total spend ÷ total new customers | Is the business profitable overall |
| Marginal CAC | Increase in spend ÷ increase in new customers | Should we keep adding budget |

Budget decisions are always made at the margin: "do we add another 10 million or not". So they should be made with marginal CAC, not average CAC.

## Why extra customers cost more

Rising marginal CAC is not the ad specialist's mistake; it is a natural property of the market. The main reasons:

- **The most interested people come first.** On a small budget the platform shows ads to those most ready to buy. As budget grows, it reaches less interested audiences.
- **Frequency rises.** If the audience is limited (one city or a narrow niche), the same people see the ad again and again, and response drops.
- **Pricier auction slots.** To show more, the system also buys more expensive impressions.
- **Creatives wear out faster.** On a large budget the same video gets "used up" sooner.
- **The sales team gets overloaded.** More leads, same number of reps. Replies slow down and conversion falls.

The last reason is often forgotten, even though it is the easiest to fix. What to check before raising budget: [Before you increase your ad budget: the "multiplying zero" trap and 7 checks](/en/blog/before-increasing-ad-budget/).

## Worked example: a budget ladder

Illustrative example. A business raised its ad budget by 10 million soums each month while everything else (creatives, offer, sales team) stayed roughly the same. One new customer brings on average 900,000 soums of margin from the first purchase.

| Monthly budget | New customers | Average CAC | Marginal CAC | Margin minus ads |
|---|---|---|---|---|
| 20 mln | 50 | 400k | — | 25.0 mln |
| 30 mln | 65 | 462k | 667k | 28.5 mln |
| 40 mln | 75 | 533k | 1 mln | 27.5 mln |
| 50 mln | 81 | 617k | 1.67 mln | 22.9 mln |

How to read the table:

- At 50 million soums, average CAC is 617k, well below the 900k margin. Anyone who looks only at the average will say "all good, let's add more".
- But the last 10 million soums brought only 6 extra customers, at 1.67 million each. Every one of them loses 770 thousand soums.
- Profit (margin minus ads) peaks at a 30 million budget. At 40 million it dips slightly; at 50 million it drops noticeably.

The main rule follows: **even when average CAC is in the profitable zone, marginal CAC may have left it long ago.**

## The stopping rule

Keep raising the budget until marginal CAC reaches the most you can afford to pay for one customer. How you set that amount depends on the business model:

| Situation | Marginal CAC limit | Conclusion for the example |
|---|---|---|
| Few repeat purchases, tight cash flow | First-purchase margin (900k) | Stop at 30 mln |
| Repeat purchases and a cash buffer | 12-month customer margin, e.g. 1.5 mln | Up to 40 mln is fine, 50 mln is not |
| Goal is to grab the market fast | Deliberately higher, but with a deadline and cap written down in advance | Owner's decision only |

Be careful with the second row: a customer bought for 1 million soums pays back not on the first purchase but over several months. Check whether your cash can carry that: [CAC payback period: how many months to earn back a customer](/en/blog/cac-payback-period/). To compare against lifetime value: [LTV:CAC ratio: calculating it on margin and what 3:1 means](/en/blog/ltv-to-cac-ratio/). To calculate first-purchase margin correctly: [Unit economics: how to know how much you can pay for ads](/en/blog/unit-economics-for-small-business/).

## How to measure marginal CAC: budget steps

You can't read marginal CAC straight off a report; you measure it with an experiment. A simple routine:

- **1.** Run at a stable budget for at least two weeks and record the baseline: spend, leads, sales in the CRM.
- **2.** Raise the budget by one noticeable but not drastic step, say 20–30%. Very large jumps can disrupt the ad platforms' optimisation; check the current rules in the platform's help centre.
- **3.** Hold the new level for at least another two weeks. Don't change creatives, offer or sales team during that time, or you won't know what made the difference.
- **4.** Count sales with conversion lag in mind: attribute leads from the step to that step even if the deal closed later.
- **5.** Marginal CAC = (new spend − baseline spend) ÷ (new customers − baseline customers).
- **6.** If the result is below your limit, take the next step. If it is close or above, stop and work on lowering marginal CAC.

Allow for noise. With 10–15 extra customers per step, chance can easily double or halve the result. In that case lengthen the step or compare the same weekdays. Seasonality distorts the picture too: growth in late December or the week before a holiday may come from demand, not budget.

## Early signal: marginal CPL and lead quality

Sales arrive with a delay, so take the first signal from leads. In the illustrative example above, leads went 500 → 700 → 850 → 960. Marginal CPL (the cost of an extra lead) rose to 50k, 67k and 91k soums, while average CPL only climbed from 40k to 52k.

Even more important is the quality of the extra leads. At baseline 10% of leads turned into sales; of the extra leads in the last step, only 5.5% did. So as budget grows, leads don't just get more expensive, they also sell worse. That's why marginal CPL should always be tracked together with a quality tag in the CRM.

## How to lower marginal CAC

Once you hit the limit, you need to "shift the curve" before adding more budget:

- **New audiences and regions.** If frequency in Tashkent is high, run a separate campaign for the regions.
- **New creatives.** Fatigued ads push marginal CAC up fast. A new angle or format is the quickest lever.
- **A new channel.** When one channel hits its limit, the first customers in another may be much cheaper. To compare channels properly: [CAC by channel: how to allocate shared costs](/en/blog/cac-by-channel/).
- **A stronger offer.** A guarantee, instalments or a bundle can move colder audiences too.
- **Sales capacity.** Replying to leads within 30 minutes and adding a rep sometimes gives more than any ad tweak.

To find which funnel step is cheapest to improve, use the sensitivity table in [Funnel math: from a revenue goal back to your ad budget](/en/blog/funnel-math-from-revenue-goal/).

## Common mistakes

- Deciding on budget increases by average CAC or average ROAS.
- Changing creative, offer and price at the same time as budget.
- Counting leads in the ad account and not waiting for CRM sales.
- Drawing conclusions from a single week of data.
- Slashing the budget sharply on hitting the limit: often stepping back one level is enough.

## Questions and answers

### Can I calculate marginal CAC from monthly reports?

Only roughly. If budget was the only thing that changed between two months, dividing the differences shows the direction. But usually seasons, creatives and prices change between months too, so a reliable number needs planned budget steps.

### Does marginal CAC matter on a small budget?

Yes, especially for a business in a narrow niche or a single city. With a small audience the limit arrives quickly, sometimes after just a few million soums a month.

### Can marginal CAC be lower than average?

It can, but rarely: for example, when the budget was so small that the ad system lacked data to optimise. Then raising the budget improves efficiency, but also only up to a point.

### What should I ask an agency that proposes raising the budget?

Ask how much each additional customer cost during the last budget increase, based on CRM sales rather than ad-account leads. If the answer has no marginal number, suggest running one controlled step first.

## Conclusion

Average CAC tells you whether the business is profitable; marginal CAC tells you where to stop the budget. Raise budget in steps, calculate marginal CAC from CRM sales after each one, and compare it with your margin-based limit. When you hit the limit, change creatives, audiences, channels and the sales step rather than the amount. If you want to know at what point your budget starts working for nothing, book a free audit with Level Marketing.

## More on this topic

- [Before you increase your ad budget: the "multiplying zero" trap and 7 checks](/en/blog/before-increasing-ad-budget/)
- [Customer acquisition cost (CAC): how to calculate and lower it](/en/blog/customer-acquisition-cost-cac/)
- [LTV:CAC ratio: calculating it on margin and what 3:1 means](/en/blog/ltv-to-cac-ratio/)
