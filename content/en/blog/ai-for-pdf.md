---
title: AI for PDF: questions, translation and tables into Excel
description: AI for PDF: ask questions of a file, summarise, translate a PDF, move tables into Excel. A scan needs OCR first. 8 prompts and confidentiality rules for business.
date: 2026-12-13
slug: ai-for-pdf
type: article
tags: AI for PDF, translate PDF, PDF to Excel, chat with PDF, OCR
key: pdf-uchun-neyroset
rubric: biznes
---

AI for PDF is a tool that reads a PDF file and answers questions about it, summarises it, translates the text and pulls out tables. It works well only on a file that has a text layer. If the PDF is a scan or a picture, the text must first be recognised (OCR), otherwise the AI cannot read it or starts guessing.

## What AI can do with a PDF

There are four main jobs with a PDF: questions and answers, a summary, translation and table extraction. Each has its own tool type and something a human must check.

| Task | Tool type | What a human checks |
|---|---|---|
| A question to the file | chat with a file | the page and quotation the answer cites, by opening the file |
| Summary | chat assistant | numbers, deadlines, exceptions |
| Translation (uz, ru, en) | chat or translator | terms, names, numbers and table structure |
| Table to Excel | chat with a file or a table extractor | the row count and the total against the source file |
| Scanned PDF | OCR first, then chat | every number against the image |

Why is PDF hard? A PDF stores how the text looks on the page, not what it means. So when it is turned into text, table columns get mixed, a two-column page is read in the wrong order, and a running header (the title on every page) lands in the middle of a sentence.

## A scanned PDF: OCR first

Checking for a text layer is easy: select a word in the PDF with the mouse or search for it. If it cannot be selected or found, the file is really a picture. Upload such a file to an AI tool and it either answers empty or guesses, "recognising" everything. The fix: get the text through OCR first, check it, and only then ask questions. More in [AI text recognition from photos: OCR, tables and number checks](/en/blog/ai-text-recognition-ocr/).

After OCR the commonest errors are in numbers: 0 and O, 1 and l, comma and full stop swap places. So always check prices, quantities and dates against the original image.

## How to translate a PDF file: Uzbek, Russian, English

A PDF can be translated two ways: extract the text and give it to a chat, or use a tool that translates the whole file. In the first, structure (headings, lists, tables) may be lost; in the second the layout survives, but text inside tables and pictures may stay untranslated. Quality differs between Uzbek, Russian and English: in Uzbek, slips in endings and terms are more frequent.

How to improve a translation:

- State the document type (contract, technical description, price list) and the audience.
- Supply a glossary of terms, such as "limited liability company — MChJ".
- Translate a large file section by section and check term consistency after each.
- Compare numbers, dates and currency with the original after translating.
- If an official document (contract, certificate) needs notarised certification, confirm that with a translator and the relevant authority; an AI translation does not replace it.

On translating a book from PDF: a book may be protected by copyright. Translating, for yourself, a book you hold a legal copy of is one thing; distributing or publishing the translation is another and needs the rights holder's permission. General translation rules are in [AI translation for business: Uzbek, Russian and English texts](/en/blog/ai-translation-for-business/).

## From PDF table to Excel

Extracting tables is the most useful job for business and the most error-prone. The order:

1. Make sure the PDF has a text layer (the method above).
2. Ask the AI to give the table with column names as CSV or a plain table.
3. Compare the row count with the original: if the PDF has 400 rows, the result must have 400.
4. Add up the numeric columns and compare with the total in the source file.
5. Check 10 random rows by hand.

In a multi-page table the header repeats on every page, and the AI may add it as a data row. Merged cells (for example three prices under one name) break most often; fix those places by hand.

## 8 prompts for PDF

1. "What kind of document is this? List the sections with page numbers."
2. "[Question]. Take the answer only from the file. Say which page it is on and give the exact quotation. If it is not in the file, say 'not in the file'."
3. "Write a 5-bullet summary of the document. Do not change numbers or deadlines in the bullets."
4. "Collect only payment terms, deadlines and penalties into a table: clause number, term, deadline, amount."
5. "Translate the following text from Uzbek into Russian. The document is a [type]. Terms: [glossary]. Do not change numbers or names."
6. "Output the table on pages 12–15 as CSV with columns. State the row count and the sum of the last column."
7. "Are there contradictions in the file, or places that do not agree with each other? Point to the clauses."
8. "Say what information is missing from the file (for example deadline, price, liability), so I can request it from the supplier."

