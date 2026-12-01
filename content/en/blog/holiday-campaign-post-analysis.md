---
title: Holiday campaign analysis: revenue grew, but did profit?
description: How to review a promotion after the holiday: baseline sales, incremental revenue, pulled-forward demand, margin after discount, new vs returning buyers.
date: 2026-12-02
slug: holiday-campaign-post-analysis
type: article
tags: promotion analysis, holiday sales, margin, incrementality, discounts
key: bayram-aksiyasi-tahlili
rubric: biznes
---

After a holiday promotion many owners look at one number: "weekly revenue doubled". But higher revenue does not mean higher profit. What the promotion really delivered depends on three questions: how much would have sold without the discount, how much of the next weeks' sales was pulled forward, and what margin was left after the discount. This article gives a simple order of analysis and a template table to fill in.

## Why "revenue went up" is not an answer

Sales during a promotion consist of three parts:

- **Baseline sales**: what would have sold anyway. Regular customers would have bought for the holiday regardless.
- **Incremental sales**: sales that exist only because of the promotion.
- **Pulled-forward demand**: purchases from the coming weeks that customers made earlier to get the discount.

Only the second part is the real result of the promotion. Discounting the first part wastes margin; the third part comes back as a quiet period afterwards. The logic is the same as in [incrementality and lift tests](/en/blog/incrementality-lift-test/): "would the sale have happened anyway?" applies to promotions too.

## Step 1. Define baseline sales

There are three ways to estimate the baseline, in increasing order of accuracy:

| Method | How it is calculated | When it fits |
|---|---|---|
| Average of previous weeks | Average of 4–6 weeks before the promotion, excluding anomalies | Weak seasonality |
| Last year × growth | Same period last year × annual growth factor | The holiday falls at the same time each year |
| Control group | Compare with a branch, region or category without the promotion | Several branches or categories |

Important: the holiday itself raises demand. Before 8 March or New Year a gift shop sells more even without a promotion. So last year's holiday week is usually a more accurate baseline than an ordinary week. A seasonality index gives you the monthly factors.

## Step 2. Measure pulled-forward demand

Compare the 2–4 weeks after the promotion with the baseline too. If those weeks fall below baseline, the gap is the "price" of the promotion: customers made earlier a purchase they would have made later.

Look at the week before the promotion as well. If you announce it early, people delay buying and a dip appears even before the start. So the analysis window should be at least "1 week before + promotion + 2–4 weeks after". For durable goods (appliances, furniture) the window is longer: pulled-forward demand can be felt for months.

## Step 3. Calculate margin after the discount

This is the most forgotten step. A discount comes out of margin, not out of revenue. If your margin is 35%, a 20% discount eats more than half of it.

Formula: margin after discount = (1 − discount − cost share) / (1 − discount). With a 65% cost share and a 20% discount: (1 − 0.20 − 0.65) / 0.80 = 18.75%. So out of every 100 soums of revenue, profit fell from 35 to 18.75.

How much must volume grow to keep profit unchanged? Unit profit fell from 0.35 to 0.15 of the original price, so units sold must rise 0.35 / 0.15 = 2.33 times. In revenue terms that is 2.33 × 0.8 = 1.87 times. If the promotion lifted revenue 1.8 times, you are still losing money. We cover the difference between margin and markup in [margin vs markup](/en/blog/margin-vs-markup/).

## Illustrative example: revenue +40 million, profit −23 million

Illustrative example. A clothing store normally sells 100 million soums a week at a 35% gross margin. In the holiday week it gave a 20% discount and spent an extra 8 million soums on ads.

| Week | Revenue, million soums | Baseline, million soums | Difference | Gross profit, million soums |
|---|---|---|---|---|
| Promotion week | 180 | 100 | +80 | 33.75 (18.75% margin) |
| Following week | 70 | 100 | −30 | 24.5 |
| Week after that | 90 | 100 | −10 | 31.5 |
| **3 weeks total** | 340 | 300 | +40 | 89.75 |
| Extra advertising | | | | −8 |
| **Result** | | | | 81.75 |

Without the promotion, gross profit over 3 weeks would have been 300 × 35% = 105 million. With it, 81.75 million. Revenue rose by 40 million while profit fell by 23.25 million. The report would still have said "sales up 80%".

