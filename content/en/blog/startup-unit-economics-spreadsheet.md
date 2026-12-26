---
title: Startup unit economics spreadsheet: template and formulas
description: Startup unit economics spreadsheet: which inputs to enter, ready formulas, an illustrative example in soums and how to read the result before growing.
date: 2026-12-27
slug: startup-unit-economics-spreadsheet
type: article
tags: unit economics, startup, CAC, LTV, finance
key: startapda-unit-iqtisodiyot-jadvali
rubric: biznes
cohort: biz3
---

A startup unit economics spreadsheet shows how much money one customer brings and how much it costs to win that customer. It holds price, gross margin, churn, CAC and LTV. It answers one question: if you add more customers, will profit grow or will the loss?

The idea itself and the ceiling for ad spend are covered in our article on [unit economics](/en/blog/unit-economics-for-small-business/). Here we build the sheet for a startup with subscriptions or repeat purchases.

## Which inputs go into the spreadsheet

You need only six inputs; formulas produce everything else. Give input cells their own colour so it is clear which numbers a person changes.

| Cell | Metric | Where to get it |
|---|---|---|
| B2 | Monthly revenue per customer | payment system or till |
| B3 | Variable cost per customer | servers, SMS, fees, support |
| B4 | Monthly churn | customers lost ÷ customers at the start |
| B5 | Monthly sales and marketing cost | ads, sales salaries and bonuses |
| B6 | New customers in the same month | CRM |
| B7 | Monthly fixed costs | rent, team, software |

If you have no real figure yet, enter an assumption and label it as one. Replace it with a fact after the first real month.

## Unit economics formulas

Five formulas form the core of the sheet. Copy them into Google Sheets or Excel as they are.

| Result | Formula | Meaning |
|---|---|---|
| Monthly gross profit | =B2-B3 | what one customer leaves behind |
| Customer lifetime, months | =1/B4 | how long they keep paying |
| LTV | =(B2-B3)/B4 | gross profit over the lifetime |
| CAC | =B5/B6 | price of one customer |
| Payback, months | =(B5/B6)/(B2-B3) | time to recover CAC |

Enter churn as a percentage: 8% is 0.08. CAC includes all selling costs, not only ads; see [customer acquisition cost](/en/blog/customer-acquisition-cost-cac/) for details.

## A filled illustrative example

Take a Tashkent startup selling a payment tracking service to learning centres. The figures are an illustrative example.

| Metric | Scenario A | Scenario B |
|---|---|---|
| Monthly revenue per customer | 300,000 soums | 300,000 soums |
| Variable cost | 60,000 soums | 60,000 soums |
| Monthly churn | 8% | 4% |
| Sales and marketing per month | 30,000,000 soums | 30,000,000 soums |
| New customers | 20 | 20 |
| CAC | 1,500,000 soums | 1,500,000 soums |
| LTV | 3,000,000 soums | 6,000,000 soums |
| LTV ÷ CAC | 2 | 4 |
| Payback | 6.25 months | 6.25 months |

The two scenarios differ only in churn, yet LTV doubled. This startup should work on keeping customers before spending more on ads. Thresholds are discussed in the article on the [LTV to CAC ratio](/en/blog/ltv-to-cac-ratio/).

## From Level Marketing's experience: CAC starts with lead cost

Level Marketing is a marketing agency in Tashkent, three years old, with more than $600,000 of ad budgets managed. Our reminder to anyone filling in the CAC cell: the ad account shows the price of a lead, not of a customer.

Across our Meta ad accounts, lead-form leads averaged $1.59 in education and $1.89 in B2B and production. In education the figure was $1.27 in Tashkent and $2.13 in the regions. These are enquiries, not paying customers.

We advise adding two rows between them: conversion from lead to meeting and from meeting to payment. CAC is then built from lead cost, conversions and the salesperson's cost, so you can see which link is getting expensive. We can walk through the calculation in a [free audit](/en/request/).

## How to read the result

First check that gross profit per customer is positive. If it is negative, every new customer increases the loss.

| Situation | Meaning | First step |
|---|---|---|
| Gross profit below zero | the model does not work | change price or unit cost |
| LTV below CAC | customers are costly or leave fast | find out why they leave |
| Good ratio, long payback | pressure on cash flow | offer annual payment |
| Good ratio, short payback | growth can be tested | raise the budget in steps |

## How it connects to runway

Unit economics describes one customer; runway shows how many months the whole company's cash will last. If fixed costs in our example are 60,000,000 soums a month and a customer gives 240,000 soums of gross profit, covering fixed costs plus marketing (90,000,000 soums in total) takes 375 active customers. Until then the company is spending its reserve. But with a steady 20 new customers a month and 8% churn, the active base levels off at about 250 (20 ÷ 0.08), so scenario A never gets there. At 4% churn the ceiling is 500. The method is shown in [burn rate and runway](/en/blog/what-is-burn-rate-and-runway/).

## Common mistakes

- LTV is calculated on revenue without subtracting variable costs.
- The founder's selling time never appears in CAC.
- Yearly churn is projected from two months of data.
- All channels are blended, so the expensive one stays hidden.

## Questions and answers

### Do I need the sheet before the first sale?

Yes. It shows which assumption matters most: price, churn or CAC. Aim your first test at that one.

### How often should it be updated?

Monthly, after the books are closed. Note how each input was obtained, otherwise months cannot be compared.

### What if there are several plans?

Give each plan its own column. A blended average can hide a loss on the cheapest one.

## Conclusion

The strength of the sheet lies in honest inputs, not complexity: six cells, five formulas and one update a month. Find the number that moves the result most and work on it. If the acquisition side is unclear, request a [free audit](/en/request/).

## More on this topic

- [Unit economics: how to know how much you can pay for ads](/en/blog/unit-economics-for-small-business/)
- [LTV:CAC ratio: calculating it on margin and what 3:1 means](/en/blog/ltv-to-cac-ratio/)
- [What is burn rate and runway: formula and example](/en/blog/what-is-burn-rate-and-runway/)