The most useful are 2 and 8: they tie the AI to the file and train it to answer "no". The general shape of a prompt is in [How to write prompts: role, context, task and format](/en/blog/how-to-write-prompts/).

## A worked example: a supplier's 60-page price list (illustrative example)

Say a shop owner received a 60-page price list as a PDF from a supplier, with 400 products, and it has to be moved into their own spreadsheet (illustrative example, the numbers are made up).

| Route | Time | Risk |
|---|---|---|
| Typing it in by hand | 400 rows × 1 minute ≈ 6–7 hours | fatigue errors |
| AI + check | extraction 15 minutes, row count and total check 20 minutes, 10 rows by hand 10 minutes ≈ 45 minutes | merged cells, commas |

After the check, say 12 of the 400 rows needed fixing, that is 3% (illustratively). Typing by hand would have had errors too, but AI errors differ: they are systematic (a whole column shifts) and are quickly found with the row count and the total.

## From Level Marketing's experience: suppliers, B2B and PDFs

Level Marketing is a marketing agency in Tashkent, 3 years old, with more than 200 projects and over $700,000 of ad budgets managed. In B2B and production we have 10+ projects. Across our Meta ad accounts, lead-form ads in this niche spent about $37,000 and produced about 20,000 leads, an average cost per lead of $1.89.

| Measure (B2B and production, Meta lead-form ads) | Average cost per lead |
|---|---|
| Regions | $1.33 |
| Tashkent | $2.18 |
| Overall | $1.89 |

These are ad numbers, not sales. A B2B buyer usually asks for a price list, a technical description and a draft contract as PDFs, so the topic is close to them. The rules that follow: in B2B a call button often works better than a form, because the buyer wants to clarify price and terms at once; we reply to a lead within 30 minutes, and a ready, clean PDF price list speeds the reply. So keep your own price list not as a scan but as a file with a text layer or a table: both the client and the AI will read it correctly.

Our work in wholesale is in [TEH case: a power tools wholesaler goes online — 18,661 enquiries at $0.51 each](/en/blog/case-teh-power-tools/). To get a free audit for your business, [leave a request](/en/request/).

## Where AI goes wrong with a PDF

- **A table breaks.** Columns shift, merged cells fall apart.
- **A scan "reads".** On a file with no text layer the tool gives an empty or approximate answer.
- **Page order.** A two-column page and footnotes are read in the wrong order.
- **Numbers change in translation.** Especially the decimal comma and the thousands separator.
- **An invented quotation.** The model may make up a page or clause number, so find the quotation in the file yourself. The causes are in [AI hallucinations: why AI invents facts and how to check them](/en/blog/ai-hallucinations/).

On "chat with a file" tools and their use for tenders and contracts, see [ChatPDF: chat with a PDF, free limits, contracts and tenders](/en/blog/chatpdf-for-business/).

## Privacy and a specialist

Supplier price lists, contracts and tender documents hold trade secrets. Before uploading a file to a public chat, check the setting on using your data to train the model; in important documents replace names, phone numbers and prices, or use a business plan. More in [AI and data privacy: what never to paste and which plan to use](/en/blog/ai-data-privacy/). If the file holds other people's personal data (passport, phone), do not upload it.

A specialist is needed for tender requirements and contracts (a lawyer), an official translation and certification (a translator and the relevant authority), and regular transfer of large tables (a developer or an automation specialist). A specific product, its limits and prices change, so read the current terms on its official page.

## Conclusion

AI for PDF speeds work up under three conditions: you check whether the file has a text layer, you demand an answer with a page and quotation, and you compare numbers and totals with the source file. If B2B sales need quick handling of enquiries and PDFs, Level Marketing offers a free audit.

## Questions and answers

### Which AI is best for PDF?

The tool type matters more than the name: a chat with a file for a PDF with a text layer, OCR first for a scan. Specific products, limits and prices change, so read current terms on their official pages.

### How do I translate a PDF file?

Extract the text and give it to a chat, or use a tool that translates the whole file. State the document type and a glossary, and compare numbers and tables with the original.

### How do I move a PDF table into Excel?

Ask for the table with column names as CSV, compare the row count and total with the source file, and check 10 rows by hand.

### Can AI read a scanned PDF?

Not reliably straight away. Get the text through OCR first and check the numbers against the original image.

## More on this topic

- [ChatPDF: chat with a PDF, free limits, contracts and tenders](/en/blog/chatpdf-for-business/)
- [AI text recognition from photos: OCR, tables and number checks](/en/blog/ai-text-recognition-ocr/)
- [AI translation for business: Uzbek, Russian and English texts](/en/blog/ai-translation-for-business/)
