---
title: How to make a chart in Excel: pick the type, step by step
description: How to make a chart in Excel: which chart type fits which question, Recommended Charts, a secondary axis and a worked monthly sales example.
date: 2026-12-27
slug: how-to-make-a-chart-in-excel
type: article
tags: excel, charts, graphs, reporting
key: excel-da-diagramma-va-grafik-yasash
rubric: biznes
cohort: biz3
---

To make a chart in Excel, select your data including headers, go to Insert > Recommended Charts, pick a preview and press OK. Use a line chart for change over time, a column or bar chart to compare categories, and a pie chart only for shares of a whole with a few slices.

## Which chart type to use

Let the question choose the chart.

| Question | Chart | Example |
|---|---|---|
| How did it change | Line | Monthly revenue |
| Which is bigger | Column or bar | Sales by branch |
| What share | Pie, up to five slices | Channel split |
| Are two measures related | Scatter | Budget and leads |
| Two different units | Combo | Revenue and order count |

## Step by step: a column chart

An illustrative example in A1:C5:

| Month | Revenue (million UZS) | Orders |
|---|---|---|
| September | 84 | 210 |
| October | 97 | 236 |
| November | 121 | 301 |
| December | 143 | 355 |

1. Select A1:B5 with the headers.
2. Choose Insert > Recommended Charts ([Microsoft's guide](https://support.microsoft.com/en-us/office/create-a-chart-from-start-to-finish-0baf399e-dd61-4e18-8a73-b3fd5d5680c2)).
3. Pick Clustered Column and press OK.
4. Replace the title with something meaningful: "Monthly revenue, million UZS".
5. Add data labels through Chart Design > Add Chart Element.

A shortcut: select the data and press Alt+F1 to drop a chart on the same sheet. The All Charts tab shows every type.

## Revenue and orders together: a secondary axis

Money in millions and orders in units cannot share a scale without one series looking flat. Select A1:C5, choose Combo under All Charts, set Orders to Line and tick Secondary Axis. The left axis now shows money and the right one shows count. For December, =B5*1000000/C5 gives an average order of about 402,817 soums.

## Trendlines and an honest axis

Add a linear or moving average trendline through Add Chart Element. It shows direction, not a promise: four months cannot separate holiday demand from real growth.

A column chart should start its vertical axis at zero, or the gap between 97 and 121 looks several times larger. Double-click the axis and check the minimum.

For a tiny chart inside a cell, use Insert > Sparklines, which shows each branch's six-month movement in one column.

## From Level Marketing's experience: one chart, one question

Level Marketing is a Tashkent marketing agency that has managed more than 600,000 dollars in Meta ad budgets. Our monthly report is presented in person at the client's office, so a chart that needs a long explanation does not survive the meeting.

Take figures from our ad accounts: the average lead-form lead costs 0.49 dollars in medicine, 1.59 in education and 4.39 in furniture and interior. A sorted horizontal bar chart suits this, because long niche names stay readable and the order shows the gap at once. A pie would mislead, since lead prices are not parts of one total.

We advise writing the takeaway in the title, not the metric name: "More leads, same order value". The owner then knows what to discuss. If you would like your advertising numbers reviewed, [request a free audit](/en/request/).

## Common mistakes

| Mistake | Why it hurts | Better |
|---|---|---|
| 3D charts | Distort height | Flat 2D types |
| A pie with nine slices | Colours blur | Bar chart or an "Other" group |
| Total row inside the range | One giant column | Leave totals out |
| No units | Soums or thousands? | State it in the title |
| New month does not appear | Fixed range | Press Ctrl+T to make a table |

The last tip saves the most time: a chart built on a table grows with it. To narrow the data first, use [filtering and sorting](/en/blog/how-to-filter-and-sort-data-in-excel/); to decide what to plot, start from [how to calculate KPI](/en/blog/how-to-calculate-kpi/).

## Before you send it: a five-minute check

Look at the chart as someone opening the file for the first time. If the main point is not visible within three seconds, simplify.

1. Does the title state a conclusion? Replace "Revenue" with "Revenue rose from 84 to 143 million soums in three months".
2. Are the units written: million soums, pieces or percent?
3. Are extra gridlines, shadows and borders gone?
4. Do you need a legend? With one series, delete it.
5. Is number formatting consistent, with thousands separated?

Save a layout you like through right-click > Save as Template, then pick it next month from the templates group under All Charts so your reports look alike.

## If the chart comes out wrong

The usual problem is swapped rows and columns: metrics appear along the bottom instead of months. Switch Row/Column on the Chart Design tab fixes it. Numbers stored as text show as zero-height columns, so convert them. Missing periods often mean rows are hidden or filtered out.

## Questions and answers

### What is the difference between a chart and a graph?

In everyday speech a graph usually means a line. Excel calls everything a chart.

### Can I make a chart on a phone?

Simple ones, yes. A secondary axis and detailed formatting are easier on a computer.

### How do I move a chart into a document or slides?

Copy it with Ctrl+C and paste with Ctrl+V, then choose whether to keep it linked to the data or insert a picture.

### How should I choose colours?

Give the main series one strong colour and leave the rest grey, so the eye knows where to look.

## Conclusion

Name the question first, then choose: change is a line, comparison is columns, share is a pie. Keep data in a table and label the axes, and the monthly report will not need rebuilding.

## More on this topic

- [How to filter and sort data in Excel: steps and formulas](/en/blog/how-to-filter-and-sort-data-in-excel/)
- [How to print an Excel sheet on one page](/en/blog/how-to-print-an-excel-sheet-on-one-page/)
- [How to calculate KPI: formula, pay example and Excel](/en/blog/how-to-calculate-kpi/)
