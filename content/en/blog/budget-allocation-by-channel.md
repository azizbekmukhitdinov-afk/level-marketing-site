---
title: Budget allocation by channel: core, tests and the marginal rule
description: How to split a fixed ad budget across channels: core vs test share, the marginal return rule, minimum viable budget per channel and a monthly reallocation routine.
date: 2026-12-01
slug: budget-allocation-by-channel
type: article
tags: ad budget, channels, CAC, media plan, analytics
key: byudjetni-kanallarga-taqsimlash
rubric: target
---

The monthly ad budget is fixed: say, 30 million soums. The question is no longer "how much to spend" but "where to spend it". Many businesses answer it by feel: they add money to whatever channel looked good last month, or split it evenly. This article walks through a systematic way to divide a fixed budget across channels: a core and a test share, the marginal return rule, a minimum viable budget for each channel, and a monthly reallocation routine you can repeat.

## Why "split it evenly" and "follow the average" fail

The two most common approaches are an even split and giving more to the channel with the lowest average CPL. Both share the same flaw: they ignore what the **next** soum will bring.

Every ad channel has diminishing returns. The first millions reach the warmest audience: people already searching for you, who visited your site, who fit the product best. As the budget grows, the platform moves into broader and colder audiences, and each extra lead costs more. So a channel's average CPL can look great while its last 5 million is already more expensive than another channel. We look at this effect in detail in the article on [marginal CAC](/en/blog/marginal-cac/).

The second problem is lead quality. Two channels can deliver the same CPL while leads from one convert into sales twice as often. That is why the allocation criterion should, wherever possible, be the **cost per sale** rather than the cost per lead: [CAC](/en/blog/customer-acquisition-cost-cac/) by channel.

## Step 1: list the channels and their minimum viable budget

Before splitting the money, set a floor for each channel. A budget below that floor does not save money; it spends it on noise. The platform cannot learn, and you cannot draw a reliable conclusion.

