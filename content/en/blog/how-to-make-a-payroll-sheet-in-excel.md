---
title: How to Make a Payroll Sheet in Excel: Formulas and Taxes
description: How to make a payroll sheet in Excel: columns, formulas for 12% income tax, 0.1% pension share and social tax, a partial month and a three-employee example.
date: 2026-12-27
slug: how-to-make-a-payroll-sheet-in-excel
type: article
tags: payroll, Excel, tax, accounting
key: excel-da-ish-haqi-jadvali-tuzish
rubric: biznes
cohort: biz3
---

To make a payroll sheet in Excel, give each employee a row with salary, days worked, bonus, gross pay, 12% personal income tax, net pay and the 12% social tax paid by the company. Keep the rates in separate cells so that a change in law means editing one cell, not every formula.

## Rates

As of December 2026, for a commercial company under general rules, [Articles 381 and 405 of the Tax Code of Uzbekistan](https://lex.uz/docs/4674893) set income tax and social tax at 12%; budget bodies, IT Park residents and privileged categories may differ. The contribution to the individual funded pension account is [0.1%](https://www.gazeta.uz/oz/2026/12/24/savings-accounts/) and is carved out of the income tax. The minimum wage from 1 September 2026 is [UZS 1,360,000](https://lex.uz/docs/-8283656).

On a Settings sheet put B1 = 12% (income tax), B2 = 0.1% (pension share), B3 = 12% (social tax), B4 = working days in the month.

## Columns and formulas

| Cell | Field | Formula |
|---|---|---|
| B2 | Salary | typed |
| C2 | Days worked | typed |
| D2 | Bonus | typed |
| E2 | Gross | =ROUND(B2/Settings!$B$4*C2+D2,0) |
| F2 | Income tax | =ROUND(E2*Settings!$B$1,0) |
| G2 | Of which pension | =ROUND(E2*Settings!$B$2,0) |
| H2 | Net pay | =E2-F2 |
| I2 | Social tax | =ROUND(E2*Settings!$B$3,0) |
| J2 | Company cost | =E2+I2 |

Use commas or semicolons according to your regional settings. The $ sign locks the rate cell when you fill down.

## Filled example (22 working days)

| Employee | Salary | Days | Bonus | Gross | Tax | Net | Social tax |
|---|---|---|---|---|---|---|---|
| Seller | 4,400,000 | 22 | 600,000 | 5,000,000 | 600,000 | 4,400,000 | 600,000 |
| Manager | 6,600,000 | 22 | 0 | 6,600,000 | 792,000 | 5,808,000 | 792,000 |
| Operator | 4,400,000 | 15 | 0 | 3,000,000 | 360,000 | 2,640,000 | 360,000 |
| Total | | | | 14,600,000 | 1,752,000 | 12,848,000 | 1,752,000 |

Illustrative example. Total company cost is 14,600,000 + 1,752,000 = UZS 16,352,000.

## Working back from net pay

If you agreed UZS 5,000,000 net, gross is =ROUND(5000000/(1-12%),0) = 5,681,818. Put in writing which figure was agreed; see [Employment contract in Uzbekistan: terms, duration, contractors](/en/blog/employment-contract-basics-uzbekistan/).

## From Level Marketing's experience: read payroll next to results

Level Marketing is a marketing agency in Tashkent with more than 25 specialists. Here a specialist's bonus depends on the client renewing, and we present the monthly report in person at the client's office. Our practical advice from that: keep the bonus condition in its own column ("target met", "client retained") so at month end it is clear why money was paid.

Before opening a new position, add equipment and software subscriptions to the company cost. We can look at who your team needs, and how that compares with agency services, in a [free audit](/en/request/).

Show each employee a worked bonus example on their own figures before the month starts.

If some people in the team handle advertising or enquiries, write down before the month starts which figure earns a bonus and which sheet it comes from. The accountant then calculates from a written rule instead of a verbal request.

## Checks and deadlines

Under the [Labour Code](https://lex.uz/docs/-6257288) wages are paid at least every half month. Before closing the month, check that the timesheet is complete, each bonus has a basis, nobody on full time is below the minimum and social tax was not deducted from pay. Restrict access to the file because it holds personal data. Start a new sheet each month and leave old ones untouched.

Holiday pay, sick pay, overtime and reliefs follow their own rules, so calculate them with an accountant rather than with a simple formula.

## Testing and protecting the sheet

First recalculate one employee on a calculator: the seller has gross 5,000,000, income tax 600,000 (of which 5,000 goes to the pension account), net 4,400,000 and social tax 600,000. If the sheet disagrees, check that the rate cell holds 12% and not 12. Colour the input cells and lock the formula cells with Review → Protect Sheet. Update the working-days cell every month, take days from the timesheet and keep the basis of each bonus in a note column. Finally, match the total net pay with the bank transfers.

## The yearly view

Once monthly sheets accumulate, add a Year sheet with months in rows and gross payroll, social tax and total company cost in columns. The three employees in the example would cost UZS 196,224,000 over 12 unchanged months (16,352,000 × 12). Before hiring, compare this with revenue in your weakest month.

## Common payroll sheet mistakes

Typical errors are a rate typed inside a formula, social tax deducted from net pay, a total row that does not include a new employee, a cash bonus left out of the sheet and last month's days copied over. Guard against them with a rates sheet, an Excel table that expands by itself and a check row: total net plus total income tax equals total gross (12,848,000 + 1,752,000 = 14,600,000 in the example).

## Questions and answers

### Does the pension share reduce net pay?

No, it comes out of the 12% income tax.

### Can advances sit in the same sheet?

Yes: add an Advance column (K) and calculate the remainder as =H2-K2.

### Does the sheet replace tax reporting?

No. It is an internal calculation; returns are filed in the required way.

## Conclusion

Rates on a settings sheet, nine columns and a manual check of one employee each month are enough for a small team.

## More on this topic

- [How to calculate salary in Uzbekistan: formula and example](/en/blog/how-to-calculate-salary/)
- [Payroll fund: what it is, contents, formula and an example](/en/blog/what-is-a-payroll-fund/)
- [Simple Cash Book in Excel for a Small Business](/en/blog/simple-cash-book-in-excel-for-small-business/)
