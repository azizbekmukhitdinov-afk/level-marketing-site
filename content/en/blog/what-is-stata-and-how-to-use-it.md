---
title: What is Stata and how to use it for data analysis
description: Stata is software for statistics and econometrics. Editions, do-files, first commands, a price and sales example, where to check cost and alternatives.
date: 2026-12-26
slug: what-is-stata-and-how-to-use-it
type: article
tags: Stata, econometrics, statistical analysis, do-file
key: stata-nima-va-qanday-ishlatiladi
rubric: biznes
cohort: biz2
---

Stata is StataCorp's software for data management, statistics, graphics and econometrics. You work through commands and menus and save the analysis in a do-file that can be run again. Economists, researchers, postgraduates and sociologists use it most.

## Why use Stata

Analysing several years of sales, surveys or panel data repeats the same work: cleaning, new variables, model, table. With commands written down you can recalculate any time and others can check. In a company it helps study price changes, demand or promotions. See [Marketing research: low-cost methods for small businesses](/en/blog/marketing-research/).

## Editions

The [edition comparison page](https://www.stata.com/products/which-stata-is-right-for-me/) lists:

| Edition | Max variables | Suits |
|---|---|---|
| Stata/BE | 2,048 | mid-size data, study |
| Stata/SE | 32,767 | larger data |
| Stata/MP | 120,000 | very large data, many cores |

Model regressor limits differ too: 798 in BE and 10,998 in SE. BE is enough for most students.

## First steps

1. Get a licence from the order page or your institution.
2. Import Excel or CSV data.
3. Run `describe` and `summarize`.
4. Count categories with `tabulate`.
5. Create variables and record commands in a do-file.
6. Plot, then model.

| Command | What it does |
|---|---|
| `summarize sales` | mean, minimum, maximum |
| `tabulate region` | counts by region |
| `regress sales price` | linear regression |
| `scatter sales price` | scatter plot |

## Example: price and sales

Illustrative: when a shop raised a price from 100,000 to 120,000 soums, sales fell from 50 to 40 units. Revenue went from 5,000,000 to 4,800,000 soums, 4% less. `regress` shows the link, but ignoring holidays, ads or stock gives a wrong conclusion. See [Correlation vs causation: 5 traps in marketing decisions](/en/blog/correlation-vs-causation/).

## Preparing data

One row per observation and one column per measure, one date format and one currency. Remove merged cells and total rows and spell categories consistently. After import check types with `describe`, because numbers stored as text will not calculate.

## Checking the result

Plot before modelling, since one unusual observation can change the line. Start with a simple model and watch how a coefficient moves as you add factors. If the result depends on one or two observations, state the conclusion cautiously.

## Price

Cost depends on country, edition and licence type: choose your country on the [Stata order page](https://www.stata.com/order/) or ask your university. Do not use cracked copies.

## Alternatives

[What is SPSS and how to use it for survey analysis](/en/blog/what-is-spss-and-how-to-use-it/) suits menu work, R and Python are free and flexible, and Excel covers small calculations.

## Common mistakes

Editing data by hand without a do-file, saving over the raw file, ignoring missing values and judging a model by p-values alone.

## Where to begin

The `help` command explains every other one, for example `help summarize`. Practise `describe`, `summarize`, `tabulate` and a simple chart on a small file, then take one concrete question and solve it end to end in a do-file.

## When you do not need Stata

For monthly sales totals or a simple chart Excel is enough. Stata pays off when you need repeatable models and checkable calculations. Ask what colleagues or a supervisor use, since a shared tool saves time.

## Organising a do-file

Split it into load, clean, analyse and output blocks, comment each, keep file paths in one place, note the version and set a seed if you use random numbers.

## From Level Marketing's experience: data and decisions

Level Marketing is a marketing agency in Tashkent with more than 25 specialists and over $600,000 of ad budgets managed in Meta accounts. In furniture and interior our average lead-form lead costs about $4.39 and a direct message about $1.2, with interior design the most expensive. These are ad figures, not sales.

Leads from Telegram, Instagram and the site may cost differently, so record the source in its own column.

Mark the period the figures cover. Before deciding, note how many observations stand behind each figure. Do not decide on a single average. Split by channel, region and offer, link sales to ad spend, record unsold enquiries and say openly when data is thin. To look at your numbers together, ask for a [free audit](/en/request/).

## Explaining the result

Turn a coefficient into a sentence, report the confidence interval, sample size and limits, and do not claim the model proves causation.

## Questions and answers

### Is Stata free?
No. A university may hold a licence.

### Which edition do I need?
BE for most study work, SE or MP for big data.

### Do I need to code?
Menus exist, but do-files make work repeatable.

### Can I import from Excel?
Yes; tidy column names first.

## What to keep with the report

Store the raw file, the do-file, the export date and a short description of variables. Note which observations were excluded and why, so a colleague can repeat the calculation months later and spot an error if there is one.

## Conclusion

Stata is strong for repeatable, checkable analysis. Use clean data, a do-file and careful conclusions.

## More on this topic

- [What is SPSS and how to use it for survey analysis](/en/blog/what-is-spss-and-how-to-use-it/)
- [Marketing research: low-cost methods for small businesses](/en/blog/marketing-research/)
- [Correlation vs causation: 5 traps in marketing decisions](/en/blog/correlation-vs-causation/)
