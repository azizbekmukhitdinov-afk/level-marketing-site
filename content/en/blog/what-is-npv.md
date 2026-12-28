---
title: What is NPV? Net present value with a worked example
description: What NPV is and how to calculate it: the formula, a full example in Uzbek soum, choosing a discount rate, the spreadsheet function and a decision table.
date: 2026-12-25
slug: what-is-npv
type: article
tags: NPV, investment appraisal, business, finance
key: npv-nima
rubric: biznes
cohort: biz
---

NPV (net present value) is the sum of a project's future cash flows, converted into today's money, minus the initial investment. A positive NPV means the project earns more than the return you require; a negative NPV means your money would do better elsewhere, or the terms of the project need to change.

## The NPV formula and its parts

Each year's cash flow is divided by a discount factor, the results are added up, and the investment is subtracted:

NPV = CF1 / (1 + r) + CF2 / (1 + r)² + … + CFn / (1 + r)ⁿ − I0

| Symbol | Meaning | Where it comes from |
|---|---|---|
| CF | Net cash flow for a year | Money received minus payments and taxes |
| r | Discount rate | Alternative return and risk |
| n | Number of years | Life of the equipment or project |
| I0 | Initial investment | Purchase, fit-out, working capital |

Cash flow is not the same as profit: goods sold on instalments already appear in profit while the money is not yet in your account. The article on the [cash flow statement](/en/blog/cash-flow-statement/) shows why.

## NPV example: a new line for a bakery

Illustrative example: an owner in Tashkent wants an extra production line costing 220 million soum. Over three years it is expected to bring 100, 120 and 140 million soum of net cash, and the required return is 24% a year.

| Year | Cash flow, million soum | Divisor (1.24ⁿ) | Present value, million |
|---|---|---|---|
| 1 | 100 | 1.2400 | 80.6 |
| 2 | 120 | 1.5376 | 78.0 |
| 3 | 140 | 1.9066 | 73.4 |
| Total | 360 | — | 232.1 |

NPV = 232.1 − 220 = **12.1 million soum**. Without discounting, the gain looks like 140 million (360 − 220), yet once time and risk are counted the cushion is only about 12 million. Sales falling slightly short of plan would push the project below zero.

## How to choose the discount rate

The rate is what the same money could earn elsewhere at a similar level of risk. Start from the cost of your loan or a deposit return and add a margin for business risk. The Central Bank's policy rate as of December 2026 is [14% a year](https://cbu.uz/uz/monetary-policy/publications/press-releases/5204267/), but it is not a ready-made rate for an owner, since commercial loans are priced differently.

In the bakery case the answer depends heavily on the rate: NPV is 54.6 million at 14%, 27.7 million at 20% and minus 8.3 million at 30%. Calculate three scenarios rather than one number.

## From Level Marketing's experience: build the forecast from lead cost

The weakest part of any NPV is the sales forecast, which often rests on "the market is big". Level Marketing is a marketing agency in Tashkent, three years old, with more than 200 projects behind us. Across our Meta ad accounts the average cost of a lead differs a lot by niche:

| Niche | Average lead cost |
|---|---|
| Education | $1.59 |
| B2B and production | $1.89 |
| Furniture and interior | $4.39 |

These are advertising figures, not sales. They do let you forecast from the bottom up: how many leads you need, what share may buy, and what that costs in ads. Our advice is to run a small test campaign before calculating NPV for a new branch or line, then put the real lead cost into the sheet. You can discuss a starting point for your niche in a [free audit](/en/request/).

## NPV vs IRR and payback period

NPV answers in money, [IRR](/en/blog/what-is-irr/) answers in percent, and payback answers in time.

| Metric | Question | Weak spot |
|---|---|---|
| NPV | How much value is added? | Sensitive to the rate |
| IRR | What percentage does the project earn? | Hides project size |
| Payback | When does the money return? | Ignores later cash flows |

When choosing between two projects, the higher NPV is usually the better guide because it shows the gain in money.

## Calculating NPV in Excel or Google Sheets

Both have an NPV function, but it treats the first value as received one period from now. So keep the initial investment outside the function:

=NPV(24%, B2:D2) − A2

Here A2 holds the investment (220) and B2:D2 the three annual flows. The logic behind the conversion is explained in [what is discounting](/en/blog/what-is-discounting/).

## A template you can copy

Fill in this table before deciding; treat each row as a separate assumption to verify.

| Row | What to enter | Year 1 | Year 2 | Year 3 |
|---|---|---|---|---|
| Sales | Units × average price | | | |
| Variable costs | Materials, delivery | | | |
| Fixed costs | Rent, salaries, ads | | | |
| Taxes | Your accountant's estimate | | | |
| Net flow | Sales minus costs and taxes | | | |

Then check three things. Working capital: a new line needs money for stock and for goods sold on credit, and leaving it out of I0 inflates NPV. Ramp-up: capacity is not fully used in the first months, so set first-year sales lower. Cannibalisation: if the new product takes sales from an old one, count only the extra cash. In a pessimistic version cut sales by, say, 20 percent (an illustrative figure) and see whether NPV changes sign. If it does, test that assumption in the market first.

## Questions and answers

### What if NPV equals zero?
The project delivers exactly the required return with no cushion. Unless there is a strategic reason, improve the terms or look at another option.

### Is NPV only for large companies?
No. A second shop, new equipment or a franchise can be assessed with a three-row table. Accuracy depends on how honest the cash flow estimate is.

### How should inflation be handled?
Keep cash flows and the rate on the same basis, both including inflation or both excluding it. Mixing them distorts the result.

### What if the equipment is sold at the end?
Add the expected sale price, after tax, to the final year's flow. Use a cautious estimate.

## Conclusion

NPV forces you to compare future money with today's money. Build three scenarios, include working capital in the investment and base revenue on real sales data. If advertising is supposed to create the demand, test your expected lead cost with a [free audit](/en/request/).

## More on this topic

- [What is investment: types, ROI formula and an example](/en/blog/what-is-investment/)
- [Business plan template with a filled example (Uzbekistan)](/en/blog/business-plan-template/)
- [Break-even point: in units and money, plus your ad budget](/en/blog/break-even-point/)
