---
title: AI for product catalogs: descriptions and photos for 120 items
description: AI for product catalogs: from a product spreadsheet to same-style descriptions, clean photos, PDF and Telegram. A 120-item illustrative example and copyable prompts.
date: 2026-12-12
slug: ai-for-product-catalogs
type: article
tags: product catalog, AI, product descriptions, prompts, sales
key: katalog-uchun-neyroset
rubric: sotuv
---

AI for a product catalog is a helper that turns the rows of your product spreadsheet into descriptions in one style, tidies the photos and helps lay out finished pages. The specifications (size, material, warranty, price) must still come from supplier data, not from the AI: a model works with words and order, not with facts about your goods. Below is a step-by-step build for a 120-item catalog.

## What a product catalog is and what AI does in it

A product catalog is an ordered list of what you sell: name, photo, short description, specifications and price. It can live in a PDF, a Telegram channel, an Instagram profile or on a website.

AI helps in four places:

- **text**: names and descriptions in one style (chat assistant);
- **spreadsheet**: cleaning columns, finding duplicates ([AI for Excel and Google Sheets](/en/blog/ai-for-spreadsheets/));
- **photos**: background, light, size ([AI product photos](/en/blog/ai-product-photos/));
- **layout**: page template and PDF (an editor or design app).

What AI cannot do is know the truth. It does not know the weight, warranty or composition of your product, and when asked it produces a plausible invented answer. Why this happens is explained in [AI hallucinations](/en/blog/ai-hallucinations/).

## How to build a catalog: 5 steps

| Step | Tool type | What a human checks |
|---|---|---|
| 1. Data sheet | Excel / Google Sheets + chat assistant | Every specification comes from the supplier's document |
| 2. Descriptions | Chat assistant (in batches) | Numbers, sizes and names match the sheet |
| 3. Photos | Background removal, quality enhancement | Colour and shape of the product are unchanged |
| 4. Layout | Design editor, PDF | No typos, consistent layout |
| 5. Publishing | PDF, Telegram, Instagram, marketplace | Links and prices work |

The order matters: data first, then text, then photos, and design last. If design comes last, you do not redraw pages when a price or name changes.

## Step 1: the data sheet (no AI)

One row per product, identical columns:

- **SKU** (internal code), **name**, **category**;
- **specifications** (size, material, colour, what is in the set), taken only from supplier data;
- **price** and **price date**;
- **photo file name**;
- **status**: in stock / made to order.

Do not hand this sheet to AI. The owner or an employee fills it from the supplier's documents. AI can only help clean it, for example by making a column with mixed «cm» and «sm» consistent.

## Step 2: same-style descriptions (prompts)

Write the style rules once and send them with every batch; otherwise 120 descriptions come out in 120 tones. Prompt basics are in [How to write prompts](/en/blog/how-to-write-prompts/).

**Prompt 1 — style rules:**
"You write copy for an online store catalog. Rules: 1) 35–45 words; 2) first sentence says what it is and who it is for; 3) use only the specifications I give; 4) add nothing of your own about warranty, certificates or composition; 5) no words like 'best' or 'unique'; 6) plain language."

**Prompt 2 — batch:**
"From the table below write descriptions for 20 products. For each: a name (up to 60 characters) and a description. If a cell is empty, write 'no data' and do not fill it in. [table rows]"

**Prompt 3 — check:**
"Compare the descriptions with the table. List every number, size or claim that is not in the table."

**Prompt 4 — short version for a Telegram post:**
"Shorten this description to two lines: line 1 — what it is, line 2 — the main benefit. No emoji."

**Prompt 5 — Uzbek version:**
"Write an Uzbek version of this description in Latin script. Do not change numbers or names; write naturally, not word for word."

Send 20 items at a time: in a long list the model loses quality toward the end. Always proofread Uzbek text for apostrophes, mixed Cyrillic and Latin, and calques from Russian.

## Step 3: photos

When every photo has the same background and proportions, the page looks tidy. Background-removal and enhancement tools fix the surroundings of a product, not the product. The rule: if colour, shape, lettering or a detail changes, the buyer expects one thing, receives another, and returns it. Marketplaces have their own image requirements; the typical mistakes are covered in [Uzum Market product listings with AI](/en/blog/ai-product-listing-uzum/).

A quick photo check:

- original and processed photo side by side: same colour;
- the product is not cropped and edges are clean;
- all photos share one ratio (for example 1:1 or 4:5);
- the file name matches the SKU.

## Step 4: layout and publishing

The catalog format follows the buyer's path:

