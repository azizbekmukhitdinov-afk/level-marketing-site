---
title: How to turn a photo of a table into Excel with AI
description: How to turn a photo of a table into Excel: how to shoot it, Excel Data from Picture, chatbot method, ready prompts and how to verify the numbers.
date: 2026-12-27
slug: how-to-turn-a-photo-of-a-table-into-excel
type: article
tags: Excel, OCR, artificial intelligence, tables
key: qogozdagi-jadvalni-ai-bilan-excelga-otkazish
rubric: biznes
cohort: biz3
---

To turn a photo of a table into Excel, photograph the sheet straight on in good light, then convert it with Data from Picture in Microsoft 365 or with a chatbot that accepts images. The step that matters most is checking the numbers and totals against the paper, because AI can misread a digit.

## How to photograph the table

The result depends on the picture. Lay the sheet flat, hold the phone parallel to it and avoid shadows. [Microsoft's guide](https://support.microsoft.com/en-us/excel/insert-data-from-picture) advises including only the data you need, not shooting at an angle and keeping the image in focus.

- One photo per table; crop the rest.
- Flatten folded paper and turn off the flash on glossy sheets.
- Shoot a large table in parts and repeat the header row.
- Clarify crossed-out or overwritten figures first.

## Which method to choose

| Method | Good for | Limitation (December 2026) |
|---|---|---|
| Excel Data from Picture | Printed Latin-script tables with Microsoft 365 | Russian and Uzbek are not on the supported language list |
| Image-reading chatbot | Cyrillic, mixed languages, handwritten notes | Errors and invented cells are possible |
| Typing by hand | 10 to 20 rows, critical amounts | Slow |

The Excel feature exists on Windows, Mac, the web and phones. On a computer use Data, then From Picture; on a phone use Insert, then Data from Picture, review the flagged cells and insert. General recognition techniques are covered in [extracting text from images with AI](/en/blog/ai-text-recognition-ocr/).

## Prompts for a chatbot

1. `Convert the table in this photo to CSV. Keep the column order. Mark unreadable cells with ??? and do not guess.`
2. `Check quantity times price equals amount on each row and list mismatches.`
3. `Write numbers without spaces or currency words. Use DD.MM.YYYY dates.`
4. `List separately the cells you are unsure about.`

The instruction not to guess matters, otherwise the model may fill a gap with a plausible number.

## Example: a stock notebook (illustrative example)

| Item | Quantity | Price, soum | Amount, soum |
|---|---|---|---|
| LED lamp | 40 | 18,000 | 720,000 |
| Socket | 25 | 22,000 | 550,000 |
| Cable, metre | 100 | 6,500 | 650,000 |
| Total | — | — | 1,920,000 |

Suppose the notebook says 1,920,000 soum. Recalculate in Excel with `=B2*C2` and `=SUM(D2:D4)`. If the AI reads 25 as 26, sockets become 572,000 and the total 1,942,000, so the gap shows at once.

## From Level Marketing's experience: know where a number came from

Level Marketing is a three-year-old marketing agency in Tashkent with more than 25 specialists and over 200 projects. We present the monthly report to each client in person at their office, so there must be an answer to where a figure came from. A table copied from paper raises the same question.

We advise keeping the photo file name, the date and the checker's name in separate columns. If enquiries or calls are still written in a notebook, do not stop at digitising: replying to a lead within 30 minutes means the record must reach a spreadsheet immediately, and a photo taken in the evening is already late. To set up tracking from advertising enquiry to sale, [request a free audit](/en/request/). For a small business the cheapest fix is often not new software but one shared sheet on the phone instead of a notebook, with a clear agreement on who fills it and when.

## Verifying the converted table

An unchecked table is not fit for a report. The routine is short.

1. Compare row and column counts with the paper.
2. Recalculate the total with a formula.
3. Eyeball 10 random cells.
4. Watch look-alike digits: 1 and 7, 0 and 6, 3 and 8.
5. Store phone and account numbers as text so leading zeros survive.

For the next step see [cleaning spreadsheets with AI](/en/blog/clean-spreadsheets-with-ai/).

## What not to upload

Do not send passport copies, customer phone numbers or payroll sheets to a public chatbot. Use a tool your company allows, or cover that column with a strip of paper before taking the photo.

## Typical reading errors and how to catch them

AI mistakes are easy to miss because the output looks tidy. Know in advance how to catch each.

| Error | What it looks like | How to find it |
|---|---|---|
| Missing row | Total lower than on paper | Count rows |
| Shifted columns | Price sits under quantity | Check minimum and maximum of each column |
| Extra or lost zero | 180,000 instead of 18,000 | Sort and inspect extremes |
| Number stored as text | Formula does not add it | Test with `=ISNUMBER()` |
| Empty cell filled in | A dash on paper, a number in the file | Compare blanks with the photo |

If you copy from paper every day, change the way data is recorded: a phone form removes the transfer step altogether, and a simpler paper form with large boxes is easier for both people and AI to read.

## Questions and answers

### Can AI read handwriting?

Sometimes well, sometimes badly, depending on the writing. Check all handwritten numbers.

### Why is there no From Picture button in my Excel?

The feature is for Microsoft 365. Check your version and subscription; Windows also needs the WebView2 component.

### What about a scanned PDF?

Save the page as an image or upload the PDF to a tool that accepts it, then run the same checks.

### Can I process many sheets at once?

One sheet at a time is safer because you know which page holds an error. Merge them at the end.

## Summary

A flat, well-lit photo, a request not to guess and recalculated totals give a usable result. To analyze the finished file, continue with [uploading Excel to ChatGPT](/en/blog/how-to-upload-an-excel-file-to-chatgpt/).

## More on this topic

- [AI text recognition from photos: OCR, tables and number checks](/en/blog/ai-text-recognition-ocr/)
- [Clean spreadsheets with AI: a method and ready prompts](/en/blog/clean-spreadsheets-with-ai/)
- [How to upload an Excel file to ChatGPT and analyze it](/en/blog/how-to-upload-an-excel-file-to-chatgpt/)
