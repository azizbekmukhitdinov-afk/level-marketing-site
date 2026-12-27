---
title: Google Sheets formulas for ad reports: a template
description: Google Sheets formulas for ad reports: CTR, cost per click and lead, ROAS, SUMIFS and QUERY by channel, a sheet layout and a worked example in soums.
date: 2026-12-27
slug: google-sheets-formulas-for-ad-reports
type: article
tags: Google Sheets, ad report, formulas, analytics
key: reklama-hisoboti-uchun-google-sheets-formulalari
rubric: sotuv
cohort: biz3
---

Google Sheets formulas for ad reports need to produce six numbers: CTR, cost per click, cost per lead, lead-to-sale conversion, customer acquisition cost and ROAS. They are simple divisions wrapped in IFERROR, and SUMIFS or QUERY is enough to total them by channel.

## Lay out the sheet first

One row is one day, one channel, one campaign. Keep raw data on a sheet called Data and build the report on another.

| Column | Content | Example |
|---|---|---|
| A | Date | 2026-12-01 |
| B | Channel | Meta |
| C | Campaign | Trial lesson |
| D | Spend, soums | 200,000 |
| E | Impressions | 13,000 |
| F | Clicks | 160 |
| G | Leads | 8 |
| H | Sales | 1 |
| I | Revenue, soums | 900,000 |

Keep the column order and enter plain numbers, never words like "200k".

## The core formulas

These are for row 2 with comma separators. If your locale uses a decimal comma, replace the argument commas with semicolons; the locale is set under File and Settings, as [Google Help](https://support.google.com/docs/answer/58515?hl=en) describes.

| Measure | Formula | Format |
|---|---|---|
| CTR | =IFERROR(F2/E2,0) | percent |
| CPC | =IFERROR(D2/F2,0) | soums |
| CPM | =IFERROR(D2/E2*1000,0) | soums |
| CPL | =IFERROR(D2/G2,0) | soums |
| Lead to sale | =IFERROR(H2/G2,0) | percent |
| CAC | =IFERROR(D2/H2,0) | soums |
| ROAS | =IFERROR(I2/D2,0) | multiple |

IFERROR returns 0 instead of a division error. Careful: a CPL of 0 on a day without leads does not mean free. Returning an empty string "" on such days keeps charts honest.

## Totals by channel with SUMIFS

[SUMIF and SUMIFS](https://support.google.com/docs/answer/3093583?hl=en) add rows that meet conditions. With the channel name in A2 and the period start and end in B1 and C1:

=SUMIFS(Data!D:D,Data!B:B,A2,Data!A:A,">="&$B$1,Data!A:A,"<="&$C$1)

That is spend. Swap D for G for leads, H for sales and I for revenue. Calculate ratios **from the totals**: an average of daily CPLs gives the wrong answer.

## The whole report in one formula: QUERY

The [QUERY function](https://support.google.com/docs/answer/3093343?hl=en) runs a query over your data:

=QUERY(Data!A1:I1000,"select B, sum(D), sum(F), sum(G), sum(H), sum(I) where B is not null group by B",1)

Channels group themselves and a new one appears without edits. The column letters in the query must match the Data sheet.

## Example: three channels in a month

The figures are illustrative.

| Channel | Spend | Leads | Sales | CPL | CAC | ROAS |
|---|---|---|---|---|---|---|
| Meta | 6,000,000 | 240 | 36 | 25,000 | 166,667 | 4.5 |
| Google | 4,000,000 | 100 | 20 | 40,000 | 200,000 | 4.5 |
| Telegram | 2,000,000 | 40 | 4 | 50,000 | 500,000 | 1.5 |
| Total | 12,000,000 | 380 | 60 | 31,579 | 200,000 | 4.0 |

Revenue is 27, 18 and 3 million soums. Telegram has the dearer lead and converts 10% against 15–20% elsewhere. ROAS is not profit, though: with high product costs even 4.0 can lose money.

## From Level Marketing's experience: a report starts with a plan

Level Marketing is a marketing agency in Tashkent with more than 25 specialists, and we present the monthly report in person at the client's office. At the strategy stage plan and actual sit side by side. So add a plan column next to each measure and show the gap with =IFERROR(actual/plan-1,0) as a percentage. A number without a plan does not say whether it is good.

A benchmark helps too: in the lead-form ads of our Meta accounts the average lead costs $1.59 in education, $1.89 in B2B and production and $2.02 in real estate. These are ad figures, not sales, and yours may differ. We can go through your report in a [free audit](/en/request/).

Also name an owner: who enters data on which day and who checks it. A sheet nobody owns goes stale within two weeks and decisions get made on old numbers.

## Making the report readable

- Freeze the header row and first column.
- Format money with thousands separators.
- Use conditional formatting to flag CPL above your limit.
- Note changes in a comments column, such as a new video on the 10th.
- To pull data from another file use [IMPORTRANGE](https://support.google.com/docs/answer/3093340?hl=en) and watch who has access; a file with customer phones should not be shared by open link.

## Week-on-week comparison

Owners usually ask whether this week beat the last one. Put the current period's dates in B1 and C1 and the previous one's in B2 and C2, pull spend and leads for each with SUMIFS, then use =IFERROR(current/previous-1,0).

| Measure (illustrative) | Last week | This week | Change |
|---|---|---|---|
| Spend | 1,500,000 | 1,800,000 | +20% |
| Leads | 60 | 63 | +5% |
| Cost per lead | 25,000 | 28,571 | +14% |

Budget rose 20% but leads only 5%, so find which campaign absorbed the extra before raising again.

## Checking the data itself

Add a check column on the Data sheet: =IF(F2>E2,"clicks exceed impressions",IF(H2>G2,"sales exceed leads","")). A sale may land on a later day than its lead, so annotate such rows instead of deleting them. A drop-down in column B keeps channel names identical.

## Questions and answers

### Why does my formula return an error?

Usually the argument separator does not match the locale, or a number was typed as text.

### Are ROAS and ROI the same?

No. ROAS divides revenue by ad spend; ROI takes profit into account.

### Meta bills in dollars. How do I convert to soums?

Add a rate column and keep the rate used on each row, taken from your bank or cbu.uz.

### Where do sales come from?

From the CRM or the sales team's sheet. Without a source on each lead you cannot count sales by channel.

## Conclusion

A good report is clean raw data, ratios inside IFERROR and totals through SUMIFS or QUERY. Add plan and comment columns and it becomes a tool for decisions.

## More on this topic

- [Google Sheets for marketers: 6 tools around one leads table](/en/blog/google-sheets-for-marketers/)
- [AI for Excel and Google Sheets: formulas, cleaning, pivots](/en/blog/ai-for-spreadsheets/)
- [CRM template in Google Sheets: columns, formulas, routine](/en/blog/crm-template-in-google-sheets/)
