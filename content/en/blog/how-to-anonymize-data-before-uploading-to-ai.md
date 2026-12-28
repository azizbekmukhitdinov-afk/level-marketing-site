---
title: How to anonymize data before uploading to AI
description: How to anonymize data before uploading to AI: what to replace, a code table, hidden layers in files, a worked complaint example and a pre-upload checklist.
date: 2026-12-27
slug: how-to-anonymize-data-before-uploading-to-ai
type: article
tags: AI, privacy, personal data, security
key: hujjatni-ai-ga-yuklashdan-oldin-malumotlarni-yashirish
rubric: biznes
cohort: biz3
---

To anonymize data before uploading to AI, work on a copy, replace everything that points to a person with codes (name → CLIENT-01), delete columns you do not need, clear comments and hidden sheets, and keep the code key separately. Then reread the file as a stranger would: if you can guess who it is about, the job is not finished.

## What the law says

Article 16 of Uzbekistan's law on personal data defines depersonalisation as actions after which it is impossible to tell which particular subject the data belongs to ([lex.uz](https://lex.uz/docs/4396419)). Removing the name alone may therefore not be enough: a phone number, address, employer or rare detail also identifies someone. There is administrative liability for unlawfully processing personal data with AI ([Law ZRU-1115](https://lex.uz/uz/docs/-8008401)). Ask a lawyer about your own case; the wider picture is in [AI and the law](/en/blog/ai-law-uzbekistan-business/).

## What to replace and how

| Data type | Action | Example |
|---|---|---|
| Name | replace with a code | CLIENT-01, STAFF-03 |
| Phone, email, Telegram | delete | column removed |
| Passport, personal ID, card | delete and never upload | — |
| Address | generalise | “Yunusabad district” |
| Date of birth | turn into a range | aged 25–34 |
| Exact amount | range, if precision is not needed | 5–10 million soums |
| Company name | replace with a code | PARTNER-A |
| Rare detail | rewrite | “owner of the only pharmacy” → “business owner” |

Give the same person the same code throughout, otherwise the model loses the connections.

## A four-step routine

1. **Make a copy.** Leave the original alone.
2. **Mark what you need.** To analyse sales stages you need neither names nor phone numbers.
3. **Replace.** Find and replace helps in a spreadsheet; keep the key (“CLIENT-01 = who”) on your own computer in a separate file and never upload it.
4. **Reread.** Check initials, signatures, headers, footers and the file name.

## Hidden places inside a file

Visible text is not everything. Hidden sheets and columns, comments, revision history, the author's name, a notification in the corner of a screenshot and the file name all carry information. A black box drawn over text often does not remove it: it can be copied from underneath. It is safer to move the part you need into a new clean file and upload only that.

## An illustrative example: complaint analysis

Original line: “N. Aliyeva, +998 90 000 00 00, Chilanzar block 12, asked for a course fee refund on 3 March because the evening group was closed.”

Anonymised line: “CLIENT-07, Tashkent, asked for a refund in March because the evening group was closed.”

What the analysis needs, the reason and timing, is kept, and identifying parts are gone. The name and number here are invented.

## From Level Marketing's experience: a summary is enough

Level Marketing is a marketing agency in Tashkent with over 200 projects in 3 years, and we have managed more than $700,000 of ad budgets through Meta ad accounts. Ad analysis hardly ever needs personal data: spend, number of leads, lead cost and stages answer the questions.

For example, across our ad accounts the average lead-form cost in B2B and production is $1.89, with $1.33 in the regions and $2.18 in Tashkent. Reaching that conclusion needs no names or phone numbers. We advise giving AI a table grouped by region and source instead of a CRM export. To discuss how to build a lead report, [request a free audit](/en/request/).

## Can AI do the anonymising?

Notice the circle: if you upload a file to an outside chat asking it to remove personal data, you have already sent it. Do the replacement in a spreadsheet or editor on your own computer. A company-approved tool with processing terms in a contract is a different case; follow your internal rule. Switching off training does not replace anonymisation: see [who can see your chats](/en/blog/does-chatgpt-save-your-chats-and-who-sees-them/).

## Checklist before uploading

- Is it a copy with only the necessary columns?
- Does a search find no phone, card or passport numbers (try “998”)?
- Are comments, hidden sheets and headers cleared?
- Is the file name free of customer names?
- Is the key file definitely not attached?
- Can nobody be recognised from a rare detail?

## How much data each task needs

The level of anonymisation follows from the task. First write down what you expect from the AI, then keep only the columns that serve it.

| Task | Keep | Remove |
|---|---|---|
| Group complaint reasons | date, topic, text | name, phone, address |
| Analyse sales stages | stage, source, date | all customer details |
| Build a shift rota | role, shift | surname, passport, salary |
| Edit a letter | meaning of the text | recipient and bank details |

## Free-text comments

The riskiest place is the “comments” column, where managers may type a phone number, a relative's name or health details. Either remove the column or read it line by line. With hundreds of rows, search for long runs of digits and the “@” sign first. Voice message and call transcripts belong here too.

## Questions and answers

### Is shortening a surname to an initial enough?

Often not. Together with other details, initials can identify someone precisely; use codes.

### How do I upload a contract?

Replace party names, bank details, signatures and amounts with labels and copy only the clauses to be checked. If you are bound by confidentiality, read the [NDA terms](/en/blog/what-is-an-nda/) first.

### What about images and scans?

Crop what is not needed and inspect the result at high zoom. If text is enough, send cleaned text instead of the image.

## Conclusion

The best protection is not sending what is not needed. Codes, generalisation and a last check take a few minutes, and a leak cannot be taken back.

## More on this topic

- [AI and data privacy: what never to paste and which plan to use](/en/blog/ai-data-privacy/)
- [Customer database and personal data in Uzbekistan: a guide](/en/blog/customer-database-personal-data-uzbekistan/)
- [AI and the law in Uzbekistan: what business owners need to know](/en/blog/ai-law-uzbekistan-business/)
