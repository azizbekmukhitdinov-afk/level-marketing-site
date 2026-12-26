---
title: Sales forecasting with AI: data, prompts and checks
description: Sales forecasting with AI: which data you need, four prompts, an illustrative calculation in soums, how to measure error and what not to upload.
date: 2026-12-26
slug: sales-forecasting-with-ai
type: article
tags: AI, sales forecasting, sales plan, analytics, Excel
key: ai-bilan-savdo-prognozi
rubric: biznes
cohort: biz2
---

Sales forecasting with AI means feeding past sales to an AI tool and asking it to estimate next week's or next month's volume, spot seasonality and outliers, and offer scenarios. A usable result needs a clean table covering several months, a precise question and a later comparison with actual figures. The AI gives an estimate, not a guarantee.

## What data a sales forecast needs

The minimum is a date for each period, sales amount or units, and a short note about what happened then.

| Column | Example | Why |
|---|---|---|
| Date or week | 2026-09-07 | Shows the sequence |
| Sales, soums | 18,400,000 | Main value |
| Number of receipts | 92 | Separates traffic from basket size |
| Ad spend | 2,100,000 | Shows the effect of ads |
| Note | promotion, holiday, out of stock | Explains jumps |

Always flag days when stock ran out, or the model will read low sales as falling demand. One row per period; if a week is missing, write "no data" rather than zero.

## How to forecast with AI, step by step

Clean the data, ask for a method, get three scenarios and test them.

1. Put the table into one format: date, number, note.
2. Hold back the last 1–2 months for testing.
3. Ask for a forecast from the rest and an explanation of the method.
4. Compare with the held-back months and calculate the error.
5. Then forecast the future using all the data.

This is backtesting: do not trust the future until you have seen how well the model predicts what you already know.

## Ready prompts

State the period, the unit and the answer format you want.

```
Below are weekly sales in soums. Give low, middle and high scenarios for the next 4 weeks. Separately state the method used and the assumptions behind it.
```

```
Which weeks differ sharply from usual? Explain using the notes column, and write "unknown" where there is no reason.
```

```
Forecast without the last 8 weeks, then compare with actuals and show the percentage error for each week.
```

```
What might happen to sales if the ad budget falls by 20%? Say honestly whether the data is enough to show that link.
```

## How to measure forecast error

Error is |actual − forecast| ÷ actual × 100%. Illustrative example:

| Month | Forecast, soums | Actual, soums | Error |
|---|---|---|---|
| September | 72,000,000 | 68,000,000 | 5.9% |
| October | 75,000,000 | 83,000,000 | 9.6% |
| November | 90,000,000 | 76,000,000 | 18.4% |

Investigate the big November miss: did a promotion slip, stock run short or a competitor change prices? Writing the reason down improves the next round.

## From Level Marketing's experience: ad numbers are not sales

We are a marketing agency in Tashkent and have managed more than $600,000 of ad budgets in Meta accounts. Average lead cost across our ad accounts varies sharply by niche: about $0.49 in medicine, $1.59 in education and $4.39 in furniture and interior. These are advertising figures, not sales.

For forecasting, convert leads into revenue only with your own conversion rate and never borrow another niche's number. If leads, meetings and payments sit in separate columns, the AI can show which funnel stage is the bottleneck. Mark unanswered enquiries too: our CRM reminds the team about leads nobody has called.

There is also a geographic difference. In education, for example, our average lead cost has been $1.27 in Tashkent and $2.13 in the regions, so do not merge branches and cities into one total; give each its own column and conversion rate.

To look at advertising and sales together, [request a free audit](/en/request/).

## Where AI forecasts go wrong

The model knows nothing about events that are not in the past: a new competitor, a price change, roadworks by your shop. With little data it may present a random spike as a pattern. Recalculate in a spreadsheet, compare with a simple monthly average and ask why. In a mode that runs code you can see the calculation steps; a plain text answer may contain arithmetic errors.

Do not send client names, phone numbers or salaries. Totals and unit counts are enough.

## Which tool to choose

For a small shop, a spreadsheet forecast function plus AI commentary is enough. Excel has a Forecast Sheet tool for time series that accounts for seasonality ([Microsoft guide](https://support.microsoft.com/en-us/office/create-a-forecast-in-excel-for-windows-22c500da-6da7-45e5-bfdc-60a7062329fd), as of December 2026). Seasonality needs at least two full cycles of data. Classic methods are covered in [our sales forecast guide](/en/blog/sales-forecast/) and [AI for spreadsheets](/en/blog/ai-for-spreadsheets/).

## Questions and answers

### How many months of data do I need?

More clean data is better. Yearly seasonality usually needs several years, weekly patterns several months. With a short series, ask only for a rough range.

### Can a new business forecast sales?

Without history it is an assumption model, not a forecast: traffic × conversion × average receipt. Label each input as a guess and update after the first month.

### Can I order stock based on the AI figure?

Build on the low scenario and add in small batches. Decide with your stock and cash flow in mind.

### How often should I update it?

Whenever new actuals arrive, weekly or monthly. Keep old versions for comparison.

## Conclusion

A good forecast starts with a clean table, one clear question and regular checks. Hide the last two months and see how close the AI gets. If the path from lead to payment is unclear, we can sort the metrics in a free audit.

## More on this topic

- [Sales forecasting: pipeline, run-rate and seasonality](/en/blog/sales-forecast/)
- [Lead forecasting: budget, CPL trend and seasonality ranges](/en/blog/lead-forecasting/)
- [AI for Excel and Google Sheets: formulas, cleaning, pivots](/en/blog/ai-for-spreadsheets/)
