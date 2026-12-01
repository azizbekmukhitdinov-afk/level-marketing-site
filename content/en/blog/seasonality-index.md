---
title: Seasonality index: how to calculate it and use it in planning
description: How to calculate a monthly seasonality index from 2–3 years of sales or leads, use it for budget, stock and sales planning, and what to do with only one year of data.
date: 2026-12-01
slug: seasonality-index
type: article
tags: seasonality, forecasting, planning, analytics, sales
key: mavsumiylik-indeksi
rubric: biznes
---

Almost every business has strong and weak months: September for a training centre, May and June for air-conditioner installers, March for a flower shop. The trouble is that most owners "feel" the season without measuring it. So when sales drop in July, panic sets in, and in September there is not enough stock or enough sales staff. A seasonality index turns that feeling into one number per month. This article shows how to calculate it from 2–3 years of data, how to use it for budget, stock and planning, and what to do if you only have one year.

## What a seasonality index is

The index is a month's value relative to a typical month. 1.00 is an ordinary month. 1.48 means the month is 48% stronger than usual. 0.54 is just over half of a typical month. The twelve indexes add up to 12: they redistribute the annual volume across months without changing it.

The index answers three questions:

- **Planning:** how should the annual target be split across months?
- **Analysis:** is this month's drop the season or a real problem?
- **Resources:** when do you need more stock, people and budget?

## What data you need

An index is only as good as its data. Check four things before calculating:

| Requirement | Why it matters | Practical fix |
|---|---|---|
| At least 2 years, ideally 3 | One year mistakes chance for season | With one year, see the section below |
| One metric | Leads and sales may peak at different times | A separate index for each |
| Units or transactions | Price rises and inflation distort money totals | If using revenue, account for price changes |
| Unusual months flagged | Closures, big promotions and stock-outs break the index | Exclude such a month from the average or use the median |

Lead data comes from the CRM, sales data from the till or accounting. If you switched ads off completely for a month in some year, that month reflects your decision rather than demand, so flag it.

## The calculation in four steps

- **1.** For each year, calculate the monthly average: annual total / 12.
- **2.** Divide each month by its own year's average. That gives the month's ratio for that year.
- **3.** For each month, average the ratios across years. If one year is unusual, use the median instead of the mean.
- **4.** Check the sum of the indexes. If it is not 12, multiply each index by 12 / sum.

Step two matters: each month is divided by **its own year's** average. If the business grows 20% a year, every month in year three is bigger than in year one. Divide all years by a single overall average and growth gets mixed up with the season. Dividing each year by its own average strips the growth out.

This is a simplified method. If growth within a year is very fast (say, doubling), dividing by a 12-month moving average is more accurate. For a small or mid-sized business, the four-step method is usually enough.

## Worked example: a training centre's leads

Illustrative example. A training centre counted the leads entering its CRM for three years. It averaged 99.6 leads a month in year one, 121.0 in year two and 141.7 in year three: the business is growing.

| Month | Year 1 | Year 2 | Year 3 | Ratios | Index |
|---|---|---|---|---|---|
| January | 121 | 156 | 171 | 1.22 / 1.29 / 1.21 | 1.24 |
| February | 101 | 120 | 132 | 1.01 / 0.99 / 0.93 | 0.98 |
| March | 94 | 116 | 139 | 0.94 / 0.96 / 0.98 | 0.96 |
| April | 91 | 103 | 126 | 0.91 / 0.85 / 0.89 | 0.88 |
| May | 86 | 104 | 122 | 0.86 / 0.86 / 0.86 | 0.86 |
| June | 57 | 75 | 88 | 0.57 / 0.62 / 0.62 | 0.60 |
| July | 52 | 66 | 79 | 0.52 / 0.55 / 0.56 | 0.54 |
| August | 99 | 117 | 140 | 0.99 / 0.97 / 0.99 | 0.98 |
| September | 146 | 184 | 207 | 1.47 / 1.52 / 1.46 | 1.48 |
| October | 121 | 142 | 181 | 1.22 / 1.17 / 1.28 | 1.22 |
| November | 117 | 136 | 153 | 1.17 / 1.12 / 1.08 | 1.13 |
| December | 110 | 133 | 162 | 1.10 / 1.10 / 1.14 | 1.12 |

Take September: 146 / 99.6 = 1.47 in year one, 184 / 121.0 = 1.52 in year two, 207 / 141.7 = 1.46 in year three. The average is 1.48. The indexes add up to about 12.0, so no normalisation is needed.

The picture is clear: September is the strongest month (+48%) and July the weakest (−46%). The ratios stay close across the three years, so the season is stable and the index can be trusted. If a month's ratios jump around from year to year (say, 0.7 / 1.2 / 0.9), that month's index is unreliable; look for the reason.

## Moving holidays

Some seasons are not tied to a calendar month. Ramadan and the Eid holidays follow the Islamic lunar calendar and move about 10–11 days earlier each year. So the "April index" includes Ramadan in one year and not in another. A business affected by this has two options:

