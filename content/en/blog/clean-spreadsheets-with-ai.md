---
title: Clean spreadsheets with AI: a method and ready prompts
description: Clean spreadsheets with AI: duplicates, blank cells and phone formats, ready prompts, built-in Google Sheets and Excel tools and how to check.
date: 2026-12-26
slug: clean-spreadsheets-with-ai
type: article
tags: AI, data cleaning, Excel, Google Sheets, customer database
key: ai-bilan-malumotlar-jadvalini-tozalash
rubric: biznes
cohort: biz2
---

To clean spreadsheets with AI, ask an assistant for formulas, rules or code that remove duplicates, extra spaces and inconsistent phone numbers or dates. The safest way is to copy the file first, show the model anonymised sample rows and check every change before you move it into your working database.

## Which errors spoil a spreadsheet most often

Usually the same customer entered twice, mixed phone formats and numbers stored as text.

| Problem | Example | Fix |
|---|---|---|
| Extra spaces | "Aziz  Karimov " | TRIM function |
| Mixed case | "TASHKENT", "tashkent" | PROPER or a fixed list |
| Phone format | 90 123-45-67, +998901234567 | One template |
| Date as text | "5 Sept", "05.09.26" | One date format |
| Duplicate row | Same client twice | Match on a key column |
| Mixed currency | "150,000", "$12" | Separate currency column |

## Cleaning order in 6 steps

Order matters: format first, then duplicates. Otherwise identical records look different and slip through.

1. Copy the original file and add the date to its name.
2. Trim spaces and unify letter case.
3. Bring phones and dates to one shape.
4. Flag duplicates by a key such as phone and review before deleting.
5. Colour blank and doubtful cells.
6. Count changed rows and check 20 random ones by hand.

## Ready prompts

Give the column names, 5–10 anonymised examples and the result you want.

```
In Google Sheets, column A holds phones written differently (examples: 90 123-45-67, 998901234567, +998 (90) 1234567). Write a formula that turns them all into +998XXXXXXXXX and marks "check" when it cannot.
```

```
Column B has names with extra spaces and mixed case. Give a formula and how to apply it.
```

```
A client's phone appears in several rows. Give a formula that flags duplicates without deleting them.
```

```
List cleaning rules for these rows. Where something is unclear, do not fill it in; ask a question.
```

That last rule matters most: models like to fill gaps "logically". Never let them guess phones, amounts or addresses.

## Example: before and after

The rows below are illustrative.

| Before | After |
|---|---|
| "  nodira  usmonova " / 90-111-22-33 | Nodira Usmonova / +998901112233 |
| "NODIRA USMONOVA" / +998901112233 | Flagged as duplicate |
| "Sardor" / 9 0 222 33 44 | Sardor / +998902223344 |
| "Kamola" / (empty) | marked "check" |

Do not delete the second row straight away: make sure it holds no note or payment missing from the first.

## Built-in tools in Google Sheets and Excel

You do not always need AI. Google Sheets has Data → Data cleanup for removing duplicates and trimming whitespace ([official help](https://support.google.com/docs/answer/6325535?hl=en), as of December 2026). Excel has similar commands and the TRIM and PROPER functions. AI helps with complex rules, such as handling several formats in one formula. More on formulas in [AI for spreadsheets](/en/blog/ai-for-spreadsheets/).

## From Level Marketing's experience: a clean base keeps leads

We are a marketing agency in Tashkent with more than 25 specialists (ads, SMM, video, analytics) and over 200 projects behind us. In our own CRM an AI assistant checks the quality of sales calls and reminds the team about leads with no call. Reminders like that only work with an orderly database: if one person is stored with two different numbers, their history splits in two.

Our advice: write down one phone format as a team rule and check it when a lead arrives. Convert numbers from ad forms into the same shape so enquiries are not counted twice.

This matters for reporting too: when the lead count in the ad account does not match the records in your CRM, check duplicates and wrong numbers first and only then draw conclusions about the ads.

If leads are getting lost, [request a free audit](/en/request/).

## Privacy

Do not upload your whole customer base to a public chat. Replace names and numbers with invented ones for samples and run the resulting formula inside your own file, so personal data never leaves the company. Paid business plans may have different data terms; read them in the service's rules.

## How to check the result

Compare row counts and the total of the money column before and after each step. If the total changes, find out why. Move duplicates to a separate sheet before deleting them so you can restore a mistake.

## A one-page rule sheet for your customer base

So cleaning does not become a recurring fire drill, give the team short entry rules. AI can draft them; you approve.

| Field | Rule | Example |
|---|---|---|
| Name | Capitalised, surname last | Nodira Usmonova |
| Phone | +998 and 9 digits, no spaces | +998901112233 |
| Date | day.month.year | 07.09.2026 |
| Amount | number only, in soums | 1500000 |
| Source | picked from a list | Instagram, Telegram, referral |

A dropdown (data validation) for the source column in Google Sheets stops "insta", "INSTA" and "Instagram" from appearing side by side. Convert old rows with a mapping table from the AI, old spelling on the left and correct one on the right, after reviewing it yourself.

## When not to trust the AI

The model cannot know that two rows with the same name and different phones are one person. Even a matching address does not justify merging without a check. Money amounts must never be "roughly" corrected either; resolve differences with payment records. Ask for a list of doubtful pairs and decide yourself. Keeping that list on its own sheet is useful later, because you can see what was merged and why.

## Questions and answers

### Can AI clean the file by itself?

Some assistants accept a file and return a corrected version. You still have to verify it, since the model may merge cells wrongly.

### What if I cannot code?

Formulas are enough. Ask for each step with menu names and try it on a small copy first.

### Which column should identify duplicates?

A phone or order number is more reliable than a name, since names often repeat.

### How often should I clean the data?

Validate at entry and run a full review once a month.

## Conclusion

Cleaning starts with format, continues with duplicates and ends with verification. Work on a copy and reject values the AI has guessed. If you need help putting your database and lead flow in order, we can look at it in a free audit.

## More on this topic

- [AI for Excel and Google Sheets: formulas, cleaning, pivots](/en/blog/ai-for-spreadsheets/)
- [AI for data analysis: cleaning, pivots and checking the maths](/en/blog/ai-for-data-analysis/)
- [How to build a dashboard with AI: from sheet to panel](/en/blog/how-to-build-a-dashboard-with-ai/)
