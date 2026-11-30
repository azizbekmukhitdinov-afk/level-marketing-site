---
title: Marketing efficiency ratio (MER): blended ROAS explained
description: MER is total revenue divided by total marketing spend. The formula, how it differs from ROAS and ROMI, why it stays honest when attribution breaks, an example and rules.
date: 2026-11-30
slug: marketing-efficiency-ratio-mer
type: article
tags: MER, blended ROAS, marketing efficiency, attribution, ROAS
key: mer-marketing-samaradorligi
rubric: biznes
---

**MER (marketing efficiency ratio)** is a metric that shows a business's total revenue for a period divided by its total marketing spend for the same period. It is often called **blended ROAS**: instead of rating one campaign or channel, it rates all of your marketing with a single number. When ad accounts claim the same sale several times over and customers buy by phone, through Telegram and in the shop, MER remains one of the most honest control numbers you have.

## The MER formula and how it differs from related metrics

The core formula: **MER = total revenue for the period / total marketing spend for the same period.**

Revenue means real takings from the till, CRM or accounts, not "conversion value" from an ad account. Spend means all marketing: ad budgets, influencers, agency and specialist fees, content production, banners. Agree once on what goes in and keep it the same.

| Metric | Formula | What it rates | Data source |
|---|---|---|---|
| ROAS | channel revenue / channel ad spend | One campaign or channel | Ad account (with attribution) |
| MER | total revenue / total marketing spend | All marketing together | Till, CRM + all costs |
| aMER (new-customer MER) | revenue from new customers / total marketing spend | Acquisition efficiency | CRM that separates new and returning customers |
| ROMI | (gross profit from marketing − spend) / spend | Whether marketing makes a profit | Revenue, margin and spend |

The [ROAS](/en/blog/what-is-roas/) question is "how good is this campaign?". The MER question is "how much revenue does the business as a whole see for every soum put into marketing?". [ROMI](/en/blog/how-to-calculate-romi/) goes one step further and turns revenue into profit. None of the three replaces the others; each serves decisions at a different level.

## Why MER stays honest when attribution breaks

Each ad platform counts sales by its own rules: which clicks or views count, and within how many days, is set by the platform's attribution settings. More detail in the article on the [Meta attribution window](/en/blog/meta-attribution-window/). The problem is that platforms know nothing about each other:

- A customer sees an ad on Instagram, later searches for you on Google, visits the site and buys. Both Meta and Google may claim the sale.
- A customer sees an ad, then calls a salesperson or walks into the shop. The ad account never sees it.
- Privacy restrictions in browsers and phones mean tracking code loses part of the data.
- Ads on branded searches claim sales from people who were already looking for you.

