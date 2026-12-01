---
title: Inventory planning: reorder point, safety stock and lead time
description: Inventory planning for a small business: reorder point, safety stock, supplier lead time from China and Turkey, seasonality and a simple weekly spreadsheet.
date: 2026-12-01
slug: inventory-planning
type: article
tags: inventory, stock management, ecommerce, planning
key: tovar-zaxirasini-rejalashtirish
rubric: biznes
---

Retail has two classic pains: a product sells out and the customer goes to a competitor, or a product sits in the warehouse and freezes your cash. Both usually have the same cause — stock is planned by gut feeling. In this article we calculate the reorder point, safety stock and lead time with simple formulas, then build a spreadsheet you can update in 15 minutes a week.

## Stockout or overstock: which costs more

Many owners only see one of the two risks. Some buy a big batch "so it doesn't run out", others buy a small one "so the money isn't frozen". In fact both mistakes have a price, and you can calculate it.

| Mistake | Direct loss | Hidden loss |
|---|---|---|
| Stockout | Margin on units you couldn't sell | Ads run for nothing, the marketplace listing drops in search, the customer doesn't come back |
| Overstock | Frozen cash, storage costs | Clearance discounts, items going out of date, no money for new products |

A simple rule: for fast-moving, high-margin products a stockout is more expensive; for slow, fashion or seasonal products overstock is. That is why one rule for the whole range doesn't work.

We covered how overstock hits cash in the article on the [cash gap](/en/blog/cash-gap/): there is profit on paper, but the money is sitting in boxes.

## The key terms

Before the formulas, let's agree on the vocabulary.

| Term | Meaning | Where it comes from |
|---|---|---|
| Average daily sales | Units sold on an average day | Last 4–8 weeks, excluding days when the item was out of stock |
| Maximum daily sales | A normal peak day | Best days in the same period (excluding promotions) |
| Lead time | From the day you order to the day the item is on sale | History of previous batches |
| Safety stock | A buffer against delays and demand spikes | Formula |
| Reorder point | The stock level at which you place a new order | Formula |
| In transit | Paid for but not yet in your warehouse | Supplier correspondence |

The most common mistake is in the first row. If the item was missing for 10 days and you count those days as "0 sales", demand looks artificially low and the next order is too small again. It becomes a loop.

## Lead time from China and Turkey: what it includes

When a supplier says "delivery in 20 days", they usually mean time on the road. You need the full lead time — from the day you place the order to the day the product can be sold. It has several stages:

- **Agreement and payment:** price, sample, invoice, transfer.
- **Production or picking:** short if the goods are in stock, long if they are made to order.
- **Consolidation:** the cargo company waits to fill a shared shipment.
- **Transit:** road, rail or air.
- **Customs clearance:** fast with correct documents, delayed with mistakes.
- **Warehouse intake:** counting, sorting, labelling, sending to a marketplace warehouse.
- **Going live:** photos, listing, adding to the website.

For every batch, record two dates: the order date and the date the product went on sale. After 3–4 batches you will have an average and a longest lead time. Track China and Turkey separately: route, transport type and season (pre-holiday, New Year) change lead times noticeably. Ask your supplier and cargo company for stage-by-stage estimates, not one overall number.

## Formulas: safety stock and reorder point

For small and mid-sized businesses the clearest method uses the gap between maximum and average values.

| Metric | Formula |
|---|---|
| Safety stock | (max daily sales × longest lead time) − (average daily sales × average lead time) |
| Reorder point | average daily sales × average lead time + safety stock |
| Available stock | on hand + in transit − reserved orders |
| Order quantity | average daily sales × days of cover + reorder point − available stock |
| Days of cover | available stock ÷ average daily sales |

This method is conservative: it combines the worst day and the longest delivery. That is right for your core products; for slow sellers you can cut safety stock by half. The statistical method (with standard deviation and a service level) is more precise, but it needs several months of clean sales history.

## A worked example

Illustrative example: a women's handbag imported from Turkey.

- Average daily sales: 10 units, maximum: 14.
- Average lead time: 30 days, longest: 40.
- Landed cost: 180,000 soums, selling price: 320,000 soums.

The calculation:

- Safety stock = 14 × 40 − 10 × 30 = 560 − 300 = **260 units**.
- Reorder point = 10 × 30 + 260 = **560 units**.
- 500 on hand, 0 in transit, 20 reserved → 480 available. That is below 560, so the order is already late.
- An order covering 45 days of sales: 10 × 45 + 560 − 480 = **530 units**, i.e. 530 × 180,000 = 95.4 million soums.

