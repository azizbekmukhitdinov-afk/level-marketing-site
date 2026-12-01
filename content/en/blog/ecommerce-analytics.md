---
title: Ecommerce analytics: key metrics, funnel and a weekly dashboard
description: Key metrics for an online store: sessions, conversion rate, average order value, repeat purchase rate and CAC. A step-by-step funnel, a weekly dashboard and tools.
date: 2026-12-01
slug: ecommerce-analytics
type: article
tags: ecommerce, analytics, conversion rate, CAC, dashboard
key: onlayn-dokon-analitikasi
rubric: biznes
---

Many online store owners watch one number: daily revenue. When it drops, the cause is hard to find. Was there less traffic, did the site break, did the price end up above competitors, or did ads get more expensive? Analytics exists to answer exactly that question quickly. Below: which metrics to track, how to split the funnel into steps and how to build a one-page weekly dashboard.

## The revenue formula: where everything starts

Online store revenue breaks down into three multipliers:

**Revenue = Sessions × Conversion rate × Average order value**

The formula is useful because different people and different actions own each multiplier:

| Multiplier | What drives it | Who owns it |
|---|---|---|
| Sessions | Ads, SEO, Telegram and Instagram, return visits | Marketing |
| Conversion rate | Site speed, product page, price, checkout, trust | Product and website |
| Average order value | Bundles, free-delivery threshold, recommendations | Assortment and sales |

When revenue falls, first check which multiplier changed. If sessions are flat and conversion dropped, the problem is the site or the offer, not the ads.

## Key metrics and how to calculate them

Agree once on how each metric is calculated and always use the same formula — otherwise you can't compare months.

| Metric | Formula | Why it matters |
|---|---|---|
| Sessions | Visits recorded in your analytics tool | Traffic volume |
| Conversion rate (CR) | Orders / Sessions × 100% | How well the site sells |
| Average order value (AOV) | Revenue / Number of orders | Value of one order |
| Repeat purchase rate | Customers with 2+ purchases / All customers | Do customers come back |
| CAC | Ad and marketing spend / New customers | Cost of one new customer |
| Cancellation rate | Cancelled / All orders | Quality of confirmation and delivery |

More on conversion in [What is conversion rate? How to calculate and improve it](/en/blog/what-is-conversion-rate/), and on CAC in [Customer acquisition cost (CAC): how to calculate and lower it](/en/blog/customer-acquisition-cost-cac/).

One important detail: exclude cancelled orders when calculating AOV. If much of your business is cash on delivery, the gap between "placed" and "delivered" orders can be large, and real revenue comes from delivered ones.

## The funnel: where customers drop off