As a result, the sum of revenue across ad accounts is often higher or lower than real revenue, and you cannot tell in advance which way it is off. Why ad account and CRM numbers disagree: [Ads Manager leads don't match your CRM](/en/blog/ad-leads-vs-crm-mismatch/).

MER sidesteps these arguments: revenue comes from the till and spend from the accounts. It does not say who "brought" a sale, but it gives an answer that cannot be gamed to the question of whether marketing works at all.

## Worked example: an online clothing store

*Illustrative example.* A clothing store in Tashkent sells through its website, Instagram and Telegram. October data:

| Cost item | Amount, million soums |
|---|---|
| Meta ads | 40 |
| Google ads | 15 |
| Influencers | 10 |
| SMM and content | 15 |
| Total marketing | 80 |

Revenue reported by the ad accounts: Meta 260 million, Google 110 million, 370 million soums in total. By account ROAS everything looks great: 370 / 55 ≈ 6.7. But real monthly revenue from the CRM and till is 300 million soums.

- MER = 300 / 80 = 3.75.
- Gross margin (after cost of goods) is 40%. Gross profit before marketing = 300 × 0.4 = 120 million. After marketing = 120 − 80 = 40 million soums.
- Break-even MER = 1 / margin = 1 / 0.4 = 2.5. Below an MER of 2.5, marketing eats all gross profit (before other fixed costs).

In November the owner, trusting the 6.7 ROAS in the ad account, raised the budget by 50% to 120 million soums. Revenue came to 360 million soums. MER = 360 / 120 = 3.0, which still looks "good". But look at the incremental (marginal) result:

- Extra spend: 120 − 80 = 40 million.
- Extra revenue: 360 − 300 = 60 million.
- Marginal MER = 60 / 40 = 1.5, below the break-even level of 2.5.
- Extra gross profit = 60 × 0.4 = 24 million against 40 million of spend. A loss of 16 million soums every month.

The drop in overall MER hides the loss; marginal MER shows it openly. What to check before raising spend: [before increasing your ad budget](/en/blog/before-increasing-ad-budget/).

## How to measure it in practice

1. **Revenue.** Total weekly or monthly takings from the till, 1C, CRM or payment systems. Subtract refunds.
2. **Spend.** All ad accounts (including VAT and fees), influencers, agency, production. In one Google Sheets table, every week.
3. **MER and marginal MER.** Every month: MER = revenue / spend. In months when the budget changed: (change in revenue) / (change in spend).
4. **Seasonality.** Compare November not only with October but also with last November. MER rises naturally before holidays.
5. **New vs returning customers.** Flag in the CRM whether a customer is buying for the first time. Then you can calculate aMER and see whether marketing brings new customers or just takes credit for sales to your existing base.

If many sales happen offline, here is how to account for them: [how to measure offline advertising](/en/blog/measure-offline-advertising/).

## Decision rules

| Situation | Reading | What to do |
|---|---|---|
| MER below break-even | Marketing is eating gross profit | Cut the weakest channels; review the offer and margin |
| MER high and stable, revenue flat | Marketing is cautious; room to grow | Raise the budget in steps (+15–20%) and watch marginal MER |
| Budget raised, marginal MER below break-even | Extra money is being wasted | Return to the previous level or move the extra to another channel |
| Ad account ROAS rising, MER falling | Attribution is claiming sales | Rely on MER and the CRM, not account numbers |
| MER rising, fewer new customers | Growth comes from existing customers | Check aMER and CAC; strengthen acquisition channels |

MER is a direction metric. It will not tell you which channel to cut. For channel decisions, pair it with experiments: for example, pause one channel for two weeks and see how much total revenue changes. If revenue barely moves when a channel is off, it was not really driving the sales its account reported.

Where does a target MER come from? From your [unit economics](/en/blog/unit-economics-for-small-business/) and [break-even point](/en/blog/break-even-point/): knowing margin, fixed costs and required profit, you can calculate the level MER must not fall below.

## Common mistakes

- **Counting only ad budget as spend.** Leaving out influencers, agency fees and content inflates MER artificially.
- **Putting ad account revenue into MER.** Then it is no longer MER but the sum of account ROAS figures, the very error you were trying to avoid.
- **Watching only overall MER.** When the budget changes, marginal MER matters more: the overall number hides how inefficient the new money is.
- **Ignoring seasons and price changes.** A discount month can lift MER while cutting margin. Always read MER together with margin.
- **Forgetting the time lag.** For expensive products and services, weeks pass between ad and sale. In such businesses, read MER quarterly rather than monthly.

## Questions and answers

### What is a good MER?

There is no universal benchmark. The threshold depends on margin: break-even MER = 1 / gross margin. At a 40% margin it is 2.5; at 70% it is about 1.4. A target MER must also cover fixed costs and the profit you need, so it sits above break-even.

### Does MER replace ROAS?

No. ROAS is for optimisation within a channel: which creative, audience or campaign performs better. MER answers whether marketing works overall and whether the budget can grow. Use both.

### What if the business has many repeat customers?

Then overall MER overstates marketing efficiency, because repeat customers come back without ads. Separate revenue from new customers and track aMER.

### How often should MER be calculated?

A weekly table is convenient, but make decisions on at least a month of data. Week-to-week swings are often random.

## Conclusion

MER is a number that does not lie, however broken attribution gets: money in the till divided by money spent on marketing. Compare it with break-even, calculate marginal MER whenever the budget changes, and use ad account ROAS only for optimisation within a channel. If you want to see the real return on your marketing in one table, ask Level Marketing for a free audit.

## More on this topic

- [What is ROAS: return on ad spend and how it differs from ROMI](/en/blog/what-is-roas/)
- [ROMI: is your marketing paying off, and how to calculate it](/en/blog/how-to-calculate-romi/)
- [Meta attribution window: how to read results in your report](/en/blog/meta-attribution-window/)