For example, in Meta ads, Meta recommends roughly 50 optimisation events in a week for an ad set to exit the learning phase ([Meta Business Help Center](https://www.facebook.com/business/help/112167992830700); check the current rule). That gives a simple formula:

**Minimum weekly budget ≈ 50 × expected CPL**

If a lead costs about 30,000 soums, one ad set needs roughly 1.5 million a week, or 6.5 million a month. If you cannot afford that, the fix is to consolidate ad sets or optimise for a more frequent event, not to run the channel "a little bit". This situation is covered in the article on [Learning limited](/en/blog/meta-learning-limited/).

Other channels follow a different logic, but the question is the same: "Will we have enough data to draw a conclusion at the end of the month?"

| Channel type | Minimum budget logic | Practical sign |
|---|---|---|
| Meta lead ads | ~50 events a week per ad set | The ad set does not sit in "Learning limited" for long |
| Search ads (Google, Yandex) | Enough to last the whole day on core queries | Ads do not stop in the middle of the day |
| Posts in Telegram channels | At least 2–3 posts in one channel | No conclusions from a single post |
| Any channel | At least 30 leads in the CRM per month | Below that, the conversion rate is random |

The last row is not a hard rule but a working guideline: in a channel with 10 leads a month, one sale moves conversion by 10 percentage points, and you cannot move budget on a number like that.

If the total budget does not cover the minimums of all channels, cut the number of channels. Running three channels properly beats running five halfway.

## Step 2: the core and the test share

Split the budget into two parts:

- **Core**: channels and campaigns with proven results. This money delivers the planned leads and sales.
- **Test**: a new channel, audience, offer or format. This money is not spent on today's plan; it is spent on finding the core of the coming months.

The share depends on the stage of the business. The figures below are a starting point, not a law:

| Situation | Core | Test |
|---|---|---|
| New business, no history | 60% | 40% |
| 6–12 months of data, 1–2 proven channels | 80% | 20% |
| Stable business, several proven channels | 85–90% | 10–15% |

The minimum budget rule applies to tests too. Split 20% across four tests of 1 million each and none of them will produce a result. One or two tests a month with a proper budget is better. Each test needs a hypothesis and a success criterion written down in advance; there is a template in the article on [marketing experiments](/en/blog/marketing-experiments-ice/).

## Step 3: the marginal return rule

The core allocation rule is simple: **the next million soums goes to the channel where it buys the cheapest additional sale.** Channels are in balance when the marginal cost per sale is roughly equal across all of them.

How do you find the marginal cost? The most reliable way is budget steps: raise a channel's budget by, say, 30% for a month or two weeks and measure the extra result.

**Marginal CPL = budget increase / lead increase**

**Marginal cost per sale = marginal CPL / lead-to-sale conversion**

When you compare two periods, account for the season: growth in December may come from demand, not budget. We cover this trap in the article on [correlation vs causation](/en/blog/correlation-vs-causation/).

## Worked example: reallocating 30 million soums

Illustrative example. A service company spends 30 million soums a month: 15 million on Meta, 8 million on search ads, 4 million on Telegram channel posts and 3 million on tests. In previous months each channel's budget was raised in steps, so marginal data exists:

| Channel | Budget, soums | Leads | Average CPL | Last step | Extra leads | Marginal CPL | Lead → sale | Marginal cost per sale |
|---|---|---|---|---|---|---|---|---|
| Meta | 15 mln | 520 | 28,846 | 10 → 15 mln | +120 | 41,667 | 8% | 520,833 |
| Search | 8 mln | 170 | 47,059 | 5 → 8 mln | +45 | 66,667 | 15% | 444,444 |
| Telegram | 4 mln | 60 | 66,667 | 2 → 4 mln | +25 | 80,000 | 12% | 666,667 |

On averages, Meta has the lowest CPL and looks like the most efficient channel. The average cost per sale seems to agree: Meta 28,846 / 0.08 ≈ 360,600 soums, search 47,059 / 0.15 ≈ 313,700 soums, Telegram ≈ 555,600 soums.

But the decision is made at the margin, not on the average. The last 5 million in Meta bought each additional sale for about 521 thousand soums, while the last 3 million in search bought them for 444 thousand. The last 2 million in Telegram were the most expensive: 667 thousand soums.

The decision:

- Move 2 million from Telegram to search. Telegram stays at its minimum (2 million) because it reaches a different audience, and that needs checking before switching it off entirely.
- Meta stays at 15 million: raising it would make the next sale even more expensive, cutting it would drop relatively cheap sales.
- The test share stays at 3 million.

Next month, the marginal cost of search at 10 million is measured again. If it also rises above 520 thousand, the balance has been found and no more money moves.

An important limit: search ads capture existing demand, so their growth is capped by how many people actually search. You cannot keep adding budget forever. The roles of demand-creating and demand-capturing channels are covered in the article on [media mix basics](/en/blog/media-mix-basics/).

## The monthly reallocation routine

Reallocation is not a one-off project. It is a habit that takes an hour a month.

| When | What happens |
|---|---|
| Days 1–3 | Pull leads, sales and revenue by channel from the CRM; reconcile with spend in the ad accounts |
| Days 3–5 | Calculate average and marginal cost per sale for each channel, record test results |
| Day 5 | Decide: what moves from where, where it goes, which test graduates to the core |
| During the month | Check spend pace and lead volume once a week; step in only in an emergency |

A few rules keep the routine stable:

- **Do not move more than 20–30% of a channel's budget in a month.** Sharp changes can restart learning and spoil the marginal measurement.
- **Account for conversion lag.** With a long sales cycle, this month's leads become next month's sales. Cutting a channel before its leads close is a common mistake; see the article on [conversion lag](/en/blog/conversion-lag/).
- **Write the decision down.** One line such as "2 million from Telegram to search, reason: marginal cost 667k vs 444k" lets you compare the result with the plan next month. The format is in the article on [plan vs actual analysis](/en/blog/plan-vs-actual-analysis/).

Level Marketing works the same way: the strategy stage sets up a plan vs actual table, the optimisation stage moves budget according to the numbers, and the monthly report is presented in the client's office.

## Common mistakes

- **Looking only at platform data.** Leads in the ad account and sales in the CRM often differ; allocation should rest on CRM sales.
- **Forgetting shared costs.** If a channel needs its own creatives or its own specialist, that is part of the channel's cost.
- **Raiding the test budget.** When the plan is behind at month-end, tests get cut first. Three months later, no new channel has been found.
- **Switching a channel off after one bad week.** Daily swings on small volumes are noise. Decide on monthly data.
- **Testing a new channel below its minimum budget.** "We tried it and it didn't work" often means "we didn't give it enough money".

## Questions and answers

### If the budget is very small, should it be split across several channels?

No. If the budget only covers one channel's minimum, get stable results there first. Add a second channel only when the first runs well above its minimum.

### How much should I raise the budget to measure marginal cost?

In practice a 20–30% step works well: the difference stands out from the noise and does not break learning. Keep each step for at least two weeks, or a month if your sales cycle is long.

### Do organic channels (Instagram profile, referrals) take part in allocation?

Not in allocating the ad budget, because no money goes into them directly. But content and specialists' time are spent on them, so show them as a separate line when you plan the overall marketing budget.

### When is a test ready to join the core?

When it has run for at least a month at minimum budget, delivered a cost per sale no higher than the marginal cost of the core channels, and repeated that result in a second month.

## Conclusion

Allocating a fixed budget rests on three rules: no channel drops below its minimum viable budget, part of the money always goes to tests, and the rest goes where the next sale is cheapest. Turn that into a one-hour monthly routine and your budget will follow numbers instead of feelings. If you want to know how many sales each of your channels really brings, book a free audit with Level Marketing and we will review your budget together.

## More on this topic

- [How to plan a marketing budget: share of revenue vs goal-based](/en/blog/planning-a-marketing-budget/)
- [Media plan: what it is and how to build one, with a template](/en/blog/media-plan/)
- [Before you increase your ad budget: the "multiplying zero" trap and 7 checks](/en/blog/before-increasing-ad-budget/)
