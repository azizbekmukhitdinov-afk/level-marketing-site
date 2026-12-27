---
title: ChatGPT file upload limits and supported formats
description: ChatGPT file upload limits: 512 MB per document, 20 MB per image, about 50 MB per spreadsheet, three files a day on Free. Formats, errors and fixes.
date: 2026-12-27
slug: chatgpt-file-upload-limits-and-supported-formats
type: article
tags: ChatGPT, file upload, limits, formats
key: chatgpt-da-fayl-yuklash-cheklovlari-qanday
rubric: biznes
cohort: biz3
---

ChatGPT file upload limits are 512 MB for a document or presentation, 20 MB for an image and about 50 MB for a CSV or spreadsheet, with a 2 million token cap on text files. Free users get three file uploads a day, and the general rate is up to 80 files every three hours.

The figures come from the [OpenAI help article](https://help.openai.com/en/articles/8555545-file-uploads-faq) as of December 2026. OpenAI may lower the limits at peak hours.

## Size and count limits

| Item | Limit |
|---|---|
| Document or presentation | up to 512 MB each |
| Text document | up to 2 million tokens |
| CSV or spreadsheet | about 50 MB, depending on row size |
| Image | up to 20 MB |
| Audio file | up to 512 MB |
| Upload rate | up to 80 files per 3 hours |
| Free plan | 3 uploads a day |
| Storage | 25 GB per user, 100 GB per organisation |

In projects, Free allows up to 5 files, Go and Plus up to 25, and Edu, Pro, Business and Enterprise up to 40.

## Which formats ChatGPT accepts

- **Documents and text:** DOCX, PDF, TXT, Markdown, HTML, XML, JSON, YAML, RTF, ODT, EML and Python files.
- **Spreadsheets:** XLSX, XLS, CSV, TSV, ODS.
- **Presentations:** PPTX, ODP.
- **Images:** PNG, JPEG and non-animated GIF.
- **Audio:** WAV, MP3, OGG, FLAC, AAC, M4A and others.

A Google Docs .gdoc file cannot be uploaded directly; export it as PDF or DOCX first.

## Audio and video

Audio upload is available on paid plans with supported models and not yet on Free. In Chat, GPT‑6 “Instant” handles recordings up to 6 minutes. Video attachments depend on the account and app, and deeper video analysis is offered on Plus, Pro, Business and Enterprise in Work and Codex. A successful upload does not guarantee the whole file was analysed.

## From Level Marketing's experience: split large jobs

We are a marketing agency in Tashkent. We transcribed and compared about 3,000 of our own ad videos, and our team has 25+ specialists. The most useful habit with large volumes is not to cram everything into one file.

We suggest deleting unused columns, removing customer names and phone numbers and asking one question per file. For a lead table, a precise task such as “count enquiries by source” is far more reliable than a vague “analyse this”. Check the number with one formula in Excel.

One more practical point: put one person in charge of preparing the file and keep a template table. If the columns stay the same every month, you need not rewrite the request, and results are easy to compare. Before showing an answer to a client, check that the total matches the source.

If you want to review your advertising reports together, [request a free audit](/en/request/).

## The file will not upload

| Symptom | Cause | Fix |
|---|---|---|
| “Upload limit reached” | the 3-hour or daily limit | wait until the time shown |
| A big spreadsheet is rejected | the roughly 50 MB threshold | split by year or month |
| A chart inside a PDF is ignored | the image was not extracted | send it separately as PNG or JPEG |
| Storage is full | the 25 GB cap | delete old files under Settings → Storage |
| Audio is not transcribed | wrong model or plan | check the model and plan |
| Limits look wrong | you are in another account | check the account and subscription |

Failed attempts can count towards the rate limit, so do not retry the same file over and over.

## Prepare the file first

1. Give it a clear name, such as “sales-november.xlsx”.
2. Put column names in the first row.
3. Remove merged cells and empty rows.
4. State the currency in the column name: “amount, UZS”.
5. Delete or replace personal data.

A sample request:

> The attached table has source, date and amount columns. Show the number of enquiries and the average amount for each source in a table, and tell me which rows you left out.

## Which plan is enough

For one or two documents a day, the three free uploads may do. If you analyse tables and contracts daily, the limit runs out quickly. We do not repeat prices here: [ChatGPT pricing: Free, Go, Plus, Pro and Business plans](/en/blog/chatgpt-plans-pricing/). Before paying, note for a week how often you hit the limit and decide from that.

## A large report in parts: illustrative example

Say a shop has a year of sales in one heavy table. Instead of uploading everything at once, split it into four quarters, ask each file the same question, paste the four result tables into a new chat and compare the grand total with Excel.

If quarterly revenue is 120, 150, 135 and 195 million soums (illustrative), the year must total 600 million. A different figure means some rows were dropped or a column was read as text.

## Files in projects

If you need the same document every day, such as a price list or brand guide, a Project is handier than attaching it to each chat. The number of files depends on the plan, so pick the essential ones. Project files are processed differently from chat attachments, and images inside a document may not be included. To ask about a specific chart, attach the PDF to the chat or send the picture separately.

## Questions and answers

### How many files can I upload to ChatGPT?

The general cap is 80 per three hours, and three a day on Free; it can be lower at busy times.

### Why was even a small file rejected?

It may be the token cap, full storage, the daily limit or an unsupported format.

### Are my files used for training?

It depends on your Data controls setting; check Settings → Data controls and do not upload confidential documents.

## Conclusion

Remember 512 MB per document, 20 MB per image, about 50 MB per spreadsheet and three free files a day. Split large jobs and compare the numbers with the source.

## More on this topic

- [How to ask ChatGPT questions about a photo](/en/blog/how-to-ask-chatgpt-questions-about-a-photo/)
- [ChatGPT pricing: Free, Go, Plus, Pro and Business plans](/en/blog/chatgpt-plans-pricing/)
- [How to use ChatGPT for business: a starter guide for owners](/en/blog/how-to-use-chatgpt-for-business/)
