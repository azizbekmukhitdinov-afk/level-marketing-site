---
title: What is SKU and how to create product codes
description: What is SKU and how to create product codes: definition, difference from barcodes, a ready code scheme, rules and a Google Sheets formula.
date: 2026-12-27
slug: what-is-sku-and-how-to-create-codes
type: article
tags: SKU, product code, inventory, assortment, online shop
key: sku-nima-va-artikul-qanday-tuziladi
rubric: sotuv
cohort: biz3
---

An SKU is a single product variant that is counted on its own, together with the internal code you give it: change the model, colour, size or volume and you have a new SKU. You build the code yourself from short readable parts such as category, model, colour and size.

## What SKU stands for

SKU means stock keeping unit. A T-shirt model is not one SKU; the black, size M version is. So 3 models, 4 colours and 5 sizes give 3 × 4 × 5 = 60 SKUs. Sorting the range and spotting slow items is covered in [SKU and assortment management: ABC/XYZ analysis and dead stock](/en/blog/sku-assortment-management/); this page is about creating the code.

## SKU, maker's code and barcode

| Mark | Who assigns it | Purpose | Example |
|---|---|---|---|
| SKU | You | Identify goods in stock and reports | TSH-CL-BK-M |
| Manufacturer's code | Factory | Ordering from the factory | TS-204B |
| Barcode (GTIN) | Through a registering body | Scanning across shops | 13 digits |

Keep the supplier's code alongside yours so that reordering is easy. Do not invent barcodes; if an official one is required, obtain it from the relevant body.

## How to design the code

Go from general to specific: category, model, colour, size.

| Part | Characters | Values |
|---|---|---|
| Category | 3 | TSH T-shirt, SUT suit, JKT jacket |
| Model | 2 | CL classic, OV oversized |
| Colour | 2 | BK black, WH white, NV navy |
| Size | 1–3 | S, M, L, XL or 46, 48 |

The result is TSH-CL-BK-M, readable without a lookup table.

## Rules

1. Keep it short, usually 8 to 16 characters.
2. Avoid confusing pairs such as O and 0, I and 1.
3. Use hyphens instead of spaces and symbols.
4. Leave out things that change, such as price, supplier or date.
5. Never reuse the code of a discontinued item.
6. Write the rule on one page for all staff.

## From Level Marketing's experience: codes help ads too

Level Marketing is a three-year-old marketing agency in Tashkent with more than 25 specialists. Across our ad accounts the average lead costs 0.39 dollars for electronics and tool shops and 4.39 dollars for furniture and home goods. When enquiries are many, buyers ask for "that model in the video".

Our advice: put the code in every ad video or caption, and have the salesperson use the same code in replies, so you see which model brings enquiries. We have studied about 3,000 of our own ad videos; storing each with a product code makes later review easier. See the [iComfort case](/en/blog/case-icomfort/). To review ads and sales tracking together, [request a free audit](/en/request/).

## Build codes in Google Sheets

With category in A, model in B, colour in C and size in D, put in E:

```
=UPPER(TEXTJOIN("-", TRUE, A2, B2, C2, D2))
```

To flag duplicates, put in F:

```
=IF(COUNTIF(E:E, E2)>1, "DUPLICATE", "")
```

The argument separator may be a semicolon, depending on the sheet's locale. A receipts and issues layout is in [Stock table template: receipts, issues and balance](/en/blog/stock-table-template/).

## Coding existing stock

List every variant, merge duplicates and test the scheme on 10 to 15 items. Then print labels, apply them and record balances. Keep the old name in a separate column for a while. Linking the code to a shelf address speeds searching, see [How to set up bin location storage in a warehouse](/en/blog/how-to-set-up-bin-location-storage/).

## Common mistakes

Two codes for one item break balances. A price inside the code forces relabelling. Very long codes get mistyped. Mixed colour abbreviations cannot be filtered. Marketplace codes without a mapping table mix up orders.

## A filled example

The rows below are illustrative.

| SKU | Item | Colour | Size | Factory code | Stock |
|---|---|---|---|---|---|
| TSH-CL-BK-M | Classic T-shirt | black | M | TS-204B | 14 |
| TSH-CL-BK-L | Classic T-shirt | black | L | TS-204B | 3 |
| TSH-CL-WH-M | Classic T-shirt | white | M | TS-204W | 22 |
| JKT-OV-NV-L | Oversized jacket | navy | L | JK-77 | 5 |

Black L is nearly gone while white M is plentiful, a difference a single "T-shirts in stock" figure would hide.

## Teaching the team

Write a one-page dictionary of codes and name one person who creates new ones. Check duplicates weekly and have staff match label and document codes at receiving.

## When codes change

If you extend the scheme, keep a table of old and new codes and relabel in batches, so past sales reports stay readable.

## Questions and answers

### Is the same item in another pack one SKU?
If sold and counted separately, it is another SKU, such as a single and a pack of six.

### Do services need SKUs?
An internal code is optional if it helps reporting.

### How long does coding take?
It depends on the number of variants. Approve the scheme first, then fill in bulk with a formula.

### What about many colours?
Make a colour dictionary with one two-letter code each.

## Conclusion

A good code is short, stable and clear. Write down the scheme, check duplicates by formula and use the same code in ads and reports.

## More on this topic

- [SKU and assortment management: ABC/XYZ analysis and dead stock](/en/blog/sku-assortment-management/)
- [How to set up bin location storage in a warehouse](/en/blog/how-to-set-up-bin-location-storage/)
- [Stock table template: receipts, issues and balance](/en/blog/stock-table-template/)
