---
title: How to extract dates and amounts from contracts with AI
description: How to extract dates and amounts from contracts with AI: prepare PDFs and scans, a ready prompt, a table with quotes, checking, privacy and Excel export.
date: 2026-12-27
slug: how-to-extract-dates-and-amounts-from-contracts-with-ai
type: article
tags: contracts, PDF, AI, documents
key: uzun-pdf-shartnomadan-sana-va-summalarni-ajratib-olish
rubric: biznes
cohort: biz3
---

How to extract dates and amounts from contracts with AI: first make sure the PDF text is readable (a scan needs recognition), then ask the model to list every date and amount in a table with the clause number and an exact quote. Use no row until you have checked it against the document.

## Prepare the file

A PDF is either text (you can select words) or a scan (an image). A scan needs recognition, and 0 and 8 or 1 and 7 get confused there. If pages are skewed or a stamp covers text, rescan. Gather all appendices and amendments, since the latest change often sits in a separate file.

## What to extract

| Data type | Example | Why |
|---|---|---|
| Dates | signing, effective, expiry | Not to miss a deadline |
| Relative terms | "within 5 banking days of invoice" | A date must be calculated |
| Amounts | total, stages, advance | Budget and settlement |
| Penalties | daily percentage, cap | Risk |
| Auto-renewal | notice period | Avoid an unwanted extension |

## A ready prompt

```
From the contract below list all dates, terms and money amounts.
Table: type | value | currency | clause | page | exact quote.
Do not turn a relative term into a date; copy the condition as it is.
If something is missing or unreadable, write "unclear"; do not guess.
List conflicting dates or amounts separately.
Flag where the figure and the amount in words differ.
```

The quote column speeds up checking, since you can search for it in the document.

## Sample result (illustrative)

| Type | Value | Clause | Quote |
|---|---|---|---|
| Expiry | 31.12.2027 | 8.1 | "valid until 31 December 2027" |
| Advance | 15,000,000 so‘m | 3.2 | "30 percent of the total" |
| Penalty | 0.1% a day | 6.4 | "for each day of delay" |
| Renewal | notice 30 days ahead | 8.3 | "otherwise extends for a year" |

The quote states a percentage while the amount was calculated, so check the arithmetic (15,000,000 is 30% of 50,000,000 so‘m).

## Long documents

Split a large file into sections: details, payment, terms, liability. Use the same prompt for each and merge the tables. Ask the model whether it read every page and which it could not recognise. With many similar contracts, keep identical columns.

## Turning relative terms into a calendar

The deadlines most often forgotten are those not written as a date. Add a "trigger event" column: invoice received, goods accepted, work delivered. When the event happens an employee enters the date and a formula computes the deadline.

| Contract phrase | Event | Calculation |
|---|---|---|
| "payable within 5 banking days" | invoice received | count working days without weekends and holidays |
| "delivery in 10 calendar days" | advance received | date plus 10 days |
| "30 days' notice" | expiry date | expiry minus 30 days |

Do not mix banking and calendar days; check the quote. Excel and Sheets have a working-day function, but you enter the local holiday list yourself.

## A second control prompt

After the first table ask: "Compare this table with the contract text. List missed dates and amounts, wrong clause numbers and rows whose quote is not in the text." The last item matters, since a model sometimes shapes a quote to fit the answer. Searching the quote in the document is the safest check.

## From Level Marketing's experience: a date without a reminder is useless

Level Marketing is a marketing agency in Tashkent, three years old, trusted by more than 30 brands with over 200 projects completed. The AI assistant in our CRM reminds the team about leads nobody has called: what works is not what is written down but what is reminded in time.

In strategy work we compare plan with actual, and contracts deserve the same: the written term and the real completion date should sit side by side.

Apply the same principle to contracts: give every extracted date an owner and a calendar reminder, especially expiry and notice dates. With contractors we advise writing the reporting date and payment terms plainly. We can talk about marketing service contracts and how to measure results in a free audit: [send a request](/en/request/).

## Checking in three steps

1. Find each amount in the document by its quote and compare.
2. To catch missed dates, search the text manually for "20", "days" and "month".
3. Compare figures with amounts written in words.

Analysing risky clauses is a different task: see [reviewing contracts with AI](/en/blog/ai-contract-review/) and consult a lawyer.

## Confidentiality

A contract holds bank details, passport data and prices. Use a service your company permits, mask personal data and read the processing terms. If a partner signed a confidentiality agreement, check whether the file may be uploaded to a third party.

## Who does what

Assign roles in advance: who uploads, who verifies the table, who sets reminders. When one person both uploads and approves, errors slip through. A note of who checked each date and when makes the table trustworthy a year later.

## Moving to Excel

Ask for CSV and keep dates in one format, such as 2027-12-31. A filter then shows contracts expiring in the next 60 days. On getting tables out of PDFs see [AI for PDF](/en/blog/ai-for-pdf/).

## Common mistakes

Forgetting appendices; uploading an old version; writing a relative term as a date; leaving out currency; passing the table to accounting unchecked.

## Questions and answers

### Can AI read a scanned contract?
Many services recognise text in images but confuse digits when quality is poor. Always verify amounts.

### Can I rely on the result legally?
No, it is a working list. For a dispute or a large sum, consult a lawyer.

### Can I process many contracts at once?
Yes, but spot-check rows from each file and add a file name column.

## The bottom line

A clean file, a table with quotes and a human check make deadlines easier to control. To put your processes in order, [book a free audit](/en/request/).

## More on this topic

- [Reviewing contracts with AI: risky clauses and lawyer questions](/en/blog/ai-contract-review/)
- [AI for PDF: questions, translation and tables into Excel](/en/blog/ai-for-pdf/)
- [AI for Excel and Google Sheets: formulas, cleaning, pivots](/en/blog/ai-for-spreadsheets/)