Now compare the cost of the two mistakes. If the order is 10 days late and the bag is missing for 7 days, 70 units go unsold: 70 × (320,000 − 180,000) = 9.8 million soums of lost margin, plus the ads that kept running. If instead you buy 900 units rather than 530, the extra 370 bags — 66.6 million soums — sit in stock for about 37 days. That money could have been working in a faster-selling product.

These numbers turn the choice into a conscious one: you see which mistake costs you more and tune safety stock accordingly.

## How to account for seasonality

Average daily sales come from past weeks, but you will sell the stock in the future. With a 30–40 day lead time, you are ordering today for next month's demand. In a seasonal business this is decisive.

A simple tool is the seasonal index:

| Step | What to do |
|---|---|
| 1 | List last year's sales by month |
| 2 | Find the monthly average |
| 3 | Index = the month's sales ÷ the monthly average |
| 4 | Next month's plan = current daily sales × next month's index ÷ current month's index |

Illustrative example: if November's index is 1.0 and December's is 1.6, plan December at 16 units a day, not 10. Mark Navruz, back-to-school, New Year and Black Friday in advance using the [marketing calendar 2027](/en/blog/marketing-calendar-2027-uzbekistan/), and check promotions against our guide to [Black Friday for business](/en/blog/black-friday-for-business/): if a promotion lifts sales, stock has to be raised in advance too. For building the demand forecast itself, see [sales forecasting](/en/blog/sales-forecast/).

## The weekly spreadsheet: 10 columns

You don't need special software. In Google Sheets or Excel these columns are enough:

| Column | Content |
|---|---|
| SKU | Product code and variant (colour, size) |
| On hand | Units in the warehouse |
| In transit | Units on the way |
| Reserved | Unpaid or picking orders |
| Average daily sales | Last 28 days, excluding stockout days |
| Max daily sales | Normal peak day in the same period |
| Lead time (average / longest) | From batch history |
| Reorder point | Formula |
| Days of cover | Available stock ÷ daily sales |
| Status | "Order", "OK", "Overstock" |

Put a simple rule in the status column: available stock below the reorder point means "Order"; more than 90 days of cover means "Overstock". For overstock items, plan ads, bundles or a discount. If you update the sheet on the same day as your [sales reports](/en/blog/sales-reports/), it takes 15 minutes.

## Common mistakes

- **Forgetting stock in transit.** If you ignore what is on the road, you order twice.
- **One rule for every SKU.** Your core 20% of products and the rest need different safety stock.
- **The minimum order quantity (MOQ) trap.** When a supplier says "cheaper from 1,000 units", compare the discount with the cost of frozen cash.
- **No link to marketing.** Ads keep running on a sold-out item, or a promotion is announced without stock.
- **Thinking only in totals.** "We have 200 million soums of stock" says little. Look at how many days each SKU will last.
- **Not checking cash.** Before a large order, line up payment dates with your [cash flow statement](/en/blog/cash-flow-statement/).

## Questions and answers

### How often should I update the spreadsheet?

Once a week is enough. During the season or a big promotion, twice a week. The important thing is the same day and the same data source every time.

### What about a new product with no history?

Buy a small first batch and watch sales for 3–4 weeks. In the meantime use a similar product as a reference, but keep a larger safety stock because uncertainty is higher.

### How do I count stock in a marketplace warehouse?

Keep a separate row for each warehouse: your own and the marketplace's. Shipping to the marketplace warehouse is a separate stage and its time is added to the lead time.

### Is Excel enough, or do I need software?

Up to 100–200 SKUs a well-built spreadsheet is enough. With more SKUs or several warehouses, inventory software saves time, but the formulas stay the same as in this article.

## Conclusion

Inventory planning isn't complex maths: average and maximum sales, a real lead time, safety stock and a weekly spreadsheet. This routine reduces both stockouts and cash frozen in the warehouse, and helps you point your ads at products you actually have. If your advertising isn't connected to stock and margin, book a free audit with Level Marketing — we'll look together at how much money each product brings in from ads.

## More on this topic

- [Sales forecasting: pipeline, run-rate and seasonality](/en/blog/sales-forecast/)
- [Cash gap: why a profitable business runs out of money](/en/blog/cash-gap/)
- [Margin vs markup: the difference, formulas and a conversion table](/en/blog/margin-vs-markup/)
