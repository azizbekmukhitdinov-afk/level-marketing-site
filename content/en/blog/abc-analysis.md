---
title: ABC analysis: a 10-product example with Sheets formulas
description: ABC analysis step by step: a worked 10-product example, ready Google Sheets formulas, the ABC XYZ matrix with actions, customer analysis and six common mistakes.
date: 2026-12-06
slug: abc-analysis
type: article
tags: ABC analysis, XYZ analysis, inventory, assortment, sales
key: abc-tahlil
rubric: sotuv
---

ABC analysis is a way to sort products or customers into three groups by their contribution: A brings about 80% of the profit, B the next 15% and C the last 5%. It shows which products must never run out and which ones only keep your money locked up in the stockroom.

## What ABC analysis is for

It helps you divide money and attention by contribution instead of equally. It rests on the Pareto principle: a small share of causes produces most of the result. "80/20" is an observation, not a law, and your own split may be 70/30 or 85/15.

The analysis answers three practical questions:

- **Buying:** what do we order every week, and what once a month?
- **Advertising:** which products get the content and the ad budget?
- **Dropping:** which product can make way for a new one?

The question decides what you measure:

| Question | What to measure |
|---|---|
| Which product feeds the business? | Gross profit |
| How should we divide storage space? | Units or volume sold |
| Which customer needs a personal manager? | Gross profit per customer |
| Which supplier should we negotiate with? | Purchase amount |

Most people use revenue and get it wrong. You'll see why in a moment.

## ABC analysis example: 10 products

A homeware shop, three months of sales: revenue of 500 million soums and gross profit of 150 million (illustrative example). The limits: a cumulative share up to 80% is A, up to 95% is B, the rest is C.

| Product | Revenue, million | By revenue | Gross profit, million | Share of profit | Cumulative | By profit |
|---|---|---|---|---|---|---|
| Tea set | 95 | A | 38 | 25.3% | 25.3% | **A** |
| Cauldron | 130 | A | 26 | 17.3% | 42.7% | **A** |
| Containers | 60 | A | 24 | 16.0% | 58.7% | **A** |
| Frying pan | 75 | A | 21 | 14.0% | 72.7% | **A** |
| Thermos | 35 | B | 14 | 9.3% | 82.0% | **B** |
| Knives | 40 | A | 12 | 8.0% | 90.0% | **B** |
| Dish rack | 18 | C | 6 | 4.0% | 94.0% | **B** |
| Towel | 25 | B | 4 | 2.7% | 96.7% | **C** |
| Cutting board | 12 | C | 3 | 2.0% | 98.7% | **C** |
| Tablecloth | 10 | C | 2 | 1.3% | 100% | **C** |

Four products (A) bring 72.7% of the profit, three (B) bring 21.3% and three (C) bring 6%. The interesting part is that three products change group when you change the measure:

- **The towel** is B by revenue but C by profit: 25 million of sales leaves just 4 million.
- **The dish rack** is C by revenue but B by profit: it sells little, yet 18 million brings 6 million.
- **The knives** drop from A to B.

A shop that went by revenue, ordered more towels and dropped the dish racks would lose profit. So first get your [cost price](/en/blog/how-to-calculate-cost-price/) right, and don't mix up [margin and markup](/en/blog/margin-vs-markup/).

## ABC analysis in Google Sheets: ready formulas

Export your sales from the till or CRM: product names in column A, revenue in B, gross profit in C. Row 1 holds the headings and the products are in rows 2–11. Enter three formulas and drag them down.

| Cell | Formula | What it gives |
|---|---|---|
| D2 | `=C2/SUM(C$2:C$11)` | Share of profit |
| E2 | `=SUMIF(C$2:C$11,">="&C2)/SUM(C$2:C$11)` | Cumulative share |
| F2 | `=IF(ROUND(E2,4)<=80%,"A",IF(ROUND(E2,4)<=95%,"B","C"))` | Group |

The formula in E2 needs no sorting: for each product it adds up the profit of everything that is at least as large. Paste in a new month and the groups update themselves. If your sheet uses Russian or Uzbek settings, replace the commas between arguments with semicolons. The same formulas work in Excel.

If you have 500 products rather than 10, write 501 instead of 11.

## ABC XYZ analysis: adding stability

ABC shows how much a product brings; XYZ shows how predictable its demand is. XYZ uses the coefficient of variation over six months of sales: standard deviation ÷ average. X is up to 10%, Y is 10–25% and Z is above 25%.

With monthly units in columns G–L:

- M2: `=STDEV.P(G2:L2)/AVERAGE(G2:L2)`
- N2: `=IF(M2<=10%,"X",IF(M2<=25%,"Y","Z"))`
- O2: `=F2&N2`

| Product | Units sold over 6 months | Variation | Group |
|---|---|---|---|
| Tea set | 40, 44, 38, 42, 41, 35 | 7.2% | **AX** |
| Cauldron | 30, 36, 24, 33, 27, 30 | 12.9% | **AY** |
| Thermos | 10, 12, 20, 40, 58, 40 | 57.9% | **BZ** |
| Towel | 20, 5, 31, 12, 4, 48 | 77.7% | **CZ** |
| Tablecloth | 10, 11, 9, 10, 11, 9 | 8.2% | **CX** |

Look at the thermos: it isn't erratic, it's seasonal and grows towards winter. The formula calls both Z. So compare any A or B product marked Z with the same months of last year by hand.

### What to do in the 9 cells

| | X — stable | Y — variable | Z — erratic |
|---|---|---|---|
| **A** | Must never run out: automatic orders, weekly checks | Keep 1–2 weeks more stock | Plan by hand, agree on fast delivery |
| **B** | Standard order twice a month | Monthly order, small stock | One batch before the season |
| **C** | Small amounts, the simplest order | Sell it in a bundle | Bring it to order or drop it |

### What it means in money

The tea sets sold in the quarter cost 57 million soums (95 − 38), and there is 9.5 million in stock: 9.5 ÷ 57 × 90 = 15 days of supply. The towels sold cost 21 million, and there is 18 million in stock: 77 days. The most profitable product runs out in two weeks; the one with the lowest margin lies there for two and a half months.

Bring both to 30 days. Towels go from 18 to 7 million, which frees 11 million. Tea sets get 9.5 million more. Stock of the main product has doubled **with no new money**. For reorder points see [inventory planning](/en/blog/inventory-planning/); for rules on dropping products see [SKU and assortment management](/en/blog/sku-assortment-management/).

## ABC analysis of customers

Customers can be sorted with the same formulas: just put customer names instead of products. Take a wholesaler with 50 customers and 200 million soums of gross profit a year (illustrative example):

| Group | Customers | Gross profit | Share | What to do |
|---|---|---|---|---|
| A | 9 | 158 million | 79% | Personal manager, a monthly talk, a yearly contract |
| B | 15 | 31 million | 15.5% | A plan to move them to A: offer related products |
| C | 26 | 11 million | 5.5% | Bot, catalogue and online orders, little manual work |

If one customer brings more than a third of your profit, that customer is not only an A but also a risk. To see who bought last and when, use [RFM analysis](/en/blog/rfm-analysis/); for how to talk to each, see [types of customers](/en/blog/types-of-customers/).

## Six mistakes in ABC analysis

- **Using one month.** A sale or a holiday distorts the picture. Take at least 3 months, ideally 6–12.
- **Putting new products in C.** They haven't had time to sell. Keep them out for the first three months.
- **Dropping C at once.** If people buy the tablecloth with the tea set, it sells an A product. Check the receipts first.
- **Counting out-of-stock products as C.** The demand was there; the stock wasn't. Mark those days.
- **One product brings over 80%.** The formula won't call it A, so set it by hand, and worry about that dependence.
- **Analysis without a decision.** Write down three things each time: what to add, what to cut, what to drop.

## Questions and answers

### How often should I do an ABC analysis?

Every quarter, and before the season if your business is seasonal. With the formulas ready, it takes half an hour: load the sales and see which products changed group.

### Can I change the 80/15/5 limits?

Yes. With a very wide range you can use 70% for A. What matters is to choose the limits once and compare periods by them.

### What is the difference between ABC and XYZ?

ABC measures contribution and XYZ measures stability. Buying needs both; for advertising ABC is often enough.

### Does ABC analysis work for services?

Yes, list your services instead of products. In a salon or clinic, divide gross profit by the specialist's hours: an expensive service may take so long that it ends up in C.

## Conclusion

ABC analysis shows what brings the profit, and XYZ shows how confidently you can plan it. Export three months of sales today, add the three formulas on gross profit and shift your stock towards A. Whether your ad budget works for those same products is something Level Marketing can check in a free audit.

## More on this topic

- [SKU and assortment management: ABC/XYZ analysis and dead stock](/en/blog/sku-assortment-management/)
- [Inventory planning: reorder point, safety stock and lead time](/en/blog/inventory-planning/)
- [RFM analysis in Google Sheets: scoring customers 1–5](/en/blog/rfm-analysis/)