Overall conversion is a single number that doesn't show what is broken. So split the purchase into steps. Google Analytics 4 has recommended ecommerce events: viewing an item list, viewing an item (view_item), adding to cart (add_to_cart), starting checkout (begin_checkout), payment info and purchase (purchase) — the full list is in [Google's official documentation](https://developers.google.com/analytics/devguides/collection/ga4/ecommerce). Yandex Metrica receives similar ecommerce data through a dataLayer — see [Yandex help](https://yandex.ru/support/metrica/ru/ecommerce/data).

Illustrative example — one week's funnel:

| Step | Users | Pass-through from previous step |
|---|---|---|
| Viewed a product page | 8,000 | — |
| Added to cart | 1,200 | 15% |
| Started checkout | 600 | 50% |
| Placed an order | 300 | 50% |

The biggest loss here is from product page to cart (85% leave). That usually comes down to photos, price, description or unclear delivery terms. Losing half the people between cart and checkout can signal an unexpected delivery fee or forced registration.

Rule: improve only one step per week — the one where you lose the most people and can actually influence. If you change everything at once, you won't know what helped.

## Worked example: one week of numbers

Illustrative example, one online store, one week:

- Sessions: 20,000.
- Orders: 300 → conversion rate 300 / 20,000 = 1.5%.
- Revenue: 75,000,000 soums → AOV 75,000,000 / 300 = 250,000 soums.
- Ad spend: 9,000,000 soums, 200 new customers → CAC 9,000,000 / 200 = 45,000 soums.
- Average gross margin 35% → gross profit per order 87,500 soums.

Now "what should we do?" has a numerical answer. Lifting conversion from 1.5% to 1.8% (with the same sessions) brings 60 extra orders: 60 × 87,500 = 5,250,000 soums of extra gross profit. Getting the same through ads would require 20% more sessions, and therefore a bigger ad budget. So when conversion is the problem, fix the site first and scale traffic second.

One more check: CAC (45,000 soums) is below the profit on a first order (87,500 soums), so the first purchase already pays back acquisition. If CAC were higher than that profit, you would need to calculate payback through repeat purchases.

## Repeat purchases: the metric people forget

Winning a new customer usually costs more than selling to a returning one. So once a month calculate:

- The share of customers who bought 2 or more times within 90 days.
- The average number of days between the first and second purchase.
- The share of revenue from repeat customers.

For this, orders must be linked to a phone number or customer ID — in a CRM or even in Google Sheets. To see returns by month, a cohort table works well: [Cohort analysis: a customer retention table in Google Sheets](/en/blog/cohort-analysis/).

## The weekly dashboard: one page

A dashboard doesn't have to be complicated. A simple table filled in every Monday is enough:

| Metric | This week | Last week | 4-week average | Note |
|---|---|---|---|---|
| Sessions | | | | |
| Conversion rate, % | | | | |
| Orders | | | | |
| AOV | | | | |
| Revenue | | | | |
| Ad spend | | | | |
| CAC | | | | |
| Cancellations, % | | | | |
| Repeat customer share | | | | |
| Top 5 products | | | | |

Two rules. First, put last week and the 4-week average next to every number — a single week is often noise. Second, use the "Note" column to record what changed: a promotion, a new product, ads paused. A month later those notes help you see cause and effect. For a wider panel covering the whole business, see [Business owner dashboard: 15 metrics on one page](/en/blog/business-owner-dashboard/).

Read the top-5 list together with an assortment analysis: which items earn money and which sit in the warehouse — covered in [SKU and assortment management: ABC/XYZ analysis and dead stock](/en/blog/sku-assortment-management/).

## Tools: where to start

| Task | Tool | Note |
|---|---|---|
| Site traffic and funnel | Google Analytics 4 | Set up ecommerce events |
| Visits, click maps, session replay | Yandex Metrica | Handy for Russian-speaking audiences and Yandex ads |
| Traffic sources | UTM tags | On every ad and post link |
| Orders and customers | CRM or Google Sheets | Repeat purchases and cancellations live here |
| Sales through a Telegram bot | Bot analytics | Measure the bot funnel separately |

Setup guides: [Google Analytics 4 basics: setup for a small business website](/en/blog/google-analytics-4-basics/) and [UTM tags: how to know where every customer came from](/en/blog/utm-tags/).

Analytics and CRM numbers never match exactly: ad blockers, declined cookies and phone orders create gaps. Trust the CRM or accounting for revenue, and use analytics for ratios and trends.

## Common mistakes

- **Looking only at the ad account.** Ad platforms credit themselves with more conversions. Check results against your order database.
- **Ignoring cancellations.** With cash on delivery this noticeably inflates revenue.
- **Too many metrics.** Nobody reads a 40-metric dashboard. 10–12 is enough.
- **Reacting to daily swings.** Don't switch off ads after one bad day; look at the weekly trend.
- **Nobody owns it.** Each metric needs an owner, or the dashboard gets filled in and no decisions get made.

## Questions and answers

### What is a good conversion rate for an online store?

There is no universal number: it depends on niche, price, traffic source and device. Compare yourself with your own previous period, not with other stores, and improve the weakest funnel step.

### GA4 or Yandex Metrica — which should I choose?

It often makes sense to install both: GA4 connects with Google Ads, while Yandex Metrica offers session replay and suits Yandex ads. The key requirement is correctly configured ecommerce events.

### What if I have no website and sell only through Telegram and Instagram?

The same logic applies: number of enquiries, conversion to orders, AOV, repeat purchases. Keep the data in a CRM or spreadsheet and use a separate link or tag for each source.

### How often should I look at the dashboard?

Core metrics weekly, repeat purchases and cohorts monthly. Daily monitoring is only needed for ad spend and site uptime.

## Conclusion

Ecommerce analytics starts not with a complex system but with the right questions: what changed in traffic, conversion or AOV, at which funnel step customers drop off, and what one customer costs. A one-page weekly dashboard and one owner are enough in most cases. Level Marketing presents a plan-vs-actual report to every client in their office each month. If you'd like to go through your numbers together, book a free audit.

## More on this topic

- [Google Analytics 4 basics: setup for a small business website](/en/blog/google-analytics-4-basics/)
- [Cohort analysis: a customer retention table in Google Sheets](/en/blog/cohort-analysis/)
- [Business owner dashboard: 15 metrics on one page](/en/blog/business-owner-dashboard/)
