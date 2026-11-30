---
title: Marketing benchmarks: build your own from your history
description: What a marketing benchmark is, why someone else's average CTR or CPL is a weak guide, and how to build your own from history with medians and quartiles, plus an example.
date: 2026-11-30
slug: marketing-benchmarks
type: article
tags: benchmarks, CPL, CTR, marketing analytics, ad reporting
key: benchmark-nima
rubric: biznes
---

A **benchmark** is the reference point you compare a metric against — the number that answers "our cost per lead is 45,000 soums: is that good or bad?" Many business owners take that reference from the internet ("average CTR in our industry") or from a friend's ad results. This article explains why someone else's average is a weak guide and how to build a reliable benchmark from your own history.

## Types of benchmarks

| Type | Where it comes from | Strength | Weakness |
|---|---|---|---|
| External "industry average" | Articles, reports, platform overviews | A starting point when you have no history | Different market, order value and lead definition |
| Friends' and competitors' numbers | Conversations, chats | Close to your market | Impossible to verify; people quote their best months |
| Internal historical | Your own ad account and CRM | Your offer, audience and measurement | Needs at least 6 months of clean data |
| Internal cross-channel | Meta vs Google, Tashkent vs regions | Shows where to move budget | Channels play different roles in the funnel |
| Target from unit economics | Margin, order value, sales conversion | Gives a money limit | Does not show what is "normal" for you |

The most useful pair is an internal historical benchmark (what is normal for us) plus a target from unit economics (what we can afford to pay).

## Why someone else's average CTR and CPL is a weak guide

### Different order value, different economics

Illustrative example: a 40,000-soum cost per lead is excellent for a dental implant worth 3 million soums and ruinous for a 35,000-soum coffee delivery. An "average CPL" hides that difference. More on the metric itself: [cost per lead (CPL)](/en/blog/cost-per-lead-cpl-how-to-lower/).

### Everyone counts leads differently

In one business a lead is a lead form with a phone number, in another it is a first message on Telegram, in a third it is a real phone call. Three different things are compared under one name.

### Averages hide the distribution

"Average CTR 1.2%" does not mean everyone gets 1.2%. A few very strong campaigns pull the average up while most sit below it. The median and the range in which "normal" results fall matter more than the mean. How to read CTR: [what is CTR](/en/blog/what-is-ctr/).

### Geography, season and date

Tashkent and the regions, December and August, last year and this year — auction prices differ in each. A figure from a foreign report two years old says almost nothing about today's Uzbek market. For a general sense of local prices, see [paid ads cost in Uzbekistan](/en/blog/paid-ads-cost-in-uzbekistan/).

### Who publishes the numbers

People share their good results, not their failures. Averages from public sources tend to skew towards the best cases.

## Building your own benchmark: 5 steps

- **1.** Pick the metrics: CTR, cost per click, CPL, share of qualified leads, lead-to-sale rate, customer acquisition cost. On the last one: [customer acquisition cost (CAC)](/en/blog/customer-acquisition-cost-cac/).
- **2.** Collect monthly data for the last 6–12 months by channel: spend and clicks from the ad account, leads and sales from the CRM.
- **3.** Clean the data: flag weeks with broken tracking, test campaigns and months with big promotions.
- **4.** For each metric, calculate the median, lower quartile (Q1) and upper quartile (Q3).
- **5.** Set zones, and look at seasonal months separately.

Google Sheets formulas (B2:B13 holds 12 monthly values):

| What | Formula |
|---|---|
| Median | =MEDIAN(B2:B13) |
| Lower quartile (Q1) | =QUARTILE(B2:B13,1) |
| Upper quartile (Q3) | =QUARTILE(B2:B13,3) |
| Outlier threshold | =Q3+1.5*(Q3-Q1) |

## Illustrative example: a benchmark from 12 months of CPL

Illustrative example. A training centre's monthly CPL on Meta ads (thousand soums): 38, 42, 35, 51, 47, 40, 44, 39, 62, 45, 41, 48.

- Mean: 44.3 thousand soums.
- Median: 43 thousand soums.
- Q1: 39.75 thousand, Q3: 47.25 thousand soums.
- Interquartile range: 7.5 thousand. Outlier threshold: 47.25 + 1.5 × 7.5 ≈ 58.5 thousand soums.

