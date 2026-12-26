---
title: How to turn a table into a chart with AI in 5 steps
description: How to turn a table into a chart with AI: preparing data, picking a chart type, the Google Sheets and ChatGPT routes, five prompts and result checks.
date: 2026-12-26
slug: how-to-turn-a-table-into-a-chart-with-ai
type: article
tags: charts, AI, Google Sheets, reporting, prompts
key: ai-bilan-jadvaldan-diagramma-yasash
rubric: biznes
cohort: biz2
---

How to turn a table into a chart with AI: prepare a clean table, state what you want to show, ask for a suitable chart type or the chart itself, and check the figures against the original. A chat that accepts files can draw it for you, and in Google Sheets you add one in a few clicks.

## Prepare the data

Half of success is table order: one record per row, a clear header in the first row, no blank rows or merged cells. [ChatGPT help](https://help.openai.com/en/articles/8437071-data-analysis-with-chatgpt) recommends the same.

| Bad | Good |
|---|---|
| a "Total" row in the middle | total separate or calculated |
| "12 (March)" in one cell | date and number in separate columns |
| soums and dollars mixed | one unit |
| empty header | "Month", "Enquiries", "Spend" |

## Which chart to choose

The type follows the question: change, comparison or share.

| Question | Chart |
|---|---|
| Change over time | line |
| Who has more | column |
| Long names | horizontal bars |
| Parts of a whole (under 5) | pie |
| Link between two numbers | scatter |
| Funnel stages | horizontal bars in order |

Flowcharts are another task: [AI for diagrams and flowcharts](/en/blog/ai-diagram-generator/).

## Two routes: spreadsheet or chat with a file

**In Google Sheets:** select the cells, choose Insert then Chart, then change the type in the side panel ([Google help](https://support.google.com/docs/answer/63824)).

**In a chat:** upload the table (CSV or XLSX) and ask in plain words. According to OpenAI, bar, line, pie and scatter charts can be interactive, other types return as images, and the result can be downloaded as PNG. Plans and limits change, so check the official page.

## Five-step routine

1. Write the question: "Which month had the most enquiries?"
2. Clean the table and state units.
3. First ask AI which chart fits and why.
4. Build it and add a title, axis labels and units.
5. Check 2–3 values against the source table.

## Five ready prompts

> Which 3 charts would be useful for this table and what questions do they answer? Give type and reason.

> Show enquiries by month as a line chart with axis names and units.

> Show cost per lead by channel as horizontal bars, cheapest first.

> Use only numbers from the table. If a value is missing, do not guess; tell me.

> Under the chart write a two-sentence conclusion for a manager. State a cause only if the table shows it.

## Example input and result (illustrative)

| Month | Enquiries | Spend, soums |
|---|---|---|
| January | 80 | 4,000,000 |
| February | 110 | 4,400,000 |
| March | 90 | 4,500,000 |

Request: "Show enquiries as columns and cost per enquiry as a separate line." Result: columns 80, 110, 90; line 50,000, 40,000, 50,000 soums (spend / enquiries). February had more enquiries at a lower cost; the chart does not say why.

## From Level Marketing's experience: a chart for a decision

We are a marketing agency in Tashkent: 3 years old, more than 25 specialists, over 30 brands. We present reports to clients in person at their office and build our process from point A to point B. So a chart should answer one question: did we get closer to the goal?

Numbers side by side are easy to compare. In our ad accounts the average cost per lead is $0.39 for electronics shops, $1.59 for education and $4.39 for furniture. These are ad figures, not sales, and horizontal bars show such a comparison clearly. If you need your ad report organised, [request a free audit](/en/request/).

A practical tip: keep a monthly report to two or three charts, progress to goal, spend and channel comparison, each with one sentence on what happened and what you will do.

## Chart checklist

- Does the axis start at zero? A cut axis exaggerates differences.
- Are units and period stated?
- Do pie slices total 100% and stay within five?
- Are colours distinct on a phone?
- Did AI invent any value?

For formulas and cleaning see [AI for Excel and Google Sheets](/en/blog/ai-for-spreadsheets/). For tool choice read [Excel vs Google Sheets](/en/blog/excel-vs-google-sheets/).

## Confidential data

Do not upload customer names, phones, salaries or contract numbers: delete the columns or replace them with codes. Rules are in [AI and data privacy](/en/blog/ai-data-privacy/). If AI writes the report text too, use the [AI for business reports](/en/blog/ai-for-reports/) template.

## Common problems and fixes

Dates in the wrong order usually mean they are stored as text: change the column to date format. Very different units flatten one series: use two charts or a second axis. Overlapping labels call for horizontal bars. A plotted total means the "Total" row is inside the range. Describe a problem to AI with column names and 3–4 sample rows instead of a screenshot.

## Questions and answers

### Can AI build a chart from a photo of a table?

It can read it, but numbers in images are not always recognised. Give a text file and check each value.

### When is a pie chart a bad choice?

With many slices or small differences the eye cannot tell them apart. Horizontal bars are clearer.

### How do I put the chart into a presentation?

Download a PNG or copy it from the sheet. A linked chart suits changing data.

### Is there a free way?

Charts in Google Sheets work on a free account. Chat service limits depend on the plan.

## Conclusion

A clean table, a precise question, the right type and a number check are enough. A [free audit](/en/request/) can help make your marketing report readable.

## More on this topic

- [AI for Excel and Google Sheets: formulas, cleaning, pivots](/en/blog/ai-for-spreadsheets/)
- [AI for diagrams and flowcharts: Mermaid code and examples](/en/blog/ai-diagram-generator/)
- [AI for business reports: a weekly owner report template](/en/blog/ai-for-reports/)
