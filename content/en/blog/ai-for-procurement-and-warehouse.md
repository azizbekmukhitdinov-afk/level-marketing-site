---
title: AI for procurement and warehouse: 5 tasks and prompts
description: AI for purchasing and warehouse in a small company in Tashkent: supplier comparison, RFQ letters, demand forecast, reorder point, stock-count gaps. Prompts and a 2-week plan.
date: 2026-12-11
slug: ai-for-procurement-and-warehouse
type: article
tags: AI for procurement, AI for warehouse, inventory, suppliers, reorder point
key: xaridlar-va-ombor-uchun-suniy-intellekt
rubric: biznes
---

AI for procurement and warehouse is a chat assistant that helps compare suppliers, write a price request, estimate demand from sales history and analyse stock-count discrepancies. It does not place orders or sign contracts: checking the numbers and deciding stay with a person. Below are 5 tasks, ready prompts and a 2-week plan.

## AI for purchasing and warehouse: what it can do, a table

In a small company the buyer and the storekeeper are often one or two people. AI takes the spreadsheet and letter work off them. Every task runs with an ordinary chat assistant and Excel or Google Sheets.

| Task | Tool type | What a human checks |
|---|---|---|
| Supplier table | Chat assistant | Price, payment terms, delivery: every figure against the original offer |
| Price request (RFQ) | Chat assistant | Technical requirements, quantity, deadline |
| Demand forecast | Chat + spreadsheet | Season, promotions, surprises |
| Reorder point | Spreadsheet formula, chat explanation | Lead time and minimum batch |
| Stock-count discrepancies | Chat + spreadsheet | The cause is checked on the shelf |

## 1. A supplier comparison table

Supplier comparison means putting offers for one product side by side: price, lead time, terms. AI merges three PDFs or messages into one table.

Prompt: "Here are the offers from [3] suppliers: [texts]. Build a table: supplier, price per unit, minimum batch, payment term, delivery time, warranty. If an offer does not say, write 'not stated'; do not guess."

Check: compare every figure with the original offer. The decision is not only price: total cost = price + delivery + the value of the payment term + defect risk. AI cannot judge a supplier's reliability: [Checking a counterparty in Uzbekistan](/en/blog/counterparty-check-uzbekistan/).

## 2. A price request to a supplier (RFQ)

An RFQ is a letter asking a supplier for a price and terms. AI writes it in one structure, so replies are easy to compare later.

Prompt: "Write a short formal letter to a supplier in [Uzbek/Russian/English]. Product: [name, size, quality requirements], quantity: [number], delivery to [city], needed by [date]. Ask for the price, minimum batch, payment and delivery terms and a reply deadline. No more than 6 sentences."

Check: a person checks the technical requirements and quantity; do not feed company details or price limits through AI into the letter.

## 3. Demand forecast from sales history

A demand forecast estimates how much will sell next month. A small company needs only a simple method: the average of the last 4–8 weeks plus an adjustment for season and promotions. AI does not build complex models: it cleans the table, writes a formula and explains the result. On formulas: [AI for Excel and Google Sheets](/en/blog/ai-for-spreadsheets/).

Prompt: "Here are 8 weeks of sales: [week — units]. Calculate the weekly average and the 4-week moving average. Give an approximate range for next week. Point out weeks with sharp jumps."

If advertising raises demand, tie the forecast to leads: [Lead forecasting](/en/blog/lead-forecasting/).

## 4. Reorder point and safety stock

The reorder point is the stock level at which a new order should be placed. The formula: daily sales × lead-time days + safety stock. Safety stock is extra stock against a delay or a spike in demand.

Prompt: "Product [name]. Average daily sales [number], lead time [number] days, possible delay [number] days. Calculate the reorder point and show the formula step by step."

Check: take the lead time from actual orders, not from the promise in an offer.

## 5. ABC analysis: where a purchasing team should start

To avoid giving every item the same attention you need ABC analysis. Group A is the few items that bring about 80% of revenue, B is the middle, C is the many low-revenue items. AI sorts sales by revenue and marks the groups.

Prompt: "Here is a table of products and monthly revenue: [table]. Sort by revenue descending and calculate the cumulative share. Mark A up to 80%, B up to 95%, the rest C."

What it gives: for group A the reorder point and safety stock are calculated strictly, while a simple rule is enough for C. That way the buyer spends time on the most expensive items. Check: recalculate the groups by hand for 3–4 items.

## From Level Marketing's experience: when ads raise demand, is the warehouse ready?

Level Marketing is a marketing agency in Tashkent, three years old. We have 25+ specialists, more than 200 projects and over $700,000 of ad budgets managed in Meta accounts. We do not run warehouses, but advertising creates demand and demand runs into stock, so purchasing and warehouse are tied directly to advertising.

