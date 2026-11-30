---
title: CPO: cost per order, maximum CPO and how it differs from CPL
description: CPO is ad spend per order. The formula, maximum CPO from your margin, cancelled and undelivered orders, CPO vs CPL in e-commerce, and decision rules.
date: 2026-11-30
slug: cpo-cost-per-order
type: article
tags: CPO, cost per order, online store, unit economics, ad metrics
key: cpo-buyurtma-narxi
rubric: sotuv
---

**CPO (cost per order)** is the advertising or marketing spend required to get one order: spend divided by the number of orders. For an online store, a delivery service, a café or any business that sells through Telegram, CPO is a more honest metric than cost per lead, because money comes from orders, not from enquiries. Below we cover how to calculate CPO, which orders to count, how to derive a maximum CPO from your margin, and what to do when the number gets worse.

## The CPO formula and which orders to count

The basic formula is simple:

**CPO = ad spend ÷ number of orders from that advertising**

The difficulty is not the formula but the word "order". In a typical shop an order goes through at least three stages: the customer places it, a manager confirms it, a courier delivers it and collects the money. In cash-on-delivery businesses a noticeable share of orders is lost between these stages: the customer does not answer the phone, changes their mind, or refuses at the door.

| CPO type | What is counted | When it is useful |
|---|---|---|
| Per placed order | Every order placed on the site or in a chat | Day-to-day ad optimisation |
| Per confirmed order | Orders a manager confirmed by phone | Checking the quality of the sales team |
| Per delivered (paid) order | Orders where money reached the till | Profit and budget decisions |

Rule: in the ad account, track placed orders for fast optimisation, but make budget and profit decisions only on CPO per delivered order.

## CPO, CPL, CPA and CAC: the difference

These metrics are often mixed up, but they measure different points of the funnel.

| Metric | Cost of what | Example |
|---|---|---|
| CPL | One lead or enquiry | Someone who messaged on Instagram or filled in a form — [cost per lead (CPL)](/en/blog/cost-per-lead-cpl-how-to-lower/) |
| CPO | One order | A paid basket or an order confirmed in a chat |
| CPA | Any action you choose | Sign-up, app install, order |
| CAC | One new customer | Someone buying for the first time — [customer acquisition cost (CAC)](/en/blog/customer-acquisition-cost-cac/) |

The key difference: CPO counts all orders, including repeat purchases. CAC counts only new customers. If your ads mostly reach existing customers, CPO looks good while no new customers arrive.

The link between CPO and CPL in e-commerce:

**CPO = CPL ÷ lead-to-order conversion rate**

If a lead costs 20,000 soums and every third lead becomes an order, CPO is 60,000 soums. That is why halving the cost per lead while cutting conversion by three is a loss. On measuring conversion: [what is conversion rate](/en/blog/what-is-conversion-rate/).

## Maximum CPO: calculating it from margin

Maximum CPO is the largest amount you can spend on one order before that order loses money. It comes from average order value and margin, not from revenue.

**Maximum CPO = average order value × gross margin − per-order costs**

Per-order costs include delivery (if you pay for it), packaging, payment fees and the share of returns. To avoid mixing up margin and markup: [margin vs markup](/en/blog/margin-vs-markup/).

**Target CPO = maximum CPO − the profit you want to keep per order**

### Illustrative example: a clothing store

Illustrative example. A women's clothing store selling through Instagram and Telegram:

- average order value — 350,000 soums;
- gross margin — 40%, i.e. 140,000 soums;
- delivery paid by the store — 20,000 soums;
- packaging and payment fees — 10,000 soums.

Maximum CPO = 140,000 − 20,000 − 10,000 = **110,000 soums**. The owner wants to keep at least 30,000 soums of profit per order, so target CPO = **80,000 soums**.

Monthly results (illustrative example):

| Stage | Count | CPO |
|---|---|---|
| Ad spend | 12,000,000 soums | — |
| Leads (chat, form) | 180 | CPL 66,667 soums |
| Placed orders | 120 | 100,000 soums |
| Delivered orders | 96 | 125,000 soums |

The ad account looks fine: 100,000 soums is below the limit. But 24 orders were never delivered, and the real CPO is 125,000 soums — the store loses about 15,000 soums on every delivered order. The fix may lie not in advertising but in confirmation and delivery: cut the undelivered share from 20% to 10% and CPO falls to around 111,000 soums.

