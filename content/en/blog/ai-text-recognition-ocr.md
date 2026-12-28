---
title: AI text recognition from photos: OCR, tables and number checks
description: AI text recognition from a photo, scan or PDF: turn it into text or a table, handle handwriting and Uzbek Latin or Cyrillic, and check numbers before you trust them.
date: 2026-12-12
slug: ai-text-recognition-ocr
type: article
tags: AI, OCR, text recognition, scanning, documents
key: rasmdan-matn-olish-neyroset
rubric: biznes
---

AI text recognition turns a photo, scan or PDF into editable text or a table; technically it is called OCR. There are two routes: a dedicated OCR program or a chat assistant that accepts images. After recognition, always compare the result with the original, especially the numbers.

## Types of AI tools that read text from images

The search "recognise text from a picture" covers several kinds of tools. Choose by task.

| Tool type | Good for | Limit |
|---|---|---|
| Classic OCR program | Clean scans, printed text, batch processing | Handwriting and complex layouts come out badly |
| Chat assistant that accepts images | Photos, tables, follow-up questions | May skip a line in a long document |
| Phone scanner app | Quick photo → text | Quality depends on light |
| "Chat with a document" tool | Answers from a large PDF | Needs a text layer, otherwise OCR first |

One open-source OCR engine is Tesseract: its official documentation lists the language files `uzb` (Uzbek, Latin) and `uzb_cyrl` (Uzbek, Cyrillic) ([Tesseract language files](https://tesseract-ocr.github.io/tessdoc/Data-Files-in-different-versions.html)). Having a language file does not guarantee good quality, so test on your own documents. For Uzbek support and prices of other services, read their official sites and do not take promises on trust.

## How to extract text from a photo: 7 steps

1. **Take a good photo or scan.** Document flat, no shadows, text filling the frame. About 300 dpi is enough for a scan.
2. **Straighten the image.** Rotate, crop, raise the contrast.
3. **State the language.** "The text is in Uzbek (Latin), some words in Russian."
4. **Ask it to keep the structure.** "Give the table as a table and the rest as paragraphs."
5. **Ask it to flag unclear spots.** "If you cannot read something, put [?] and do not guess."
6. **Check the numbers.** Prices, dates, phones and bank details: compare with the original by eye.
7. **Save the result.** As text or a table, and keep the original photo in the archive.

Step 5 matters most: without "do not guess" the model fills in an unreadable word "by meaning". It is the same problem described in [AI hallucinations: why AI invents facts and how to check them](/en/blog/ai-hallucinations/).

## Prompts for text recognition

Copy and replace the bracketed parts.

1. "Transcribe the text in the image word for word. Mark unreadable parts [?]. Do not add or correct anything."
2. "Return the table in the image as CSV: columns name, quantity, price. Do not change numbers."
3. "From this invoice extract the date, counterparty, tax ID and total. If not found, write 'none'."
4. "From the photo of a business card build a table row: name, position, company, phone, e-mail."
5. "The text is in Cyrillic. Convert it to Latin without changing the meaning and use the Uzbek o‘ and g‘ correctly."
6. "Compare the result with the source text: which numbers or words could have changed? Make a list."

General rules for writing requests: [How to write prompts: role, context, task and format](/en/blog/how-to-write-prompts/).

## AI for reading handwriting

Handwriting is the weakest spot. Printed text is usually read with confidence, neat handwriting partly, hurried handwriting often with mistakes. Treat handwritten output as a draft and have a person check it. Surnames, addresses and numbers are dangerous: 1 and 7, 0 and 6, 4 and 9 get mixed up.

Uzbek adds its own difficulties: the letters o‘ and g‘, the glottal mark (’), a mix of Russian and Uzbek words, and older samples in both Cyrillic and Latin. Test the first page of your document: count the errors in 50 words. If there are more than 3–5, do not start bulk processing.

## From Level Marketing's experience: from a document to the CRM

Level Marketing is a marketing agency in Tashkent, three years old, with more than 25 specialists, over 200 projects and more than $700,000 of ad budgets managed. Three practical conclusions about recognition.

First, the point of turning a photo of a business card or form into text is to put the contact in a system and reply quickly. We reply to a lead within 30 minutes. If one digit in the phone number from the card is wrong, all that 30-minute work is wasted: the lead is lost. So always check phone and e-mail twice.

Second, our own CRM has an AI assistant that reminds the team about leads with no call and checks the quality of sales calls. The rule for you: every new contact after OCR should enter the system with the status "not called", so a wrong or forgotten row is visible at once.

Third, the same principle applies to ad numbers. We present the monthly report in person at the client's office, and every figure in it must be checked against its source. A number read from a photo or screenshot is only a draft; the source stays the original document.

| Document type | What to check after OCR |
|---|---|
| Business card | Phone, e-mail, spelling of the name |
| Price list | Price and unit in every row |
| Invoice | Date, tax ID, total |
| Form | Phone and handwritten words |

For a free audit, [leave a request](/en/request/) and we will look together at where your flow of clients is lost.

## Scanning text from a photo: shooting rules

The result depends 80% on photo quality; model weakness is more often secondary.

- **Light:** diffused daylight; a lamp's glare erases text.
- **Angle:** hold the phone parallel to the document, no "trapezoid".
- **Scale:** the text fills at least 70% of the frame.
- **Background:** put a plain dark surface under the document.
- **Many pages:** one page, one photo.
- **Retry:** if the result is bad, retake the photo before changing the model.

## From photo to table: price lists and invoices

The most profitable task is turning a supplier's price list or invoice into a table. The order: photo → ask the assistant for CSV → paste into Excel or Google Sheets → check the sum. The golden rule: the total in the document must equal the sum of the rows in your table. If it does not, at least one number was misread. Further analysis of the table: [AI for Excel and Google Sheets: formulas, cleaning, pivots](/en/blog/ai-for-spreadsheets/).

Illustrative example: typing a 40-row price list by hand takes about 60 minutes. With OCR: 3 minutes for the photo and prompt, 2 minutes to paste, 10 minutes to check, about 15 minutes in total. Even if the check finds errors in 2 of 40 rows, you still save about 40 minutes.

Do not mix translation and recognition in one request. First get the literal text and check it, then translate: an error from step one is only hidden by translation. There is also a separate check prompt: "Check that price × quantity = amount in every row of this table and list the rows that do not match." AI calculates quickly, but recompute the total on a calculator anyway.

## Business cards and forms: loading contacts into a CRM

After an exhibition or conference a manager often has a pile of business cards. The order: photograph 6–8 cards per frame, ask the assistant for a table "name, company, phone, e-mail, note", check the phones and upload the file to the CRM. Illustrative example: 60 cards by hand take about 90 minutes, with OCR and checking about 25 minutes. If every contact gets a "call" task right after upload, what follows is exactly the process that leads to a sale.

A separate rule for client forms: the "consent to data processing" field must not get lost in transfer, and personal data should not stay in the assistant's chat for long. Delete the conversation after the transfer.

## Step → tool type → what a human checks

| Step | Tool type | What a human checks |
|---|---|---|
| Photo/scan | Camera, scanner | Light, full page in frame |
| Getting the text | OCR or chat assistant | Spots marked [?] |
| Moving to a table | Chat assistant → Sheets | Sum matches the document |
| Translation/transliteration | Chat assistant | o‘, g‘, the glottal mark |
| Entering into the CRM | By hand or integration | Phone, tax ID, date |

## Where AI goes wrong

- **Invents the unreadable.** Hence the "put [?], do not guess" prompt.
- **Skips a line** or merges two, especially in a long table.
- **Numbers:** confuses 0 and 6, 1 and 7, comma and period (1,500 and 1.500).
- **Layout:** blends two columns of text into one stream.
- **Uzbek characters:** o‘ and g‘ become plain o and g and the meaning changes.

## Confidential documents

Do not upload passports, contracts, bank details or employee data to an ordinary free chat: under a service's terms, data may be stored or used for training. Where possible, cover personal data with a black rectangle or use OCR that runs on your own computer. Rules: [AI and data privacy: what never to paste and which plan to use](/en/blog/ai-data-privacy/). Working with a large PDF: [ChatPDF: chat with a PDF, free limits, contracts and tenders](/en/blog/chatpdf-for-business/).

## When to hire a specialist

A legal or accounting archive of hundreds of pages, historical manuscripts, and documents that need an official translation all call for a specialist or a certified service. AI gives only a draft there.

## Questions and answers

### Which AI is best at recognising text from a photo?

For printed text and clean scans, an OCR program; for mixed layouts and questions about a document, a chat assistant with image input. Test both on one page of your document.

### Does AI read Uzbek text?

It depends on the service. Some name Uzbek explicitly, others do not. Do not rely on promises; run a 50-word test.

### Can AI decipher handwriting?

Partly. Neat handwriting reads well, hurried handwriting with errors. The author or a second person should check the result.

### Is it safe to turn an invoice into Excel?

Technically it is easy, but the document holds confidential data. Read the service terms, cover unneeded fields and verify the total.

## Conclusion

OCR saves time but does not remove responsibility. Photo quality, the "[?], do not guess" rule, the sum check and confidentiality are the four main things. If you want to review how you handle leads and clients, ask Level Marketing for a free audit.

## More on this topic

- [AI audio transcription: voice to text, prompts and consent](/en/blog/ai-audio-transcription/)
- [ChatPDF: chat with a PDF, free limits, contracts and tenders](/en/blog/chatpdf-for-business/)
- [AI and data privacy: what never to paste and which plan to use](/en/blog/ai-data-privacy/)