This does not mean the promotion was pointless. If it brought new customers who come back, the loss may be recovered later. That is step 4.

## Step 4. Separate new and returning customers

If receipts are linked to customers through a phone number, loyalty card or CRM, you can split the promotion into two parts:

- **Returning customers** who took the discount would mostly have bought anyway. That is pure margin loss.
- **New customers** may be the main benefit of the promotion, but only if they come back.

Continuing the example: the promotion brought 400 new customers. If 20% of them buy again within 90 days and each repeat purchase leaves 120,000 soums of gross profit on average: 400 × 0.2 × 120,000 = 9.6 million soums. That does not cover the 23.25 million loss. To pay off, the promotion needed a much higher repeat rate or a smaller discount.

To track whether new customers return, open a [cohort analysis](/en/blog/cohort-analysis/) table: put customers acquired in the promotion month on a separate row and compare their 30, 60 and 90-day return with customers from a normal month. Customers who arrive for a discount often return less, which matters when planning the next promotion.

## Step 5. Which channel and which product worked

Beyond the total, look at two cuts:

- **By channel.** If each channel has its own [promo code](/en/blog/promo-codes-marketing/) or UTM tag, you can see which ads brought new customers and which only brought existing ones.
- **By product.** What sold at full price alongside the discounted item? If a customer bought shoes at full price with a discounted dress, basket margin is better. Also note what sold out and what was left in stock.

## Analysis template

Fill in this table after every promotion and discuss it with the team:

| Metric | Formula or source | Value |
|---|---|---|
| Baseline sales (analysis window) | Previous weeks, last year or control group | |
| Actual sales (window) | Till or CRM | |
| Incremental revenue | Actual − baseline | |
| Pulled-forward demand | Shortfall below baseline in the weeks after | |
| Average discount | Discount total / revenue at full price | |
| Gross profit (window) | Revenue − cost of goods | |
| Baseline gross profit | Baseline × normal margin | |
| Promotion costs | Ads, printing, bonuses | |
| Net result | Gross profit − costs − baseline profit | |
| New customers: count and share | CRM or loyalty system | |
| 90-day repeat purchase | Cohort table | |
| Average order: promotion vs normal | Revenue / number of receipts | |
| Sold-out and leftover items | Stock report | |

Analysis is easier if you write a plan beforehand: before the promotion, note "how much incremental revenue and how many new customers we expect", then do a [plan vs actual analysis](/en/blog/plan-vs-actual-analysis/).

## Common mistakes

- Taking the baseline from an ordinary week and crediting the holiday effect to the promotion.
- Explaining the post-promotion dip as "the season slowed down".
- Calculating revenue at pre-discount prices.
- Justifying discounts for regulars as "investment in loyalty" without numbers.
- Repeating the same promotion every year and training customers to buy only on discount, which is [the discount trap](/en/blog/discount-trap/).

## Questions and answers

### When should the analysis be done?

Take a first look one week after the promotion, but draw the final conclusion no earlier than 4 weeks later, when pulled-forward demand becomes visible. For conclusions about new customers returning, wait 90 days.

### What if I don't have a control group?

Use the same holiday week last year, adjusted for annual growth. In the next promotion, deliberately leave one branch, region or product category without the discount. It is the cheapest and most accurate test.

### If the promotion lost money, should I stop running promotions?

No, build them differently. A gift instead of a discount, a bundle, a bonus on the next purchase, or an offer for new customers only eats less margin. Give regular customers a privilege rather than a discount.

### Which metric matters most?

The net result in the promotion window: gross profit minus costs minus baseline profit. Revenue, number of receipts and follower growth are supporting metrics.

## Conclusion

To judge a holiday promotion honestly, look at incremental profit rather than revenue: choose the right baseline, measure pulled-forward demand, calculate margin after the discount and track whether new customers come back. A one-page template makes the next promotion more profitable. If you want to review your holiday results together with your ad and CRM data, book a free audit with Level Marketing.

## More on this topic

- [Incrementality and lift tests: would the sale happen anyway?](/en/blog/incrementality-lift-test/)
- [The discount trap: how to learn to sell without promotions](/en/blog/discount-trap/)
- [Black Friday for business: how to sell without losing margin](/en/blog/black-friday-for-business/)
