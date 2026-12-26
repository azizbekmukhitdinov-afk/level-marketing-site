---
title: Family Budget Spreadsheet in Excel: Example and Formulas
description: A family budget spreadsheet in Excel: categories, plan and actual columns, SUMIFS formulas, a filled month in UZS, a savings goal and a monthly review routine.
date: 2026-12-27
slug: family-budget-spreadsheet-in-excel
type: article
tags: family budget, Excel, savings, expenses
key: oilaviy-byudjet-jadvali-excel-da
rubric: biznes
cohort: biz3
---

A family budget spreadsheet in Excel has two parts: a journal of all income and spending, and a plan-against-actual report by category. Enter each expense with date, category and amount, set a plan for every category at the start of the month and adjust next month after comparing.

## Layout

Sheet "Journal": A date, B who, C category, D amount, E note. Sheet "Plan": A category, B plan, C actual, D difference. Keep income in its own block.

Sample categories: food, housing and utilities, transport, children and study, health, clothing, debt payments, gifts and weddings, leisure, savings.

## Formulas

Actual on the Plan sheet: =SUMIFS(Journal!D:D, Journal!C:C, A2, Journal!A:A, ">="&$G$1, Journal!A:A, "<="&$G$2), with G1 and G2 the month start and end. Difference: =B2-C2. Share used: =IF(B2=0,0,C2/B2). See [Microsoft's SUMIFS page](https://support.microsoft.com/en-us/office/sumifs-function-c9e748f5-7ea7-455d-9406-611cebce642b). Separators depend on regional settings. Highlight overspending with conditional formatting (=$C2>$B2).

## A filled month in UZS

An illustrative family with two earners, income 14,000,000:

| Category | Plan | Actual | Difference |
|---|---|---|---|
| Food | 4,000,000 | 4,350,000 | −350,000 |
| Housing and utilities | 2,500,000 | 2,400,000 | 100,000 |
| Transport | 1,200,000 | 1,100,000 | 100,000 |
| Children and study | 2,000,000 | 2,000,000 | 0 |
| Debt payment | 1,500,000 | 1,500,000 | 0 |
| Other | 1,300,000 | 1,650,000 | −350,000 |
| Savings | 1,500,000 | 1,000,000 | 500,000 short |
| Total | 14,000,000 | 14,000,000 | 0 |

Food and "other" ran 700,000 over, so savings fell by 500,000, with the other 200,000 covered by savings in other lines. That gap is next month's conversation.

## From Level Marketing's experience: one question per line

Level Marketing is a three-year-old marketing agency in Tashkent; our work includes a strategy that compares plan with actual and a report at month end. The same method is handy at home: for every overspent line ask one question, was the plan wrong or was the cost unexpected?

If you own a business, enter only the salary you take from it, see [How to Separate Business and Personal Money: 7 Steps](/en/blog/how-to-separate-business-and-personal-money/). For the advertising and sales side of the business, a [free audit](/en/request/) can help.

Let everyone see the table, so talks are about figures rather than blame.

One more tip for business owners: keep advertising, stock and rent out of the household sheet; they belong in the business books. With only family money in it, planning is much easier.

## A monthly meeting

Thirty minutes at the start of the month: last month's result, big costs ahead (weddings, school, repairs) and the savings goal. Personal pocket money for each adult reduces arguments. For a large purchase, plan saving: UZS 6,000,000 in six months means 1,000,000 a month.

## A reserve for surprises

Aim for several months of essential costs. Build one month first, then grow it. Put debt due dates in the table and pay on time.

## Common mistakes

Recording only big purchases, forgetting cash, leaving out seasonal costs such as weddings and holidays, filling in from memory and saving without a goal.

## Spread yearly costs across months

Weddings, school preparation or repairs arrive once or twice a year and wreck the budget. In an illustrative case school 3,600,000, repairs 6,000,000 and gifts 2,400,000 total 12,000,000, so set aside 1,000,000 a month using =B2/12 and track the accumulated balance. With irregular income, plan on the lowest of the last six months and send anything above it to reserve, then debts, then wishes. Give help to parents and children's pocket money their own lines. The first month rarely matches the plan: treat it as measurement and start cutting from the third month.

## Keep it simple and watch the fixed share

Start with 8–10 categories, use a data validation drop-down so SUMIFS counts correctly and enter receipts for ten minutes on Fridays. After three months check what share of income goes to fixed costs: the higher it is, the more the reserve matters. Review subscriptions and mobile tariffs. List each instalment with its date and balance and take a new one only if the plan has room. Write goals with a sum and date, such as appliances of 6,000,000 by June.

## Who keeps the table

Name one person responsible, but have everyone report or enter their own spending the same day. Passing the role on each quarter lets the whole family see where the money goes.

## Questions and answers

### What if I have no Excel?

The same formulas work in Google Sheets and you can enter costs on a phone.

### Can I import a bank statement?

Download it as a file and add categories by hand. Do not hand bank data to unknown services.

### How long does it take?

A few minutes a day and half an hour at month end.

## Conclusion

Categories, plan against actual and a monthly talk are the basis. This month, try adjusting the plan for at least one category.

## More on this topic

- [What is a budget? Types, formula and a filled example](/en/blog/what-is-a-budget/)
- [AI budget planner: categories, formulas and 8 prompts](/en/blog/ai-budget-planner/)
- [How to Separate Business and Personal Money: 7 Steps](/en/blog/how-to-separate-business-and-personal-money/)
