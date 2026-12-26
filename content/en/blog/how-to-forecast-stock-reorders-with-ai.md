---
title: How to forecast stock reorders with AI: formula and prompts
description: How to forecast stock reorders with AI: the data to prepare, the reorder point formula, prompts to copy for ChatGPT and a checked example in so‘m.
date: 2026-12-27
slug: how-to-forecast-stock-reorders-with-ai
type: article
tags: AI, inventory, reorder point, ChatGPT
key: chatgpt-bilan-inventarizatsiya-va-buyurtma-nuqtasini
rubric: biznes
cohort: biz3
---

To forecast stock reorders with AI, upload a clean table of daily sales and stock and ask the model to calculate, for each item, when to reorder and how much. ChatGPT speeds up the arithmetic and flags odd values, but counting the warehouse, confirming supplier lead time and approving the purchase remain your job.

## What data you need

You need at least three to six months of daily sales, current stock and the real lead time. Put them in one table:

| Column | Example | Note |
|---|---|---|
| Item code | CH-014 | a stable code, not a name |
| Date | 2026-11-03 | one row per day |
| Units sold | 12 | net of returns |
| Closing stock | 240 | zero days matter |
| Lead time, days | 10 | order to warehouse |
| Units on order | 0 | bought but not received |

Zero sales on a day when the item was out of stock does not mean there was no demand. Mark those days, or the average comes out too low. For counting procedure see [What is a stocktake? Steps, timing and report](/en/blog/what-is-a-stocktake/).

## The reorder point formula

Reorder point = average daily sales × lead time + safety stock. A simple safety stock method is: maximum daily sales × longest lead time − average sales × average lead time.

Illustrative example: average sales are 12 units, lead time 10 days, the busiest day 18 units and the longest delivery 14 days.

- Safety stock: 18 × 14 − 12 × 10 = 252 − 120 = 132 units.
- Reorder point: 12 × 10 + 132 = 252 units.
- Stock of 240 is below 252, so it is time to order.

If you hold 30 days of cover, the order quantity is 12 × (30 + 10) + 132 − 240 − 0 = 372 units. At a purchase price of 18,000 so‘m that is 6,696,000 so‘m. The logic is explained in [Inventory planning: reorder point, safety stock and lead time](/en/blog/inventory-planning/).

## Prompts to copy

A good prompt states the formula and asks for the working. Try these:

1. "For every item code in the table, calculate average and maximum daily sales. Leave days with zero stock out of the average and list them separately."
2. "Calculate the reorder point: average sales × lead time + (maximum sales × maximum lead time − average sales × average lead time). Show each step in its own column."
3. "List items where stock plus units on order is below the reorder point, with days of cover left and a suggested quantity."
4. "Find sudden spikes in sales and ask me the reason for each. Do not invent reasons."

Example output (illustrative): "CH-014: stock 240, reorder point 252, 20 days of cover, order 372 units."

## From Level Marketing's experience: plan ads and stock together

Level Marketing is a three-year-old marketing agency in Tashkent with more than 25 specialists. Across our ad accounts, electronics and tools stores spent about $12,000 and received roughly 30,000 leads, an average of $0.39 per lead. That is the cost of an ad enquiry, not of a sale. The practical lesson for a warehouse is that enquiries can rise quickly once ads go live, and the average from quieter months stops being reliable. We therefore advise recalculating the reorder point for higher demand before a promotion and checking stock of advertised items daily. A public example from wholesale tools is [TEH case: a power tools wholesaler goes online — 18,661 enquiries at $0.51 each](/en/blog/case-teh-power-tools/). If you want your ad plan checked against your stock, [request a free audit](/en/request/).

## How to check the result

Calculate three items by hand and compare them with the answer. Then confirm:

- the number of days matches the date range;
- out-of-stock days are excluded from the average;
- lead time is counted in calendar days;
- seasonal items use the same period of the previous year.

Keep customer names, phone numbers, bank details and confidential supplier terms out of the file. Item codes and numbers are enough. Before uploading company data, check the data controls on your ChatGPT plan.

## When a spreadsheet is no longer enough

With hundreds of items or several branches, weekly file uploads invite mistakes. Set a minimum stock alert in your inventory system and keep ChatGPT for the monthly review. [Stock table template: receipts, issues and balance](/en/blog/stock-table-template/) is a simple starting point.

## ABC grouping: which items to calculate first

Not every item needs the same attention, so start with those that bring most of the revenue. Ask ChatGPT to sort items by monthly revenue and calculate the cumulative share. A common practical split looks like this, and you can move the boundaries.

| Group | Cumulative revenue share | Control | Stock policy |
|---|---|---|---|
| A | up to about 80% | check daily | calculated safety stock |
| B | next 15% | weekly | reorder point is enough |
| C | last 5% | monthly | small batch or order on demand |

If a slow item falls into group C but customers visit the shop for it, move it up by hand. A salesperson knows that; a spreadsheet does not. At month end, note how often an item ran out despite the reorder point and how many items sat unsold, then adjust safety stock for that group.

## Questions and answers

### Can ChatGPT predict demand on its own?
It calculates the average and variation from history. It knows nothing about a planned promotion, a price change or a new competitor unless you tell it.

### How often should I recalculate?
Weekly for fast movers, monthly for slow ones, and immediately when a supplier's lead time changes.

### What about a new item with no history?
Use a similar item as an assumption, order a small batch and replace the estimate with real figures after a few weeks.

## Conclusion

With a clean sales table, a written formula and a manual check, ChatGPT produces a purchase list quickly. If demand depends on advertising, plan the two together; we can look at that link during an audit.

## More on this topic

- [Inventory planning: reorder point, safety stock and lead time](/en/blog/inventory-planning/)
- [Stock table template: receipts, issues and balance](/en/blog/stock-table-template/)
- [What is a stocktake? Steps, timing and report](/en/blog/what-is-a-stocktake/)