| Format | Best when | What to check |
|---|---|---|
| PDF | B2B, wholesale, sending to people who ask for prices | File size, price date |
| Telegram channel | Repeat customers, quick updates | Menu and hashtags ([Telegram channel navigation](/en/blog/telegram-channel-navigation/)) |
| Instagram profile | Where new customers arrive | Bio link |
| Store / marketplace | Payment and delivery already built in | Platform requirements |

The exact catalog features of Telegram and Instagram change quickly, so check them in the official help before relying on them. To open a store see [Telegram store setup](/en/blog/telegram-store-setup/); to connect a catalog to ads see [Meta catalog ads](/en/blog/meta-catalog-ads/).

## Illustrative example: 120 products

The times below are an illustrative example, not research. Suppose a small home-goods shop builds a 120-item catalog.

| Task | By hand | With AI |
|---|---|---|
| Cleaning the sheet | 3 h | 1 h |
| 120 descriptions (name + text) | 12 h (≈6 min each) | 3 h (6 batches + checking) |
| Tidying photos | 8 h | 4 h |
| Layout (PDF + Telegram) | 6 h | 5 h |
| **Total** | **29 h** | **13 h** |

The saving is about half, but one part cannot be cut: checking. Comparing 120 descriptions with the sheet takes at least an hour, and without it an error reaches the buyer.

## From Level Marketing's experience: catalog numbers and ads

Level Marketing is a marketing agency in Tashkent: 3 years old, more than 200 projects and more than $700,000 of ad budgets managed in Meta accounts. We have worked with many catalog-style businesses, including electronics and tool stores.

Across our ad accounts, on average: in electronics and tool stores one lead-form lead costs about $0.39 (roughly 30,000 leads on about $12,000 of spend). In ads that offered installments, the figure was $0.16–0.47. These are ad numbers, not sales.

A practical catalog rule follows: **a clear price and payment term brings the enquiry, not elegant wording**. When the catalog says «installments available» or «price as of 12.12», there are fewer questions and the manager gets a lead ready to talk. So after AI has drafted descriptions, enter the price, payment terms and price date by hand.

A second rule is speed: our standard is to answer a lead within 30 minutes, and the catalog should make that answer easier. When every item has an SKU, the customer asks «is code 123 in stock?» and the manager loses no time.

For real results in electronics see [iComfort case: Instagram and paid ads for an electronics store](/en/blog/case-icomfort/). Whether your catalog is ready for ads can be looked at in a [free audit](/en/request/).

## Six AI mistakes in a catalog

1. **Invented specification.** «Waterproof» or «2-year warranty» — if it is not in the sheet, delete it.
2. **Identical descriptions.** If 120 items share the same sentence, it is dull to read and search engines dislike duplicates. Give each category its own style notes.
3. **Text inside images.** Image models distort lettering — add price and name in the editor.
4. **Stale price.** Without a price date a catalog becomes misleading within a week.
5. **Too many words.** A product does not need 150 words; 35–60 is enough.
6. **Confidential data.** Do not upload customer lists, wholesale prices or a supplier contract to a regular chat ([AI and data privacy](/en/blog/ai-data-privacy/)).

## How to keep a catalog up to date

A catalog is never finished. A simple routine:

- update prices in the sheet once a month;
- add a new product to the sheet and send a prompt for that row only;
- mark sold-out items in the status column rather than deleting them at once;
- for marketplace listings use the [copyable prompts](/en/blog/marketplace-prompts/).

## When to hire a specialist

Bring in a designer or marketer if: you have more than 500 items; you need a printed catalog (print-shop requirements, CMYK); you want to build a feed for ads; or you have no brand style yet ([What a brand is](/en/blog/what-is-a-brand/)).

## Questions and answers

### Will AI build the catalog by itself?
Partly. It produces drafts of text and layout quickly, but you enter specifications and prices. A fully automatic catalog comes out with errors.

### Can I publish a description written by AI?
Yes, if you have checked every number and claim against the sheet. Unchecked text can mislead buyers and cause returns.

### How many products should a Telegram catalog have?
There is no exact number. Start with the 20–30 most requested items and expand. Check platform features on the official page.

### Can AI calculate prices?
Let a spreadsheet formula do the calculating; AI can help you write the formula. The owner sets the final price.

## Conclusion

In a catalog, AI cuts time roughly in half, but the source of truth is your spreadsheet. Data first, then text, photos and layout, with a check at each step. If you want to know how ready your catalog is for advertising, ask Level Marketing for a free audit.

## More on this topic

- [AI product photos: a catalogue without a studio](/en/blog/ai-product-photos/)
- [Uzum Market product listings with AI: photos, copy and mistakes](/en/blog/ai-product-listing-uzum/)
- [Marketplace prompts: 25 copyable prompts for product listings](/en/blog/marketplace-prompts/)