## How repeat purchases change maximum CPO

In food, water, cosmetics or household-goods delivery, customers come back several times. In that case the CPO of the first order can exceed the margin, because the money returns on later orders. But this decision must rest on numbers: how many customers return a second time, after how many months and with what margin. We cover this in detail in [the LTV:CAC ratio](/en/blog/ltv-to-cac-ratio/) and [repeat sales and LTV](/en/blog/repeat-sales-and-ltv/).

A simple rule: if you have less than 3–6 months of repeat-purchase data, the first order on its own should not lose money. Once history builds up, you can gradually raise the limit for first orders.

## How to measure it in practice

**Website orders.** In Meta Ads Manager a purchase is sent via the Meta pixel or the Conversions API as the "Purchase" standard event ([Meta's list of standard events](https://developers.facebook.com/docs/meta-pixel/reference)). In Google Ads an order is set up as a conversion action. The ad account then shows "cost per purchase" — that is CPO per placed order.

**Chat and Telegram orders.** Here the ad account cannot see the order. For each order, record the source in your CRM or spreadsheet: which ad, which channel. UTM-tagged links, separate Telegram bot links or a separate promo code per channel all help.

**A monthly sheet.** In Google Sheets these columns are enough: date, channel, spend, leads, placed orders, delivered orders, revenue. The three kinds of CPO and [ROAS](/en/blog/what-is-roas/) then calculate automatically. For the wider approach to selling via Telegram and Instagram: [online store marketing](/en/blog/marketing-an-online-store/).

## Decision rules

When CPO rises, do not switch off the ads straight away — first find which stage broke.

| Signal | Likely cause | What to do |
|---|---|---|
| CPM up, everything else unchanged | Season, competition | Wait, or shift budget to cheaper days |
| CTR down | Creative fatigue | Test new creatives |
| CPL normal, few orders | Slow replies, price or offer not right | Check reply speed, script and price |
| Many orders, few delivered | Confirmation and delivery problem | Confirmation call, prepayment, delivery times |
| CPO up equally across channels | Average order value fell or a promotion ended | Review the offer and assortment |

Scaling rule: if CPO per delivered order stays below target for at least 2–3 weeks, raise the budget in steps and recheck CPO after each step. If CPO is above the maximum, fix the stage from the table first and think about budget afterwards.

## Common mistakes

- **Crediting every order to ads.** Organic orders, word-of-mouth and regular customers make CPO look artificially cheap.
- **One CPO for the whole catalogue.** Socks at 90,000 soums and a coat at 900,000 soums have different maximum CPOs. Calculate by category.
- **Ignoring returns.** In clothing and footwear the share of returns can be significant — it belongs in CPO.
- **Calculating from revenue.** "Order value 350,000, CPO 100,000 — great" ignores margin.
- **Forgetting promotions.** A discount lowers margin, so during a promotion the maximum CPO falls too.

## Questions and answers

### Which matters more, CPO or ROAS?

They show the same thing from different sides. ROAS divides revenue by spend; CPO gives the price of one order. With a stable average order value CPO is easier to read; if order value swings a lot, ROAS is more reliable. Best of all, track both on delivered orders.

### Which orders should I count — placed or paid?

Placed orders for daily optimisation, paid orders for profit and budget. Keep both in one sheet: the gap between them shows the quality of your sales team and delivery.

### Should repeat orders be included in CPO?

If the repeat order came from advertising, yes. But calculate CAC separately as well to see the flow of new customers, or you will notice too late that your base is exhausted.

### What CPO is right for a food delivery business?

There is no universal figure. Calculate maximum CPO from your own order value, margin and delivery costs, then set the limit for the first order based on how many times a customer comes back.

## Conclusion

CPO answers "are the ads working?" in the language of orders. It is useful only when calculated on delivered orders and compared with a maximum derived from margin. If you want to see where your cost per order leaks, book a free audit with Level Marketing — we will go through your advertising and sales funnel with numbers.

## More on this topic

- [Unit economics: how to know how much you can pay for ads](/en/blog/unit-economics-for-small-business/)
- [What is ROAS: return on ad spend and how it differs from ROMI](/en/blog/what-is-roas/)
- [LTV:CAC ratio: calculating it on margin and what 3:1 means](/en/blog/ltv-to-cac-ratio/)
