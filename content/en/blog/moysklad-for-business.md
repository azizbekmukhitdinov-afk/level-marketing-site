---
title: MoySklad in Uzbekistan: prices in soums, cash desk and stock
description: What MoySklad is, moysklad.uz plans in soums as of December 2026, E-POS fiscal cash desk, integrations, 10 checks for the trial and when Excel is enough.
date: 2026-12-12
slug: moysklad-for-business
type: article
tags: MoySklad, inventory software, trade accounting, E-POS, stock control
key: moysklad-biznes-uchun
rubric: sotuv
---

MoySklad is a cloud system for stock and trade accounting: warehouse, purchasing, sales, cash desk and reports run in the browser. There is a separate site for Uzbekistan, moysklad.uz, which shows Russian and Uzbek languages, plans in soums, the E-POS fiscal cash desk and Uzum integration (as of December 2026). The official pages do not mention AI features.

## What MoySklad is and whether it officially works in Uzbekistan

What the site [moysklad.uz](https://moysklad.uz) confirms: it is localised for Uzbekistan, shows a +998 phone number and support@moysklad.uz, and the company calls itself an IT PARK resident. There is an RU/UZ language switch. The words "official representative" are not used on the site, so before signing ask the manager about the legal entity and payment method.

The site names: stock accounting and stocktaking, automatic replenishment to a minimum balance, purchase planning, cash desk, online control of trade, customer records, solutions for wholesale, retail and production.

## How much MoySklad costs: plans in soums, December 2026

Plans are on [moysklad.uz/subscription](https://moysklad.uz/subscription/) in soums. The page says a 25 % discount for paying a year upfront applies until 29 December; below are the monthly prices without it.

| Plan | Per month (soums) | Promo price when paying for a year |
|---|---|---|
| Free | 0 | 0 |
| Start | not shown on the page | 69,300 (annual payment only) |
| Basic | 196,000 | 147,000 |
| Pro | 574,000 | 430,500 |
| Corporate | 1,372,000 | 1,029,000 |

A few more concrete facts from the same page: the free plan is "always free" and limited to 5 users, 100 products, 100 counterparties and 100 documents; on paid plans the number of products, counterparties and documents is shown as unlimited; individual user rights start at Pro, the online store and templates at Basic. A 14-day trial is shown for paid plans. The home page describes the free plan differently: "2 points of sale and 5 employees, no time limit". Figures may differ between pages, so open the current page yourself before calculating. Extra modules (CRM, production, finance) are connected for a separate monthly fee, and which module is included in which plan we could not read reliably, so confirm it at the demo.

## Fiscal cash desk and integrations: what is confirmed

The home page says the E-POS online cash desk registers sales with Uzbekistan's tax authority, issues a fiscal receipt with a QR code, prints on X-print devices and works offline. Integrations named: Uzum (products, stock, orders, invoices), Wildberries, Didox (e-invoices), a Telegram bot, an online store, payment QR codes of Click, Payme, Anor and Uzum, and AslBelgisi (product marking).

On AI: the home pages of moysklad.uz and moysklad.ru do not mention AI features. So you do the analysis in an outside AI on an exported table, for example with the prompts from [AI for procurement and warehouse: 5 tasks and prompts](/en/blog/ai-for-procurement-and-warehouse/).

A practical prompt: "Below is a 90-day table: product, units sold, stock, cost, price. For each product calculate average daily sales, how many days the stock lasts and the margin. List separately 10 products with under 14 days of stock but a high margin." Remove customer names and phones before uploading, and check 2–3 result rows by hand in Excel.

## 3 jobs MoySklad does

**1. Stock by warehouse.** Keep each warehouse separate (shop, central, returns). If a product sits in three places, before writing "in stock" in an ad look at the stock of the warehouse you actually sell from, not the total.

**2. Purchasing by reorder point.** Formula: point = daily sales × lead time in days + safety stock. Illustrative example: 6 units a day, lead time 10 days, safety stock for 4 days (24 units). Point = 6 × 10 + 24 = 84 units. When stock hits 84, order. The site names automatic replenishment to a minimum balance and purchase planning; check setup details during the trial. The formula is explained in [Inventory planning: reorder point, safety stock and lead time](/en/blog/inventory-planning/).

**3. Profit by product.** Profit = selling price − cost. For cost to be right, enter the real purchase price in goods-receipt documents. Illustrative example: a product bought for 120,000 soums sells for 168,000 soums, margin 48,000 soums (28.6 % of the selling price). Put only products with enough margin into ads.

## How MoySklad data connects to marketing

A stock program serves a marketer in three decisions. First, what to advertise: once a month export the list of products with good sales, enough margin and stock, and build ads from it. Second, when to stop: when stock reaches the reorder point, reduce or change the ad, otherwise the customer hears "none left". Third, judging a promotion: compare sales, average cheque and margin during the promotion with the previous period.

To work with customers, documents need a counterparty card: phone, purchase date, amount. With those three columns you can do [RFM analysis](/en/blog/rfm-analysis/) or simple segmentation. Every cheque rung up for a "customer without a card" is lost to marketing. Give the cashier a rule: ask for and enter a phone number, and offer a small bonus or discount in return.

## From Level Marketing's experience: stock accounting and ads in B2B and wholesale

Level Marketing is a marketing agency in Tashkent, 3 years old, with more than 200 projects, and we have managed over $700,000 of ad budgets in Meta accounts. We have 10+ B2B and production projects: across our ad accounts the average lead cost is $1.89 (about $37,000 spent and roughly 20,000 leads), $1.33 in the regions and $2.18 in Tashkent. In electronics and tools stores it is $0.39. These are ad numbers, not sales.

A working rule for B2B: a wholesale buyer more often calls than fills in a form, so a call button can work better than a form. But if the manager who picks up does not know the stock, the lead is lost. Make stock and the price list open on the manager's phone: the customer asks, the answer is "in stock, this price, delivery tomorrow". We insist on replying to a lead within 30 minutes, but speed only matters with correct stock data.

The second rule: in the ad report look not at the number of leads but at the number that reached a document in the accounting system (order, invoice). Our public wholesale-tools case is [TEH case: a power tools wholesaler goes online — 18,661 enquiries at $0.51 each](/en/blog/case-teh-power-tools/). If you want your warehouse and ads reviewed together, [request a free audit](/en/request/).

## 10 checks during the free trial

1. Import the product base from Excel: names, SKUs, barcodes and cost price landed correctly?
2. Does cost price update when you enter a receipt?
3. Does a transfer between two warehouses change stock correctly?
4. Print a test receipt through E-POS, including with the internet off.
5. Set permissions so a cashier cannot see cost price and profit (this may require the Pro plan).
6. Compare the "profit by product" report with 10 real sales in Excel.
7. Does a low-stock alert or automatic order work?
8. Does the Uzum or online-store integration update stock on a real product?
9. Can reports be exported to Excel/CSV?
10. What happens to the data if you downgrade or stop the subscription?

## When Excel is enough and when you need a system

| Situation | Excel is enough | You need a system |
|---|---|---|
| Number of products | up to 100–200 | over 500 |
| Warehouses | one | two or more |
| Cash desk | none or simple | fiscal receipt required |
| Staff | 1–2 people | 3 or more, permissions needed |
| Marketplace | none | stock must sync with Uzum or a site |

If you only issue wholesale invoices and handle fewer than 10 documents a day, you can start with Excel. When a stock error stops ad-driven sales, it is time to move. For bigger systems see [What is ERP: modules, ERP vs CRM and a requirements list](/en/blog/what-is-erp/); for leads and deals see [What a CRM is and which one suits a small business](/en/blog/crm-for-small-business/).

## Questions and answers

### Does MoySklad work in Uzbekistan?

The site moysklad.uz is built for Uzbekistan: plans in soums, E-POS cash desk, Uzum, Didox and AslBelgisi integrations. Confirm legal details with the manager.

### Is MoySklad free?

There is a free plan, with limits. The site shows 5 users and limits on products and documents; check them on the current page.

### Does MoySklad have an API?

The site footer links to developer resources at dev.moysklad.ru. Check the breadth of features in the documentation.

### Does MoySklad have AI?

The home pages of the official sites do not mention AI features. New ones may have appeared since.

## Conclusion

MoySklad is a real option for a trading business that wants to move stock accounting out of Excel and put cash desk and warehouse in one place; Russian and Uzbek languages, plans in soums and E-POS are confirmed. Run the 10 checks above during the trial, then connect stock and profit to your ad decisions. To review your ads together with warehouse data, use Level Marketing's free audit.

## More on this topic

- [Inventory planning: reorder point, safety stock and lead time](/en/blog/inventory-planning/)
- [What is ERP: modules, ERP vs CRM and a requirements list](/en/blog/what-is-erp/)
- [AI for procurement and warehouse: 5 tasks and prompts](/en/blog/ai-for-procurement-and-warehouse/)
