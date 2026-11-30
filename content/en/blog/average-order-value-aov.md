---
title: Average order value (AOV): formula, median and how to raise it
description: What average order value (AOV) is, how to calculate it, why mean and median differ, how to split it by channel and how to raise it without losing margin. Illustrative example.
date: 2026-11-30
slug: average-order-value-aov
type: article
tags: average order value, AOV, sales, online store, analytics
key: ortacha-chek-aov
rubric: sotuv
---

Average order value (AOV) is how much money one order or purchase brings in on average: revenue for a period divided by the number of orders. It is one of the core numbers for shops, cafes, delivery and e-commerce, because revenue is made of just two things: the number of orders and the average order value. But a single average often misleads. This article covers how to calculate AOV correctly, compare it with the median, split it by channel and which levers actually raise it.

## The formula and the revenue equation

**AOV = revenue for the period ÷ number of orders in the same period**

Important details:

- The denominator is **orders**, not customers. If one customer buys three times a month, that is three orders. Dividing revenue by customers gives a different metric: revenue per customer.
- Remove **cancelled and returned** orders from revenue.
- Decide once whether delivery fees are included, and calculate the same way every month.

How AOV links to other metrics:

| Equation | What it shows |
|---|---|
| Revenue = orders × AOV | Growth comes two ways: more orders or bigger orders |
| Orders = traffic × conversion rate | Ads and the website or sales team set the number of orders |
| AOV = UPT × average item price | Orders grow through more items or pricier items |
| Gross profit per order = AOV × margin % | How much you can pay ads for one order |

UPT is units per transaction, covered in its own article: [units per transaction (UPT)](/en/blog/units-per-transaction-upt/). Watching AOV and UPT together shows what moved the order value: more items, or more expensive ones.

## Mean vs median: why one number misleads

Illustrative example. A shop had 10 orders in a day (in thousand soums): 90, 110, 120, 150, 160, 180, 200, 220, 250 and one corporate order of 1,520.

- Average order value = 3,000 ÷ 10 = **300 thousand soums**
- Median (the middle value) = (160 + 180) ÷ 2 = **170 thousand soums**

The mean says 300 thousand, yet 9 of the 10 customers spent less than 250 thousand. If you set a free-delivery threshold or an ad offer based on that mean, you drift away from the typical customer.

Rule: **use the mean for finance** (revenue and ad budget planning) and **the median to understand the typical customer** (thresholds, bundles, offers). If the gap between them is large, a few big orders are distorting the picture; treat them as a separate segment (wholesale, corporate).

## Illustrative example: AOV by channel

Illustrative example. An online cosmetics store had 1,200 orders and 336 million soums of revenue in a month. Overall AOV = 280,000 soums, median 190,000 soums. By channel:

| Channel | Orders | Revenue | AOV |
|---|---|---|---|
| Instagram ads | 500 | 120m | 240,000 |
| Telegram bot (mostly repeat customers) | 300 | 99m | 330,000 |
| Google search | 250 | 87.5m | 350,000 |
| Phone and offline | 150 | 29.5m | ≈197,000 |
| Total | 1,200 | 336m | 280,000 |

What does the table say?

- Instagram ads bring many orders, but smaller ones, often a "try it" purchase. The acceptable cost per order in this channel should be lower than in others.
- People from Google search look for a specific product and place bigger orders.
- Repeat customers in the Telegram bot raise the order value, so bringing customers back for a second purchase lifts AOV too.

Now margin. With a 40% gross margin, an Instagram order yields 240,000 × 0.4 = 96,000 soums of gross profit, a Google order 140,000 soums. To avoid a loss on the first purchase, an Instagram order must cost less than 96,000 soums. The calculation is covered in [unit economics](/en/blog/unit-economics-for-small-business/), and the margin vs markup difference [here](/en/blog/margin-vs-markup/).

## Levers to raise average order value

| Lever | How it works | Risk |
|---|---|---|
| Free-delivery threshold | The customer adds one more item to reach it | Set too high, it cuts the number of orders |
| Bundles (sets, combos) | Complementary products at one price | The discount eats the margin |
| Upsell and cross-sell | Offer a larger size or a matching add-on | If it feels pushy, the customer abandons the purchase |
| Quantity pricing | "Two for less" | Only worth it for well-stocked items |
| Three-tier choice | Basic, standard, premium; people often pick the middle | Premium must deliver real extra value |
| Gift above an amount | A small gift on purchases over 400,000 soums | Account for the gift's cost |