Average lead cost across our ad accounts (Meta lead-form ads, periods up to November 2026): about $0.39 for electronics and tool stores, $1.89 for B2B and production. These are ad numbers, not sales. The takeaway: a cheap lead means many enquiries; when there are many enquiries, the warehouse must confirm availability fast.

| Niche | Average lead cost across our ad accounts |
|---|---|
| Electronics and tool stores | ≈ $0.39 |
| B2B and production | ≈ $1.89 |

A practical rule: before scaling ads, compare a 2-week forecast with the buyer. Our standard is to reply to a lead within 30 minutes, but if the answer is "out of stock" that speed is useless. A public case of a power-tools wholesaler: [TEH case](/en/blog/case-teh-power-tools/).

We went through about 3,000 of our own ad videos to learn which hooks work. A warehouse should likewise analyse its own data: which items leave fast.

Want to plan advertising together with stock? [Request a free audit](/en/request/).

## 6. Stock-count discrepancies

A stock-count discrepancy is the gap between the book balance and the physical count. AI does not find the cause, but it groups the gaps and suggests likely sources: a receiving error, a return, one product under two names, double counting.

Prompt: "Here is a discrepancy table: [SKU, book, counted]. Calculate the difference in units and percent, show the 10 largest and give 3 possible causes for each. Do not assert a cause; ask a question to check it."

Check: the storekeeper confirms each cause with documents and inspection. For tables with debts: [Accounts receivable and payable](/en/blog/accounts-receivable-and-payable/).

## Extra tasks: translation, documents and expiring goods

When buying abroad, correspondence with a supplier is often in English or Chinese. AI will translate a letter and summarise it, but you check the numbers and terms. To find differences between documents (invoice, delivery note), ask it to compare two files: "Show in a table the difference in quantity and price between the two documents."

For goods with a shelf life (food, cosmetics, medicine), AI sorts stock by expiry and lists the batches that should sell first. This is FIFO: first in, first out. Keep the date column in one format: with mixed formats the model makes mistakes. So bring the table to one format first.

## Illustrative example: reorder point and forecast

The numbers are illustrative. A shop sells on average 12 units of an item per day. Over the last 4 weeks: 78, 90, 84, 96 units. The average is 87 a week, or 12.4 a day.

- lead time 7 days: 12 × 7 = 84 units;
- 3 days of safety stock: 12 × 3 = 36 units;
- reorder point: 84 + 36 = 120 units.

When stock falls to 120, an order is placed. If advertising raises demand by 30%, daily sales become 12 × 1.3 = 15.6 units and the point is 15.6 × 10 = 156 units. Before the campaign you need 36 more units of stock. AI can write the formula, but the buyer checks the lead time.

## What not to give AI in purchasing and warehouse

- agreeing the final price and payment terms;
- signing a contract and judging a supplier "reliable";
- bank details and confidential price lists into a public chat: [AI and data privacy](/en/blog/ai-data-privacy/);
- accepting a number from a table unchecked: a model can be wrong, see [AI hallucinations](/en/blog/ai-hallucinations/).

For delivery and routes: [AI in logistics](/en/blog/ai-in-logistics/).

## A 2-week start plan

1. Days 1–2: collect the 20 best-selling items and their 8 weeks of sales in one table.
2. Days 3–4: for each, write the lead time from actual orders.
3. Days 5–7: calculate reorder points and discuss deviations with the buyer.
4. Days 8–10: send the same RFQ to three suppliers and ask AI to merge the replies into a table.
5. Days 11–14: run a stock count in one section and analyse the gaps.

## Questions and answers

### How do you use AI for procurement?

To merge offers into a table, write RFQs, compare prices and prepare reports. Negotiating price and terms stays with a person.

### Does AI forecast warehouse demand correctly?

From simple history it gives an approximate range. A person adds season, promotions and surprises.

### What should a storekeeper use AI for?

For grouping stock-count gaps, calculating a reorder point and explaining a stock report.

### Can I upload a supplier's offer to ChatGPT?

Without confidential prices and details, yes. Set a company policy in advance and replace names.

## Conclusion

AI in purchasing and warehouse saves time on tables, letters and calculations. Agreeing a price, choosing a supplier and confirming a count stay with a person. Start with one product group and measure for 2 weeks. To align advertising and stock, sign up for Level Marketing's free audit.

## More on this topic

- [AI in logistics: 6 tasks and ready-to-use prompts](/en/blog/ai-in-logistics/)
- [AI for Excel and Google Sheets: formulas, cleaning, pivots](/en/blog/ai-for-spreadsheets/)
- [Lead forecasting: budget, CPL trend and seasonality ranges](/en/blog/lead-forecasting/)
