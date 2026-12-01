---
title: SKU and assortment management: ABC/XYZ analysis and dead stock
description: How to manage SKUs and assortment: ABC/XYZ analysis with an example, finding dead stock, a SKU naming system, size and colour variants and when to cut items.
date: 2026-12-01
slug: sku-assortment-management
type: article
tags: SKU, assortment, ABC analysis, dead stock, online store
key: sku-assortiment-boshqaruvi
rubric: biznes
---

The wider the assortment, the more money an owner freezes in the warehouse, yet profit doesn't always grow with it. Usually a handful of products deliver most of the profit, while the rest take up space, cash and managers' time. Order at the SKU level (stock keeping unit) makes this visible. Below: ABC/XYZ analysis, dead stock, SKU naming and rules for when to cut an item.

## What a SKU is and why it isn't a "product"

A SKU is every variant tracked separately in stock. If one T-shirt model comes in three colours and four sizes, it is one product but 12 SKUs. The difference matters because:

- Stock runs out at the SKU level: size M sells out while XL sits on the shelf.
- Profit differs by SKU: one colour sells well, another won't move even at a discount.
- Ads and catalogue feeds also work by SKU.

So run the analysis at the SKU level and draw conclusions at the model level.

## A SKU naming system

Messy names ("black tshirt new", "tshirt-blk-2") break reports and cause warehouse errors. Simple rules:

- **One structure:** category — model — colour — size. For example, TSH-BAS-BLK-M.
- **Latin letters, digits and hyphens only.** Spaces and special characters cause trouble in Excel and integrations.
- **Meaning never changes.** A code once assigned is never reused for another product, even after the old one is discontinued.
- **Short but readable.** A manager should recognise the product from the code.
- **Barcode or marketplace ID in a separate field.** Don't mix internal SKUs with external codes.

Keep one table with, for each SKU: code, name, model, colour, size, unit cost, price, current stock, date of last sale. It is the basis for everything that follows.

## ABC analysis: who brings the profit

ABC analysis splits products into three groups by contribution. It works better on gross profit than on revenue: a low-margin item can show large revenue but earn little. To keep the maths straight, see [Margin vs markup: the difference, formulas and a conversion table](/en/blog/margin-vs-markup/).

Steps:

1. Calculate gross profit per SKU for a period (for example, 3 months).
2. Sort in descending order.
3. Calculate the cumulative share.
4. Commonly used cut-offs: A — up to 80% of cumulative profit, B — 80–95%, C — the remaining 5%.

Illustrative example — 10 SKUs, three-month gross profit (million soums):

| SKU | Gross profit | Share | Cumulative share | Group |
|---|---|---|---|---|
| SKU-01 | 32 | 32% | 32% | A |
| SKU-02 | 22 | 22% | 54% | A |
| SKU-03 | 14 | 14% | 68% | A |
| SKU-04 | 12 | 12% | 80% | A |
| SKU-05 | 7 | 7% | 87% | B |
| SKU-06 | 5 | 5% | 92% | B |
| SKU-07 | 3 | 3% | 95% | B |
| SKU-08 | 2 | 2% | 97% | C |
| SKU-09 | 2 | 2% | 99% | C |
| SKU-10 | 1 | 1% | 100% | C |

Takeaway: 4 of 10 SKUs deliver 80% of profit. Group A must never run out and deserves the best photos, ad budget and top spots in your channel. Group C are candidates for review, not for immediate removal (rules below).

## XYZ analysis: how stable are sales

ABC answers "how much profit", XYZ answers "how predictable". For each SKU, calculate the coefficient of variation of monthly sales: standard deviation / mean × 100%. Commonly used cut-offs: X — up to 10% (stable), Y — 10–25%, Z — above 25% (erratic or seasonal).

Illustrative example, 6 months of sales (units):

- SKU-01: 100, 110, 90, 105, 95, 100 → mean 100, deviation about 6.5 → coefficient ~7%, **X**.
- SKU-08: 20, 80, 10, 60, 5, 45 → mean ~37, deviation about 27 → coefficient ~74%, **Z**.

In Google Sheets this takes two formulas: STDEV.P and AVERAGE.

## ABC and XYZ together: an action matrix

