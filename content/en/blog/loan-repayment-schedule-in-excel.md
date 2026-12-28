---
title: Loan Repayment Schedule in Excel With the PMT Function
description: Build a loan repayment schedule in Excel with PMT and IPMT: annuity and declining payments, a UZS 100 million worked example and a total interest comparison.
date: 2026-12-27
slug: loan-repayment-schedule-in-excel
type: article
tags: loan, Excel, PMT, finance
key: excel-da-kredit-tolov-jadvali-hisoblash
rubric: biznes
cohort: biz3
---

A loan repayment schedule in Excel starts with the PMT function: =PMT(annual rate/12, number of months, -loan amount) gives the fixed monthly instalment. Then for each month you calculate interest (balance × monthly rate), principal (payment minus interest) and the new balance until it reaches zero.

## What you need

Fix four inputs: amount, annual rate, term in months and payment type (annuity or declining). Fees and insurance may come on top of the rate, so take them from the contract. All figures below are illustrative: UZS 100,000,000, 24% a year, 12 months. Take real terms from a bank's official offer; we are not recommending any.

B1 = 100000000, B2 = 24%, B3 = 12, B4 = monthly rate =B2/12.

## The PMT formula

=PMT(B4, B3, -B1). The minus sign makes the result positive. [Microsoft's PMT page](https://support.microsoft.com/en-us/office/pmt-function-0214da64-9a63-4996-bc20-214433fa6441) stresses that rate and period must use the same units, so divide an annual rate by 12 for monthly payments. Use commas or semicolons according to your regional settings.

In the example the instalment is UZS 9,455,960. Over 12 months that totals 113,471,516, including 13,471,516 of interest.

## Building the table

From row 7 use the columns month, payment, interest, principal and balance. First row: B8 =PMT($B$4,$B$3,-$B$1), C8 =$B$1*$B$4, D8 =B8-C8, E8 =$B$1-D8. From the second row: C9 =E8*$B$4 and E9 =E8-D9. Fill down for 12 rows.

| Month | Payment | Interest | Principal | Balance |
|---|---|---|---|---|
| 1 | 9,455,960 | 2,000,000 | 7,455,960 | 92,544,040 |
| 2 | 9,455,960 | 1,850,881 | 7,605,079 | 84,938,961 |
| 3 | 9,455,960 | 1,698,779 | 7,757,180 | 77,181,781 |
| 6 | 9,455,960 | 1,223,978 | 8,231,982 | 52,966,905 |
| 12 | 9,455,960 | 185,411 | 9,270,549 | 0 |

[IPMT](https://support.microsoft.com/en-us/office/ipmt-function-5cce0ad6-8402-4a41-8d29-61a0b054cb6f) returns the interest for one period: =IPMT($B$4,1,$B$3,-$B$1) is the first month. Rounding can shift the balance by a few soum, and the bank's schedule prevails.

## From Level Marketing's experience: put the instalment next to the sales plan

Level Marketing is a three-year-old marketing agency in Tashkent with more than 200 projects behind it. If a business borrows to fund advertising or equipment, we advise placing the monthly instalment beside the sales plan and testing it against the weakest month. Lead cost varies by niche: across our ad accounts it averages $4.39 in furniture and $2.02 in real estate and construction.

That is the price of a lead, not of a sale. Take the lead-to-deal conversion from your own records before deciding whether the business can carry the debt. For the advertising side, request a [free audit](/en/request/).

It also helps to test a borrowed-money campaign on a small budget first and scale it once the lead price and close rate are known.

## Annuity versus declining payments

With declining payments the principal is split evenly, =$B$1/$B$3, and interest is charged on the balance. In the example principal is 8,333,333, the first payment 10,333,333, the last 8,500,000 and total interest 13,000,000.

| Measure | Annuity | Declining |
|---|---|---|
| First payment | 9,455,960 | 10,333,333 |
| Last payment | 9,455,960 | 8,500,000 |
| Total interest | 13,471,516 | 13,000,000 |

An annuity is easier early on and simpler to plan; declining payments cost less overall but are heavier in the first months. See [What is an annuity payment: formula and worked example](/en/blog/what-is-an-annuity-payment/).

## Early repayment

Add an extra-payment column and subtract it from the balance: E9 =E8-D9-F9, so later interest falls. Whether the bank shortens the term or lowers the instalment, and whether it charges a fee, is in the contract. Basics are covered in [What is a bank loan? Types, formula and terms](/en/blog/what-is-a-bank-loan/).

## Checks

Confirm the rate is annual, the term is in months, fees are included and the principal column adds up to the loan: =SUM(D8:D19) should equal 100,000,000. Copy the dates into [What Is a Payment Calendar and How to Build It](/en/blog/what-is-a-payment-calendar-and-how-to-build-it/).

## How the term changes the cost

A longer term lowers the instalment but raises total interest. Try 12, 24 and 36 months in B3: the payment is =PMT($B$4,B3,-$B$1) and total interest =B3*payment−$B$1. Side by side you see the price of a comfortable instalment. Often the shortest term that cash flow can carry is the sensible one. Test the rate too: replace 24% with 28% and note the difference, especially if the contract allows the rate to change.

## Questions and answers

### Why is PMT negative?

Excel marks money out with a minus sign. Put a minus before the loan amount or use ABS.

### How do I turn 24% into a monthly rate?

For monthly payments use 24%/12 = 2%. That is the nominal rate; the effective rate including fees may be higher.

### Will my table match the bank's schedule?

Not always, since a bank may charge interest by days. Treat the bank figures as final.

## Conclusion

PMT gives the instalment and three formulas split it by month. Before deciding, check that a weak month can cover it and read the contract.

## More on this topic

- [What is an annuity payment: formula and worked example](/en/blog/what-is-an-annuity-payment/)
- [What is a bank loan? Types, formula and terms](/en/blog/what-is-a-bank-loan/)
- [What Is a Payment Calendar and How to Build It](/en/blog/what-is-a-payment-calendar-and-how-to-build-it/)
