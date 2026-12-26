---
title: How to extract invoice data with AI: prompts and checks
description: How to extract invoice data with AI: photo preparation, a prompt to copy, arithmetic checks on totals and privacy cautions for a business in Uzbekistan.
date: 2026-12-27
slug: how-to-extract-invoice-data-with-ai
type: article
tags: AI, invoices, receipts, data entry
key: hisob-faktura-va-chekdagi-malumotni-ai-bilan-kiritish
rubric: biznes
cohort: biz3
---

To extract invoice data with AI, have it copy the date, supplier, items, quantities and amounts from a photo or PDF into a table. It cuts manual typing, but every amount must pass an arithmetic check and be compared with the original.

## Check for an electronic document first

Many suppliers in Uzbekistan issue electronic invoices, where data is already structured. There is no need to photograph and re-read them: downloading from the operator system is more accurate. AI helps with paper receipts, handwritten delivery notes and foreign invoices. See [Electronic invoices in Uzbekistan: who issues them and when](/en/blog/electronic-invoices-uzbekistan/) and [Didox for business: e-invoices, signing and first steps](/en/blog/didox-for-business/).

## Preparing the image

Quality starts with the photo:

- shoot the whole document on a flat surface;
- avoid shadows and glare;
- one document per image;
- thermal receipts fade, so scan early;
- put the date and number in the file name.

## A prompt to copy

"From the document in the image build a table: number, date, supplier, item, unit, quantity, price, amount, tax (if shown), total. Where unreadable write 'unclear' and do not guess. Copy numbers as written. At the end check that line amounts add up to the total."

Example output (illustrative):

| Item | Quantity | Price | Amount |
|---|---|---|---|
| A4 paper | 10 | 45,000 | 450,000 |
| Pens | 50 | 2,000 | 100,000 |
| Total | | | 550,000 |

## Verification formulas

Add three checks to every document: quantity × price = line amount; sum of lines = document total; and where tax is shown, net + tax = amount payable. Illustrative example: 10 × 45,000 = 450,000 and 50 × 2,000 = 100,000, total 550,000. If the total reads 505,000, a number was misread.

| Check | Looking for |
|---|---|
| Duplicates | same number and date twice |
| Date | future or implausible |
| Currency | so‘m and dollars mixed |
| Unit | pieces, boxes, kg confused |

## From table to accounting software

Before importing, check column formats and test a small batch. Link each row to its source file name so the original is easy to find. Ask an accountant about tax treatment; AI does not replace official reporting.

## From Level Marketing's experience: the system drafts, a person decides

Level Marketing is a three-year-old marketing agency in Tashkent with more than 25 specialists and over 30 brands that trust us. The AI assistant in our CRM checks sales call quality and reminds us about leads with no call, while people make the decisions. We advise the same for documents: the model prepares a draft, an accountant or owner confirms it, and changes stay in the history. Clean expense records also make it easier to judge advertising returns. We can review marketing spend [in a free audit](/en/request/).

Keep advertising receipts as a separate category, so at month end you can divide ad spend by the number of leads and see the cost of one yourself.

No special software is needed: the habit of photographing a receipt and adding it the same day is enough.

## Privacy

Documents may hold bank details, phones and customer data. Read company policy and your plan's data settings before uploading, and mask what is not needed. [What is a waybill: types, required details and sample](/en/blog/what-is-a-waybill/) covers delivery paperwork.

## Common recognition errors

| Error | Example | How to catch |
|---|---|---|
| Similar digits | 1 and 7, 3 and 8 | line total fails |
| Thousands separator | 45.000 vs 45,000 | price far too small or large |
| Shifted column | quantity lands in price | formulas break |
| Shortened name | looks like a new item | match against your item list |

Keep your own item list and tie each abbreviation to a main code. Tell the model to match names to that list and mark unmatched ones "new".

## Organising the work

With dozens of documents a day, use statuses: entered, checked, approved, and let a different person approve. Each week compare five random documents with originals and log the error share: 3 wrong fields in 100 is 3%. A rising share points to photo quality or the prompt. A small business often needs only a table and manual approval; if volume grows, test your accounting software's import or a dedicated recognition service on Uzbek and Russian documents.

## Start with a trial

Take twenty documents from last month and enter them both by hand and with AI, compare field by field and time it. Illustrative example: 4 minutes by hand against 1.5 with AI and checking saves 500 minutes a month across 200 documents. If errors are higher than manual entry, improve the prompt and photo quality and test again.

## Keeping the archive

Store originals alongside the table: folders by year and month, names as date-supplier-number. Retention periods depend on tax and accounting rules, so confirm with your accountant, and keep paper originals where required. Remember that AI does not check whether a document is genuine or whether delivered goods match it; the person receiving stock still counts.

## When automation is not worth it

With ten simple receipts a month, building item lists and checks may take longer than typing. A tidy table and photos of originals are enough. Revisit when volume grows or errors disrupt expense records, judging by two numbers: hours spent on entry and corrections after reconciliation. Once a prompt works, save it in a shared team document with a date and an example so everyone enters data the same way.

## Questions and answers

### Can AI read a handwritten receipt?
Sometimes, with more errors. Always verify amounts.

### If the total matches, is everything right?
Not always, since two errors can cancel out. Spot-check lines too.

### How many documents at once?
It depends on service limits. Small batches make errors easier to find.

## Conclusion

Download electronic documents directly; for paper, an AI draft, a human confirmation and three formulas are a sound start.

## More on this topic

- [Electronic invoices in Uzbekistan: who issues them and when](/en/blog/electronic-invoices-uzbekistan/)
- [Didox for business: e-invoices, signing and first steps](/en/blog/didox-for-business/)
- [What is a waybill: types, required details and sample](/en/blog/what-is-a-waybill/)
