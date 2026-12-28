---
title: How to compare supplier price lists with AI: full cost
description: How to compare supplier price lists with AI: normalise units, calculate landed cost per item, use ready prompts and check the result with a so‘m example.
date: 2026-12-27
slug: how-to-compare-supplier-price-lists-with-ai
type: article
tags: AI, suppliers, price lists, procurement
key: ai-yordamida-narx-royxatini-yetkazib-beruvchilar-boyicha
rubric: biznes
cohort: biz3
---

To compare supplier price lists with AI, merge files of different formats into one table and calculate each item's cost including delivery. The model matches names and shows differences, while you judge quality, lead time and terms before choosing.

## Why a simple comparison misleads

The lowest line price is not always the best offer. One supplier quotes a box, another a single unit; one includes delivery, another charges extra. Bring everything to a common base first: one unit or kilogram, one currency, with or without tax.

| Difference | Example | Fix |
|---|---|---|
| Pack size | boxes of 12 and 20 | divide price by units |
| Currency | dollars and so‘m | convert at one date's rate |
| Tax | with or without VAT | use one basis |
| Delivery | free or separate | spread it over units |
| Minimum order | 5 or 50 boxes | count the cost of slow stock |

For exchange rates use the [Central Bank page](https://cbu.uz/uz/arkhiv-kursov-valyut/) and confirm in the contract which rate applies to payment.

## The landed cost formula

Unit cost = (goods total + delivery + other costs − discount) ÷ usable units. Illustrative example for identical cups:

| Measure | Supplier A | Supplier B |
|---|---|---|
| Box | 240,000 so‘m, 20 units | 132,000 so‘m, 12 units |
| Order | 10 boxes = 200 units | 17 boxes = 204 units |
| Goods | 2,400,000 so‘m | 2,244,000 so‘m |
| Delivery | 0 | 200,000 so‘m |
| Total | 2,400,000 so‘m | 2,444,000 so‘m |
| Per unit | 12,000 so‘m | about 11,980 so‘m |

Offer B is 20 so‘m cheaper per unit but the total payment is 44,000 so‘m higher because it contains more units. If 200 units are enough, the gap is negligible and lead time or payment terms decide.

## Prompts to copy

Name the columns and forbid guessing:

1. "Match items across the two price lists. Where the match is uncertain, mark it 'check' and list it separately."
2. "Calculate price per unit. If units per pack are missing, do not assume, ask me."
3. "Spread delivery over ordered units and add a landed cost column."
4. "Put lead time, payment terms and minimum order in a separate table. Show differences without picking a winner."

Example output (illustrative): "Cup 250 ml: A 1,200 so‘m; B check, size listed as 240 ml."

## From Level Marketing's experience: cost price shapes ad budgets

Our agency, Level Marketing, has worked in Tashkent for three years and has more than 25 specialists and over 200 projects behind it. In B2B and production, our ad accounts spent about $37,000 and received nearly 20,000 leads, an average of $1.89: $1.33 in the regions and $2.18 in Tashkent. A call button often works better than a form here. Your purchase cost decides how much you can pay for a customer, and a thin margin turns an expensive lead into a loss. We advise reviewing the ad budget whenever the purchase table changes. A public wholesale tools example is [TEH case: a power tools wholesaler goes online — 18,661 enquiries at $0.51 each](/en/blog/case-teh-power-tools/). To check margin against ad spend, [ask for a free audit](/en/request/).

## Catching errors

A model may merge different sizes because names look alike. Check three rows by hand:

- is there a match by item code or barcode;
- are size, colour and grade the same;
- is the price still valid;
- do totals agree with the source files.

Before uploading confidential prices, check company policy and data settings on your plan; you can rename suppliers "A" and "B".

## Recording the decision

Note the date, sources and reason in the final table. [Price negotiation: trading concessions instead of discounts](/en/blog/price-negotiation/) helps with price talks, [Inventory planning: reorder point, safety stock and lead time](/en/blog/inventory-planning/) with order size and timing, and [Price list template: structure for services, retail and B2B](/en/blog/price-list-template/) with the price list format.

## Criteria besides price

When landed costs are close, other criteria decide. Add them to the table and score from 1 to 5, with the score given by someone who has handled the goods, not by AI.

| Criterion | What to ask | Weight (example) |
|---|---|---|
| Quality sample | trial batch, defect share | 35% |
| Lead time | average and longest | 25% |
| Payment terms | prepaid or deferred | 20% |
| Returns | how defects are replaced | 20% |

Illustrative example: supplier A scores 4, 5, 3, 4, giving 4.05; supplier B scores 4, 3, 5, 3, giving 3.75. At equal price A wins. Also compare a supplier's old and new list: (new − old) ÷ old × 100, so a rise from 12,000 to 13,200 so‘m is 10%.

## Before the next order

Ask the model to draft questions for suppliers from the final table: does the price hold for the whole volume, is packaging included, who pays for damage in transit, until when is the offer valid and is there a discount for regular orders. Get answers in writing and add them to the same table.

## Questions and answers

### Can it compare a PDF or photo price list?
Yes, but first verify the numbers were read correctly. Poor scans add errors.

### Should AI pick the cheapest offer?
No. It builds the table; someone who knows quality, timing and reliability chooses.

### How often should I compare?
For core items, with each new list and whenever prices or exchange rates move noticeably.

## Conclusion

Align units and terms, let the model calculate, check three rows by hand and revisit your ad plan when costs change.

## More on this topic

- [Price list template: structure for services, retail and B2B](/en/blog/price-list-template/)
- [Price negotiation: trading concessions instead of discounts](/en/blog/price-negotiation/)
- [Inventory planning: reorder point, safety stock and lead time](/en/blog/inventory-planning/)