- flag the holiday months when calculating the monthly index, then adjust by hand depending on which month the holiday falls in next year;
- keep a separate "holiday factor" for periods tied to the holiday itself (for example, "the 10 days before Eid").

For dates, see the [marketing calendar 2027](/en/blog/marketing-calendar-2027-uzbekistan/) and the [Ramadan 2027 plan](/en/blog/ramadan-2027-marketing/).

## Using the index in planning

### Sales and lead plans

Splitting an annual forecast into months: **monthly plan = annual plan / 12 × month index**.

Illustrative example. Next year's plan is 1,960 leads, or 163 a month on average. September plan: 163 × 1.48 ≈ 242. July plan: 163 × 0.54 ≈ 88. Split the annual plan evenly into twelve and July sends a false "we missed the plan" signal while September brings false joy at "beating the plan". A more precise monthly lead forecast is covered in the article on [lead forecasting](/en/blog/lead-forecasting/).

### Reading the real trend

Divide actuals by the index and you get a seasonally adjusted number. Illustrative example: 150 leads in March. 150 / 0.96 ≈ 156 is the "season-free" equivalent. Against the planned average of 163, March is about 4% below plan. Without the adjustment, it would be easy to compare March with January (171) and wrongly conclude "we fell 12%".

### Ad budget

You do not have to move the budget fully in line with the index. In strong months competition rises too and each extra lead costs more, while switching ads off completely in weak months slows your entry into the next season. As a starting rule, take about 60% of the index's deviation:

**Budget factor = 1 + 0.6 × (index − 1)**

Illustrative example with an average monthly budget of 10 million soums: September is 1 + 0.6 × 0.48 = 1.29, or 12.9 million; July is 1 + 0.6 × (−0.46) = 0.72, or 7.2 million. Refine it from there with marginal data. The rules for splitting between channels are in the article on [budget allocation by channel](/en/blog/budget-allocation-by-channel/), and the strategy for weak months is in the article on [advertising in the low season](/en/blog/advertising-in-low-season/).

### Stock and staff

The index tells you when you will sell, but orders go in earlier. If delivery takes 45 days, the September order has to be placed in mid-July, in the weakest month, when sales are at their lowest. A business that orders based on current sales enters September without stock. The reorder point is covered in the article on [inventory planning](/en/blog/inventory-planning/).

Staff work the same way: if September brings 242 leads and one sales manager can handle, say, 120 leads a month properly, a second manager must be trained by the end of August.

## If you only have one year of data

An index from a single year cannot separate season from chance: one successful promotion that year becomes "the season". There are three options:

- **Shrinkage.** Average your index with 1: 0.75 instead of 0.50, 1.20 instead of 1.40. This gives a more cautious plan.
- **External data.** Look at the monthly pattern of search queries in your niche in [Google Trends](https://trends.google.com/) or [Yandex Wordstat](https://wordstat.yandex.ru/). They show interest, not sales, but they help confirm or reject the shape of the season.
- **Monthly updates.** Recalculate the index every time a new month of data arrives. By the end of year two you can drop the shrinkage.

With no data at all, set the index to 1 for every month and flag by hand only the seasons you are sure about (for example, the school season).

## Common mistakes

- **A money-based index in years of rising prices.** Price rises look like a season. Count units or transactions.
- **Mistaking your own decision for the season.** A month with ads switched off comes out low; that is not demand. Flag such months.
- **Calculating the index once and forgetting it.** Business models change, and a new product can shift the season.
- **Confusing season with cause.** "Ads worked brilliantly in September" may simply mean demand is high in September. We cover such traps in the article on [correlation vs causation](/en/blog/correlation-vs-causation/).

## Questions and answers

### Should the index be based on leads or sales?

Both, separately. With a long sales cycle, the lead season arrives a month or two before the sales season. Use the lead index for the ad budget and the sales index for stock and cash.

### Can I calculate weekly seasonality too?

Yes, with the same method: divide each weekday by the weekly average. It helps with the sales team's schedule and the daily ad budget.

### Should the most recent year get more weight?

If the business model has changed (a new branch, a new product), yes: for example, 50% for year three, 30% for year two, 20% for year one. If the model is stable, a simple average is enough.

### How precise does the index need to be?

Two decimal places are enough. Treat months that differ by less than 0.05 as the same; a difference that small is usually noise.

## Conclusion

A seasonality index is a table you can build in an hour from 2–3 years of monthly data, yet it changes the plan for the whole year. It lets you split the annual target across months correctly, separate a real drop from the season, and prepare stock and people in advance. If you want to pull your data together and build a marketing plan that fits your season, book a free audit with Level Marketing.

## More on this topic

- [Sales forecasting: pipeline, run-rate and seasonality](/en/blog/sales-forecast/)
- [Inventory planning: reorder point, safety stock and lead time](/en/blog/inventory-planning/)
- [Advertising in the low season: stop or keep going?](/en/blog/advertising-in-low-season/)