Now the zones:

| Zone | CPL (thousand soums) | What to do |
|---|---|---|
| Green | below 39.75 | Record what worked and repeat it |
| Normal | 39.75–47.25 | Continue with the plan |
| Yellow | 47.25–58.5 | Check the creative, audience and website |
| Red | above 58.5 | Find the cause now: tracking, auction or offer |

The 62,000-soum month falls into the red zone. If it is the season when competition rises before the academic year starts, next year that month gets its own seasonal benchmark. If the cause was a tracking error, the month is excluded from the calculation.

Note: had this centre read an article saying "the industry average CPL is 25,000", it might have concluded it was doing badly. In fact its own history is stable, and the next step may be to improve not CPL but the lead-to-sale rate.

## A benchmark is not a target

A benchmark shows what is normal for you. A target shows what you can afford to pay, and it comes from unit economics.

Continuing the illustrative example: a course costs 1.2 million soums with a 40% gross margin, so each sale leaves 480,000 soums. Lead-to-sale rate is 15%. Break-even CPL = 480,000 × 15% = 72,000 soums. The 43,000 median sits well below that limit, so there is room to scale advertising. The full calculation is in [unit economics](/en/blog/unit-economics-for-small-business/).

Rule: if your benchmark is close to the break-even limit, the problem is not the ads but the economics — price, margin or the sales team.

## How to show benchmarks in a monthly report

A benchmark only works if it appears in the report every month. Three numbers next to each key metric are enough:

| Metric | This month | Median (12 months) | Zone | Comment |
|---|---|---|---|---|
| CPL, thousand soums | 46 | 43 | Normal | New creatives in testing |
| Share of qualified leads | 58% | 64% | Yellow | Audience was broadened |
| Lead-to-sale rate | 16% | 15% | Normal | No change |

A table like this moves the discussion from "is this number good?" to "what changed and what are we doing about it?". Every row in the yellow or red zone gets a specific action and an owner. The figures in the table are an illustrative example.

## When an external benchmark helps

- **A new business with no history.** As a rough guide for the first 1–2 months; then replace it with your own data.
- **Checking your tracking.** A 15% CTR or a 2,000-soum lead is not a "miracle" but most likely a measurement error or bot traffic.
- **Choosing a channel.** For a rough budget estimate before launching a new channel where you have no data.

## Common mistakes

- Using the mean instead of the median: one bad month distorts the whole norm.
- Mixing channels in one benchmark: search and social ads have naturally different lead costs.
- Never updating the benchmark: recalculate it every quarter over the last 12 months.
- Panicking over small swings: 5–10% month-to-month variation is normal. To check whether a difference is real or random, use the method in [statistical significance](/en/blog/statistical-significance/).
- Benchmarking only ad metrics: CPL without lead-to-sale rate and response speed is half the truth.

## Questions and answers

### How much history do I need for a benchmark?

Ideally 12 months, so seasonality is visible too. Six months is the minimum. With less, work with weekly data and set wider zones.

### How can I find out a competitor's results?

There is no reliable way, and you do not need one: a competitor's order value, margin and sales team are not yours. Comparing against your own unit economics is far more useful.

### Can a benchmark be written into an agency contract as a KPI?

Yes. An internal historical benchmark is a good basis for contract KPIs because it comes from your real situation rather than a number from the internet.

### Which metric should get a benchmark first?

CPL and lead-to-sale rate. Together they give customer acquisition cost — the pair closest to money.

## Conclusion

Someone else's average CTR or CPL comes from another market, another order value and another lead definition, and tells you almost nothing. Build a benchmark from 6–12 months of your own history with medians and quartiles, derive a target from unit economics, and refresh the norm every quarter. Level Marketing presents a monthly report in the client's office, comparing results with the plan and with previous periods. To define your own norm, book a free audit.

## More on this topic

- [Unit economics: how to know how much you can pay for ads](/en/blog/unit-economics-for-small-business/)
- [What is a KPI? Key metrics for marketing and sales](/en/blog/what-is-kpi/)
- [What an advertising report should include](/en/blog/what-an-ad-report-should-include/)
