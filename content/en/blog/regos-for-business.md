---
title: REGOS for business: store software, prices in soums, reports
description: What REGOS is: POS, warehouse, VCR virtual cash register, tariffs in soums as of December 2026, API and MCP. What a marketer takes from it and a worked example.
date: 2026-12-12
slug: regos-for-business
type: article
tags: REGOS, store software, POS, inventory, virtual cash register
key: regos-biznes-uchun
rubric: sotuv
---

REGOS (regos.uz) is Uzbek retail automation software for shops and chains: a cash desk (POS), warehouse, fiscal receipt and online reports for the owner in one system. The official site lists prices in soums: as of December 2026 the cheapest plan is 69,000 soums a month and the fullest is 859,000 soums (paid monthly). The site mentions no built-in AI assistant, only MCP for connecting an external one.

## What REGOS is and its modules

The official site ([regos.uz](https://regos.uz/ru)) names these parts:

- **REGOS: Online**: a browser and phone cabinet with the day's sales, returns, shop comparison, stock and money on accounts.
- **REGOS: POS**: the cash desk with barcode sales, discounts, loyalty cards, retail and wholesale prices, marking codes, scales, scanners and receipt printers.
- **REGOS: Store Management**: receiving, transfers, sales, write-offs and stocktaking.
- **REGOS: SelfPOS**: a self-service checkout.
- **REGOS: VCR**: a virtual cash register for the fiscal receipt and sales data transfer.
- API and webhooks; payment by UzQR; a catalogue of ready integrations with Uzum Market, Didox and Telegram.

Languages: Russian, Uzbek, English and Chinese. Support runs daily from 8:00 to 22:00 and the office is in Tashkent. Details change, so confirm everything in a demo.

## REGOS pricing: tariffs in soums

The figures come from [regos.uz/ru/price](https://regos.uz/ru/price), read on 12 December 2026 (monthly payment, and per month when paying for a year):

| Plan | Per month (monthly payment) | Per month (yearly payment) | Users | Warehouses and cash desks | Data period |
|---|---|---|---|---|---|
| Start | 69,000 | — | 2 | 1 and 1 | 6 months |
| Basic | 149,000 | — | 3 | 1 and 1 | 6 months |
| Plus | 299,000 | 254,600 | 10 | 1 and 1 | 12 months |
| Pro | 859,000 | 687,200 | 15 | 5 and 5 | 24 months |

What each plan opens: from Basic, loyalty programmes and customer cards, webhooks and the integration catalogue; from Plus, invoices, contracts, production and roles; MCP integration only on Pro.

Extras: a user is 25,000 soums a month, an extra cash desk or warehouse 30,000 soums a month. Connecting REGOS: POS costs 1,200,000 soums once, Store Management 1,000,000, SelfPOS 2,400,000. An hour of consulting is 220,000 soums.

The virtual cash register (VCR) has a separate subscription: according to the site, for those who signed before 15 August 2026 it rises from 75,000 to 100,000 soums a month on 1 January 2027 ([announcement](https://regos.uz/ru)). Fiscal module connection and other jobs are priced in BRV units, so ask the seller for the sum.

## Illustrative example: 12 months for one shop

Illustrative example: one location, 3 employees, REGOS: POS at the till, monthly payment.

| Item | Calculation | Soums |
|---|---|---|
| Basic plan | 149,000 × 12 | 1,788,000 |
| REGOS: POS connection | one-off | 1,200,000 |
| Total (no hardware, VCR or integrations) | | 2,988,000 |

The till computer, printer, scanner and virtual register fee are not included, so add them separately. In year one this is 2,988,000 / 12 = 249,000 soums a month; from year two there is no one-off payment. Compare it with the price of one lost or miscounted batch of goods.

## What a marketer takes from REGOS

Before you spend on ads, look at the till data. Three reports matter most:

1. **Top products (SKUs).** Which 10 items make half of sales. Advertise those.
2. **Average check.** Daily revenue divided by the number of receipts. The formula is in [average order value (AOV)](/en/blog/average-order-value-aov/).
3. **Repeat purchases.** If customers have cards you can see who came a second time.

In the demo ask whether there is a report by cashier and shift, and by margin. The site promises the day's sales and returns; verify the rest yourself. For margin formulas see [margin vs markup](/en/blog/margin-vs-markup/).

## Illustrative example: margin before a promotion

Illustrative example. A product sells for 400,000 soums with a cost of 300,000, so the margin is 100,000. In a promotion the price drops by 10% to 360,000, and the margin is 60,000, which is 40% lower.

Now add advertising. Winning one buyer costs 80,000 soums (illustrative). At the normal price: 100,000 − 80,000 = 20,000 soums profit. At the promo price: 60,000 − 80,000 = −20,000 soums loss. The ad is the same, the result is the opposite. You cannot make this calculation without cost price in the till system, so enter cost accurately in receiving documents.

## Three practical uses

**1. Stock by SKU.** Receiving, transfers, sales and write-offs change the balance, and at stocktaking the actual count is compared with the records. If an advertised product has 3 pieces left, it runs out before enquiries arrive.

**2. Sales by cashier and shift.** Permissions are set separately: a cashier may be unable to change documents. Use the report to see in which shift sales dropped.

**3. Margin report before ads.** Do not advertise a promotion without knowing how much margin remains on the item after the discount.

## Three mistakes when implementing REGOS

- **Uploading product cards in a mess.** Without a barcode, IKPU code and unit of measure neither the till nor the reports work properly. Clean the Excel file before the transfer.
- **Full rights for every cashier.** Viewing, editing and posting documents are permitted separately: a cashier needs only sales.
- **Ignoring synchronisation.** If fresh sales are missing in the records, first check the cash server status and the time of the last sync, then blame the system.

Before launch run a 3-day pilot: 20 products, 1 cashier, one day of real sales. Count each item's stock by hand and compare.

## REGOS and other inventory systems: compare by criteria

Choose by criteria, not by brand:

| Criterion | REGOS (official site) | Ask any other system |
|---|---|---|
| Fiscal receipt | VCR, UzQR, marking (IKPU) | Does it meet online cash register rules |
| No internet | POS working data stays on the till; VCR and Online need a connection | Limits of offline mode |
| Integrations | Uzum Market, Didox, Telegram, API, webhooks | The services you use |
| Price | Open tariff table | Is the price public |
| Hardware | Catalogue of terminals, printers, scanners | Does your existing hardware fit |

Other options are in [What is BILLZ](/en/blog/billz-for-business/) and [MoySklad in Uzbekistan](/en/blog/moysklad-for-business/). Cash register rules: [online cash register rules in Uzbekistan](/en/blog/online-cash-register-requirements/).

## REGOS and artificial intelligence

The official site mentions no built-in AI assistant. MCP lets you connect external AI assistants (for example Claude); it is available only on the Pro plan, and the external AI provider sets its own terms of use.

You can also use AI through an export. Remove buyers' phone numbers and send the sales table:

> Here is a shop's monthly sales table (product, quantity, cost, selling price). Calculate the top 10 products by margin, the products that sell at a loss, and the average check. Then pick 3 products to advertise and explain why.

## From Level Marketing's experience: till numbers before ads

Level Marketing is a marketing agency in Tashkent: 3 years old, more than 200 projects, over $700,000 of ad budgets managed in Meta ad accounts. Among our projects are more than 5 electronics and tools stores.

Across our ad accounts the average cost per lead-form lead in this niche is $0.39. When instalments are offered it is $0.16–0.47. In furniture and interior the average is $4.39, more than ten times higher. These are ad numbers, not sales.

| Niche | Average cost per lead |
|---|---|
| Electronics and tools stores | $0.39 |
| Furniture and interior | $4.39 |

The practical conclusion: a cheap lead pays off only if the product is in stock and the margin allows it. At $0.39 a lead the money is wasted if the item has sold out. So before a campaign take three numbers from the till system: stock, margin and average check. Calculate instalments or the promo price after margin.

Second rule: reply to a lead within 30 minutes. For a shop that means knowing stock fast: a manager must say "in stock" or "not" at once, so stock data should be open on a phone.

Third rule: check ad results against the till. The number of leads and sales do not always match; see in the report which products were asked about most and strengthen their availability next month.

A public example: [iComfort case: Instagram and paid ads for an electronics store](/en/blog/case-icomfort/). A free audit for your shop: [request an audit](/en/request/).

## Who REGOS suits

| Situation | Verdict |
|---|---|
| One shop, simple till and warehouse | Start or Basic may be enough: check in the demo |
| Several outlets, invoices and contracts needed | Plus or Pro |
| Only a warehouse, no till | Look at other programmes too |
| CRM and ad reporting | REGOS is not a CRM: keep leads in a system from [What a CRM is and which one suits a small business](/en/blog/crm-for-small-business/) |

## Questions and answers

### What is REGOS?
Store software that combines the till, warehouse, fiscal receipt and reports: a cloud service plus till software.

### How much does REGOS cost?
As of December 2026: 69,000 (Start), 149,000 (Basic), 299,000 (Plus) and 859,000 soums (Pro) a month when paid monthly. Current prices: regos.uz/ru/price.

### Does REGOS work without internet?
According to the site POS working data is stored on the till, but Online, data exchange, online payment and fiscal data transfer need a connection. What works offline depends on the till setup.

### Can I move data from another programme?
Yes, the site says the product list, barcodes, prices and stock are transferred; the source data is checked first and the scope agreed.

## Conclusion

REGOS is not a marketing tool, but it gives the numbers without which advertising is blind: top products, margin, stock. Test the plan in a demo and match it to your hardware. If you want your ads and funnel reviewed, ask Level Marketing for a free audit.

## More on this topic

- [What is BILLZ: retail software for shops, prices and reports](/en/blog/billz-for-business/)
- [MoySklad in Uzbekistan: prices in soums, cash desk and stock](/en/blog/moysklad-for-business/)
- [Online cash register rules in Uzbekistan: who issues receipts](/en/blog/online-cash-register-requirements/)
