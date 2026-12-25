---
title: What is a dataset: types, example and preparation
description: What a dataset is, how training, validation and test sets differ, a business dataset template, quality criteria and privacy rules before you use it.
date: 2026-12-25
slug: what-is-a-dataset
type: article
tags: dataset, data collection, AI training, analytics
key: dataset-nima
rubric: biznes
cohort: biz
---

A dataset is data gathered in an organised way for analysis, training or testing a model: a customer list, ten thousand photos, call recordings or a sales table. Its quality directly shapes the result of a model or a report.

## Types of dataset

They differ by the form of the data.

| Type | Example | Used for |
|---|---|---|
| Tabular | Sales, leads | Reports, forecasts |
| Text | Reviews, chats | Classification, chatbot |
| Images | Product photos | Recognition |
| Audio | Calls | Speech to text |
| Mixed | Text and pictures | Large AI models |

## Training, validation and test sets

When training, data is split into three parts. The model learns from the first, settings are chosen on the second and final quality is measured on the third. The test part must not take part in training, or the score looks falsely good.

| Part | Job | Rough share (illustrative) |
|---|---|---|
| Training | Learning | 70% |
| Validation | Tuning | 15% |
| Test | Final score | 15% |

## Signs of a good dataset

Completeness, accuracy, currency, no duplicates and representativeness matter. The last means data reflects reality: a set made only of Tashkent customers will describe the regions poorly.

## A business dataset template

Start with a CRM or spreadsheet using these columns.

| Column | Format | Why |
|---|---|---|
| Date | dd.mm.yyyy | Seasonality |
| Source | from a list | Ad effect |
| Product | from a list | Demand |
| Status | new, sold, lost | Outcome |
| Lost reason | from a list | Improvement |
| Amount | soum | Revenue |

When values are picked from lists instead of typed, data stays clean. A [CRM](/en/blog/crm-for-small-business/) makes this easy.

## Cleaning the data

1. Merge duplicates by phone number.
2. Flag empty and wrongly formatted cells.
3. Unify spellings such as “Tashkent” and “Toshkent”.
4. Remove unneeded personal data.
5. Log changes and keep the original file.

Illustrative: of 1 000 rows, 120 are duplicates and 80 lack a source. Analysis is reliable on about 800 rows, and the report should say so.

## Checking quality: five questions

Before giving a table to a model or a report, answer these. Is every column filled, and what share of cells is empty? Are there duplicates? Are dates and amounts in one format? Which period is covered, and is the data outdated? Which customer group is missing? Write the answers as numbers, for example "the source column is 12% empty", so you can compare next month. Give the check to one person, or everyone will assume someone else does it.

## From Level Marketing's experience: a set of ad videos

We are a marketing agency in Tashkent with more than 25 specialists. We transcribed about 3 000 of our own ad videos and matched them with hook rate, hold rate and lead cost. That is effectively a large dataset: one video per row, one measure per column.

A practical tip: keep numbers and texts in one table, or linking them later is hard. Describe on one sheet what each column means. We can organise your ad data together in a [free audit](/en/request/).

The same order works for a small business: record the source and the outcome of every enquiry. After a few months you will see which advertising led to sales from your own data, not from a guess. We suggest starting with one small task and measuring what changed.

## Where to get ready datasets

Open platforms and government open data exist, but read the licence, since some forbid commercial use. Your own data is usually the most useful. For analysis, see [AI for data analysis](/en/blog/ai-for-data-analysis/) or the tool [Julius AI](/en/blog/julius-ai-for-business/).

## Privacy and rights

Use personal data only with consent and a clear purpose. Remove or encode names, phones and passports that analysis does not need. Check a third-party service’s terms before uploading and ask a lawyer about legal duties.

## Common mistakes

Mixing test data into training, collecting only successful cases, blending old prices and products, leaving column meanings undescribed. Each leads to a convincing but wrong conclusion later.

## Labelling: giving data a meaning

Many tasks need more than raw data: every row also needs the right answer. To teach a model to sort 500 customer messages, each one is given a category. This work is called labelling or annotation.

| Message (illustrative) | Category | Urgency |
|---|---|---|
| "How much is it?" | price | normal |
| "My order did not arrive" | complaint | high |
| "Which branch has it?" | address | normal |
| "Can I pay in instalments?" | payment | medium |

Before labelling, write a short guide with a definition and two examples for each category. Let two colleagues label the same 50 messages separately and compare. If they disagree on 10 of 50, the problem is not the people but confusing categories: sharpen the definitions and try again. Mark doubtful rows as "unclear"; a forced choice misleads the model.

In Uzbekistan messages often mix Uzbek and Russian, Latin and Cyrillic. Include such examples, otherwise testing will look better than real use.

## A one-page dataset passport

Someone opening the table months later must understand it. Copy this template:

> Name: … Purpose: … Source: … Period: … Rows: … Meaning of columns: … Who has access: … Last update: … Known gaps: …

The last line is the most useful. A sentence such as "source was not recorded in March" or "few customers from the regions" protects you from a wrong conclusion. Put the date in the file name and keep the previous version, so you can later show which data a report came from.

## Questions and answers

### Is an Excel file a dataset?

Yes, a tidy table is one.

### How much data is needed?

It depends on the task; quality and representativeness matter more than size.

### What is synthetic data?

Computer-generated records that fill rare cases but do not replace real testing.

### Who is responsible?

The company that collects the data must protect it.

## Conclusion

A dataset is the raw material of AI and analytics. Tidy columns first, remove duplicates and errors, then turn to a model.

## More on this topic

- [AI for data analysis: cleaning, pivots and checking the maths](/en/blog/ai-for-data-analysis/)
- [Julius AI: analysing Excel and CSV by chat, price and privacy](/en/blog/julius-ai-for-business/)
- [What a CRM is and which one suits a small business](/en/blog/crm-for-small-business/)