There is a separate guide on technique: [upselling and cross-selling](/en/blog/upsell-and-cross-sell/). The psychology of showing prices and building choices is in [pricing psychology](/en/blog/pricing-psychology/).

**Calculating a free-delivery threshold (illustrative example).** In the store above, 30% of orders (360) fall between 200 and 300 thousand soums. The threshold is set at 300,000 soums. Say a third of those orders (120) add a 60,000-soum item on average to reach it: extra revenue 7.2 million soums, and at a 40% margin, 2.88 million soums of extra profit. But this only works if the number of orders does not fall. A common starting point is a threshold slightly above both median and mean, then watching order count and AOV together for 2–4 weeks.

## How to measure it in practice

- **Google Sheets or Excel:** export the order list (date, amount, channel, status). `=AVERAGE()` gives the mean, `=MEDIAN()` the median, `=AVERAGEIFS()` the mean by channel or month.
- **CRM:** every order must have its source (channel) and amount filled in. Orders without a source break the channel analysis.
- **Till system:** in a physical shop, the daily report has receipt count and revenue, so you can see AOV by day and hour.
- **Ad accounts:** if the order amount is passed through a pixel or conversions API, the account shows purchase value and number of purchases. Their ratio is the AOV of ad-attributed orders. But ad-platform attribution may not match the CRM, so the CRM stays the main source.

Look at AOV in at least three cuts: channel, new vs repeat customer, month. New customers usually have a lower AOV and repeat customers a higher one. Mixed together, AOV will look like it "fell" whenever the flow of new customers grows, even though nothing is wrong.

## Decision rules

- **AOV up, orders down, revenue flat**: you pushed the threshold or price too high. Judge the result by revenue and profit, not AOV.
- **AOV fell during a promotion**: expected, but if it does not recover afterwards, customers have got used to discounts. See [the discount trap](/en/blog/discount-trap/).
- **The gap between mean and median is widening**: the share of large orders is changing. Track wholesale and retail separately.
- **One channel's AOV is far below the rest**: set a separate target CPA for it or change the entry offer.

## Common mistakes

- **Dividing revenue by customers.** That is not AOV but revenue per customer.
- **Keeping cancelled and returned orders.** AOV comes out artificially high.
- **Judging AOV without margin.** A discounted bundle lifts the order value but can cut profit.
- **Comparing different seasons.** A holiday month vs an ordinary one leads to the wrong conclusion; compare with the same month last year.
- **Looking only at the mean.** Without the median and the distribution you do not see the typical customer.

How to connect AOV with other e-commerce metrics is covered in [online store marketing](/en/blog/marketing-an-online-store/).

## Questions and answers

### How is AOV different from LTV?

AOV is the value of one order. LTV is the revenue or profit a customer brings over the whole relationship: AOV × number of purchases (with margin). Raising AOV raises LTV too, but repeat purchases affect LTV more.

### Should delivery be included in AOV?

Either option is fine; consistency is what matters. If the customer pays for delivery and that money goes straight to the courier, excluding it makes more sense. Write down which rule you chose.

### How much can AOV realistically grow?

There is no universal figure. Introduce one lever, compare 2–4 weeks with the previous period, and judge the result by AOV, order count and gross profit together.

### Does the formula work for a cafe or a physical shop?

Yes. Divide revenue from the till report by the number of receipts. Offline, looking at AOV by hour and day is especially useful: lunch and evening orders can differ sharply.

## Conclusion

Average order value is half of revenue, but it must be read together with the median, channels and margin. Calculate it correctly first, then test one lever at a time and judge the result by profit. If you would like to see together what order value each of your channels brings, book a free audit with Level Marketing.

## More on this topic

- [Repeat sales and LTV: more revenue from existing customers](/en/blog/repeat-sales-and-ltv/)
- [What is ROAS: return on ad spend and how it differs from ROMI](/en/blog/what-is-roas/)
- [Margin vs markup: the difference, formulas and a conversion table](/en/blog/margin-vs-markup/)
