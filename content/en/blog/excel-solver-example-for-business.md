---
title: Excel Solver example for business: production plan
description: An Excel Solver example for business: enable the add-in, set the objective and constraints for a production plan, pick Simplex LP and verify the answer.
date: 2026-12-27
slug: excel-solver-example-for-business
type: article
tags: Excel Solver, linear programming, optimisation, production
key: chiziqli-dasturlash-excel-solver-bilan
rubric: biznes
cohort: biz3
---

This Excel Solver example for business finds how many of two products to make to earn the most profit with limited hours. You set an objective cell, the cells Solver may change and the constraints, then choose Simplex LP, which suits linear problems such as production plans, mixes and budget splits.

## Turn on the Solver add-in

In Excel for Windows: File > Options > Add-Ins, choose Excel Add-ins in the Manage box, click Go, tick Solver Add-in and press OK. The button then appears in the Analysis group on the Data tab. On a Mac use Tools > Excel Add-Ins ([Microsoft instructions](https://support.microsoft.com/en-us/excel/load-the-solver-add-in-in-excel)).

## The problem: two products, three limits

An illustrative workshop makes tables (A) and chairs (B). Profit is 40,000 soums per table and 30,000 per chair, assumed constant.

Limits:

- cutting: A needs 2 hours, B 1 hour, at most 100 hours;
- assembly: A 1 hour, B 1 hour, at most 80 hours;
- demand for tables: at most 40.

## The worksheet

| | A | B | C | D |
|---|---|---|---|---|
| 1 | Item | Table (A) | Chair (B) | Limit |
| 2 | Units to make | 0 | 0 | |
| 3 | Profit, soums | 40000 | 30000 | |
| 4 | Cutting hours | 2 | 1 | 100 |
| 5 | Assembly hours | 1 | 1 | 80 |

Calculated cells:

- total profit (F1): =SUMPRODUCT(B3:C3,B2:C2)
- cutting used (E4): =SUMPRODUCT(B4:C4,B2:C2)
- assembly used (E5): =SUMPRODUCT(B5:C5,B2:C2)

B2:C2 are the variable cells. Some settings use ; instead of the comma.

## Running Solver

In Data > Solver:

1. Set Objective: F1, Max.
2. By Changing Variable Cells: $B$2:$C$2.
3. Constraints (Add): E4 <= D4; E5 <= D5; B2 <= 40; B2:C2 integer (int).
4. Keep non-negative variables ticked.
5. Solving Method: Simplex LP.
6. Solve, then Keep Solver Solution.

The options are described on [Microsoft's page](https://support.microsoft.com/en-us/excel/define-and-solve-a-problem-by-using-solver).

## From Level Marketing's experience: finding the real limit

Level Marketing is a 3-year-old marketing agency in Tashkent with more than $700,000 of Meta ad budgets under its management. Splitting a budget across directions is an optimisation problem too, but advertising is not linear: lead cost can change as spend grows.

In our accounts the average B2B and production lead costs $1.33 in the regions and $2.18 in Tashkent. These are average advertising figures, not sales or a guarantee. Before entering such an average as a fixed coefficient, we advise testing each direction on a small budget and adding the number of calls the sales team can handle as a constraint.

To look at your budget split together, [request a free audit](/en/request/).

## Checking the result

The answer is A = 20 and B = 60. Profit is 20 × 40,000 + 60 × 30,000 = 2,600,000 soums. Cutting is 2×20 + 60 = 100 hours and assembly 20 + 60 = 80. Both resources are fully used: they are the bottlenecks.

Compare by hand: only chairs (80) gives 2,400,000; A = 40 with B = 20 gives 2,200,000. The optimum beats both.

## Changing a limit

If assembly rises from 80 to 90 hours and cutting stays at 100: 2A + B = 100 and A + B = 90, so A = 10, B = 80 and profit is 2,800,000 soums. Ten extra assembly hours are worth 200,000. This is the shadow price idea: if an extra shift costs less, consider it.

## Common mistakes

- a typed number instead of a formula in the objective cell;
- formulas in variable cells;
- mixing units (hours and minutes);
- Simplex LP on a non-linear formula;
- forgetting demand or minimum orders.

If no solution is found, constraints may conflict or the objective may grow without limit: check them one at a time.

## When a linear model fits

Three assumptions must hold: proportionality (twice the units give twice the profit and resource use), additivity (products do not affect each other's profit) and divisibility, or an integer constraint. Volume discounts, overtime pay or demand that depends on price break them. Then split the model or move to the GRG Nonlinear method.

## Other business problems

| Problem | Variables | Objective | Constraint |
|---|---|---|---|
| Delivery | how much from each warehouse | minimum cost | stock and orders |
| Shift rota | staff per shift | minimum payroll | minimum cover |
| Blend | amount of each material | minimum cost | quality rules |
| Budget | sum per direction | maximum result | total budget |

Describe each in words first: what you choose, what you improve and what limits it. Then the sheet is easy.

## Keeping results

In the results window you can keep the solution or restore the original values. To compare scenarios, copy each solution as values to a separate sheet and note the constraints behind it.

## Where a beginner should start

Take a problem with two variables whose answer you can check on paper, and only then grow the model. Label the cells clearly and write the units in the headings.

## Questions and answers

### How does Solver differ from Goal Seek?

[Goal Seek](/en/blog/excel-goal-seek-how-to-use/) changes one input; Solver changes several under constraints.

### Is there Solver in Google Sheets?

Google Workspace Marketplace offers third-party Solver add-ons. Check the developer and the requested permissions before installing one.

### What if the answer is a fraction?

If you need whole units, add an integer constraint.

## Conclusion

State the objective, variables and constraints clearly, solve with Simplex LP and check by hand. For the advertising side there is a [free audit](/en/request/).

## More on this topic

- [Excel Goal Seek: how to use it with real examples](/en/blog/excel-goal-seek-how-to-use/)
- [Weighted average in Excel: formula and examples](/en/blog/weighted-average-in-excel/)
- [How to calculate cost price: formula and 3 examples](/en/blog/how-to-calculate-cost-price/)
