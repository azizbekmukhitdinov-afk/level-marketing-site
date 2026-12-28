---
title: How to find duplicate customers in a list with AI
description: How to find duplicate customers in a list with AI: normalise phone numbers, Excel formulas, ready prompts, a worked example and merge rules.
date: 2026-12-27
slug: how-to-find-duplicate-customers-in-a-list-with-ai
type: article
tags: duplicates, Excel, customer database, artificial intelligence
key: ikki-royxatni-ai-yordamida-solishtirib-dublikatlarni-topish
rubric: biznes
cohort: biz3
---

To find duplicate customers in a list with AI, first bring phones and names to one format, then catch exact matches with Excel formulas and give only the similar but differently written records to AI. Review every pair before deleting anything, and keep a copy of the original list.

## Why duplicates appear

One customer enters a database in several ways: an ad enquiry, a call, a note in the shop, a manager's private sheet. The name is written in Cyrillic or Latin letters, the phone with or without +998. The person gets called twice and the customer count in reports is inflated.

## Normalise the format first

Preparation gives the biggest gain.

- Remove spaces, brackets and dashes from phones.
- Use one shape, for example 12 digits starting with 998.
- Trim extra spaces in names with `=TRIM()`.
- Add a "source" column to each list.

Formula for a phone in A2: `=RIGHT(SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(A2," ",""),"-",""),"(",""),")",""),"+",""),9)`. It keeps the last 9 digits. Your locale may need semicolons instead of commas.

## Exact matches with a formula

If keys match exactly you do not need AI. With the second list's keys in column C of the Leads sheet: `=IF(COUNTIF(Leads!C:C,C2)>0,"found","new")`. It is precise, and the data stays on your computer.

| Situation | Tool | Reliability |
|---|---|---|
| Same phone | COUNTIF or XLOOKUP | High |
| Same name, no phone | Filter and manual review | Medium |
| Name spelt differently | AI suggestion | Must be checked |
| Company names differ | AI plus tax ID column | High with tax ID |

## Prompts for AI

1. `Two lists follow with ID, name and city, no phones. Name pairs that may be the same person, give a reason and confidence (high, medium, low) for each. Delete nothing.`
2. `Suggest rules for grouping spelling variants of one first name in Cyrillic and Latin.`
3. `Give Power Query steps to merge two tables by phone and return records found only in the second.`
4. `For each pair suggest which record to keep, preferring the most complete and recent one.`

Do not give the model real phone numbers; ID and name are enough. It may confuse two people with the same surname.

## Example: ad enquiries and a sales list (illustrative example)

| Measure | Count |
|---|---|
| Ad enquiries | 320 |
| Customers in the manager's sheet | 210 |
| Matched by phone | 150 |
| Similar names confirmed by hand | 12 |
| Unique people after merging | 368 |

Calculation: 320 + 210 − 150 − 12 = 368. In this illustrative case 530 rows stand for 368 people and 162 rows repeat.

## From Level Marketing's experience: a repeated enquiry costs money too

Level Marketing has worked in Tashkent for three years, with more than 25 specialists and over $700,000 of ad budgets managed in Meta accounts. Across our ad accounts average lead cost varies sharply by niche: $1.59 in education and $4.39 in furniture and interiors. That is the cost of an enquiry, not of a unique person, so without cleaning the database the real cost of a buyer will differ from what you expect.

We advise looking at two numbers side by side: enquiries and unique phone numbers. A large gap may mean the ads keep reaching the same audience or a form is being sent twice. To examine this campaign by campaign, [request a free audit](/en/request/). One more habit helps: when a new enquiry arrives, the manager searches the number first and continues the existing record. It takes five seconds and makes the month-end cleanup far lighter.

## Merge rules

Before deleting, write down which record counts as the main one.

- With the same phone, keep the record with the latest contact date.
- Do not lose sources and notes; combine them in one cell.
- A number can be shared by a family, so do not merge clearly different names.
- Keep deleted rows on a separate sheet.

To stop new duplicates, add a check on the phone column. A layout is shown in the [customer database template](/en/blog/customer-database-sheet-template/).

## Stopping duplicates from coming back

Cleaning is not a one-off job; if the cause remains, the database is messy again within a month. Agree on four rules.

| Rule | Who | How to check |
|---|---|---|
| Phones typed in one format | All managers | Data validation on the column |
| Search before creating a record | Whoever takes the enquiry | Weekly spot check |
| One script for names | Database owner | Monthly filter |
| Source never left empty | Marketer | Count of blank cells |

Conditional formatting on the phone column highlights a repeat at the moment of entry, in Excel or Google Sheets. After merging, test a sample of 20 merged records against the original rows. If even one combined two different people, tighten the rule and start again from the copy.

## Duplicates among company customers

B2B names diverge even more: "Nur Savdo LLC", "NUR SAVDO" and "Nur-savdo" may be one firm. A phone is a poor key because a company has several contacts. Add a tax ID column and merge on it, keeping contact people as separate rows linked to the company.

## Questions and answers

### Is Excel's Remove Duplicates enough?

For identical values yes. It will not see spelling differences.

### Can I upload both lists to ChatGPT?

Anonymised or coded lists, yes. With customer phones, not without company permission; see [personal data rules](/en/blog/customer-database-personal-data-uzbekistan/).

### How often should I check?

Weekly with a heavy flow of enquiries, monthly for a small database.

### Can I trust a pair found by AI?

No, it is a hypothesis. Confirm with a phone or another exact identifier.

## Summary

Format first, formulas next and AI only for what is left: that saves time and protects data. More on preparing tables in [cleaning spreadsheets with AI](/en/blog/clean-spreadsheets-with-ai/).

## More on this topic

- [Customer database sheet template: columns and status](/en/blog/customer-database-sheet-template/)
- [Clean spreadsheets with AI: a method and ready prompts](/en/blog/clean-spreadsheets-with-ai/)
- [Customer database and personal data in Uzbekistan: a guide](/en/blog/customer-database-personal-data-uzbekistan/)