| Group | X (stable) | Y (variable) | Z (erratic) |
|---|---|---|---|
| A | Constant stock, automatic reorder | Hold a larger safety stock | Plan by season, find the cause |
| B | Standard stock | Monthly review | Work in small batches |
| C | Minimal stock | Made to order or small batches | Candidate for removal |

AX items are the backbone of the store; running out of them is the most expensive mistake. CZ items freeze cash and eat managers' time.

## Dead stock: how to find it and what it costs

Dead stock is product that hasn't sold for a set period. Choose the period yourself: 60 days for fast movers, 120–180 days for slow categories. Every month, filter by the "date of last sale" column.

Illustrative example: 300 units in the warehouse at a unit cost of 80,000 soums. That is 24,000,000 soums of frozen cash. If the same money were in a group A product that turns over once a month at a 35% margin, it could earn about 8,400,000 soums of gross profit per month. The real cost of dead stock is exactly that lost opportunity, plus warehouse space and the product ageing.

What to do with dead stock:

- **Add it to a bundle:** as a gift or a cheap add-on with an A product.
- **A limited promotion:** a short offer with margin calculated in advance — see [Flash sales for an online store: urgency without fake timers](/en/blog/flash-sales/).
- **Another channel:** a marketplace, a wholesale buyer, an outlet.
- **Write it off:** if every other option earns less than the cost of storing it.

Most important: write down why the dead stock appeared — the wrong size mix, poor photos, too high a price, or the trend passed. Base the next purchase on that conclusion.

## Size and colour variants

Variants meet demand but split your stock. Each new colour increases inventory and the risk that "one size ran out". Practical rules:

- For a new model, start with 2–3 core colours and the best-selling sizes, then expand based on sales data.
- Take size ratios for orders from past sales, not "equal amounts of each".
- Judge a slow variant separately from the model: the model can be in group A while one of its colours is in C.
- On the site and in the catalogue, show variants on a single product page — better for SEO and ads too. More in [Ecommerce SEO: category pages, product pages and filters](/en/blog/ecommerce-seo/).

## When to cut an item

Automatically deleting a group C item can be a mistake. First answer these questions:

| Question | If "yes" |
|---|---|
| Is it bought together with other products? | Keep it — it lifts average order value |
| Is it new (under 3 months)? | Wait another period, check photos and description |
| Is it seasonal? | Judge it by season, not by year |
| Is it a "front door" product in ads or the catalogue? | Check whether it brings new customers |
| None of the above, and C/Z for 2 periods in a row? | Don't reorder; sell off the remaining stock |

Run through this table each quarter and record the decision. Cutting the assortment often doesn't reduce profit; it frees cash for A products and simplifies warehouse, photo and content work.

To connect weekly sales with this analysis, use the dashboard from [Ecommerce analytics: key metrics, funnel and a weekly dashboard](/en/blog/ecommerce-analytics/). And point catalogue ads at A and B products: [Meta catalog ads: feed, product sets and retargeting](/en/blog/meta-catalog-ads/).

## Questions and answers

### How often should I run an ABC analysis?

Once a quarter is enough for most stores. If the assortment changes fast (fashion, trend products), monthly. A very short period gives random results.

### Why profit rather than revenue?

Because two products can bring the same revenue while one earns twice the profit. Cash and warehouse space should go to the product that makes money.

### How many SKUs is optimal?

There is no universal number. A useful test: can you keep enough stock of every SKU, does each have good photos and a description, and do your managers know it? If not, your assortment is bigger than you can manage.

### Do I need special software?

Google Sheets is enough to start: a SKU list, monthly sales and unit costs. Warehouse software or a CRM export speeds things up, but the logic is the same.

## Conclusion

Assortment management is routine work: tidy SKU names, an ABC/XYZ analysis every quarter, a monthly dead stock check and clear rules for cutting items. The result is cash working in the products that earn, and ads focused on your best sellers. If you'd like to review together how to point ads and content at your group A products, book a free audit with Level Marketing.

## More on this topic

- [Margin vs markup: the difference, formulas and a conversion table](/en/blog/margin-vs-markup/)
- [Meta catalog ads: feed, product sets and retargeting](/en/blog/meta-catalog-ads/)
- [Ecommerce SEO: category pages, product pages and filters](/en/blog/ecommerce-seo/)
