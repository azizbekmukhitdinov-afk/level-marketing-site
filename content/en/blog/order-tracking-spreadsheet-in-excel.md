---
title: Order tracking spreadsheet in Excel: columns and formulas
description: Order tracking spreadsheet in Excel: the columns you need, a status list, overdue highlighting, debt formulas and a monthly report.
date: 2026-12-27
slug: order-tracking-spreadsheet-in-excel
type: article
tags: excel, order tracking, spreadsheet, sales
key: excel-da-buyurtmalar-jadvali-yuritish
rubric: biznes
cohort: biz3
---

An order tracking spreadsheet in Excel follows one rule, one order per row: number, date, customer, phone, product, amount, paid, balance, due date, status and owner. Status comes from a drop-down list, the balance is calculated and overdue rows highlight themselves through conditional formatting.

## Columns to set up

| Column | Name | What goes in |
|---|---|---|
| A | No. | Unique number |
| B | Date | Day received |
| C | Customer | Name or company |
| D | Phone | As text |
| E | Product | Short description |
| F | Amount | In soums |
| G | Paid | Advance |
| H | Balance | =F2-G2 |
| I | Due | Delivery date |
| J | Status | From a list |
| K | Source | Ad, referral, shop |
| L | Owner | Manager |

Select the range and press Ctrl+T so new rows inherit formulas and formatting.

## Status list and numbering

For column J use Data > Data Validation > List: `New,Confirmed,In production,Delivered,Closed,Cancelled` ([drop-down list](https://support.microsoft.com/en-us/excel/get-started/create-a-drop-down-list)). Free typing breaks the report.

## Highlighting overdue orders

Select A2:L500, then Home > Conditional Formatting > New Rule > Use a formula:

`=AND($I2<>"",$I2<TODAY(),$J2<>"Closed",$J2<>"Cancelled",$J2<>"Delivered")`

Choose a fill colour. Late orders stand out each morning. Freeze the header with View > Freeze Panes.

## Report formulas

On a separate sheet:

- Month total: =SUMIFS(F:F,B:B,">="&DATE(2026,12,1),B:B,"<"&DATE(2027,1,1),J:J,"<>Cancelled")
- Outstanding balance: =SUMIFS(H:H,J:J,"<>Cancelled")
- In production: =COUNTIF(J:J,"In production")
- By source: =COUNTIF(K:K,"Ad")

Illustrative: 40 orders in a month worth 96,000,000 soums with 71,000,000 paid leaves 25,000,000 outstanding.

## Who enters what

Fix one rule per event: the manager adds an order right after the call, whoever takes the money marks the payment and the person handling delivery changes the status. No row is left without an owner.

## From Level Marketing's experience: why the Source column matters

Level Marketing is a marketing agency in Tashkent, three years old, with more than 200 projects behind it. An ad account shows enquiries and their price only. Whether someone became a customer is known by your sheet, so we advise filling in Source from day one.

A cheap lead and a useful one can differ. In our ad accounts a furniture lead from a Meta lead form averages 4.39 dollars, while a direct message costs about 1.2. Only your records show which brings more orders. We also set a standard of answering a lead within 30 minutes.

To look at your advertising and orders together, [request a free audit](/en/request/).

At month end put enquiries and orders side by side for each source.

## A daily routine

1. In the morning check highlighted rows.
2. Call the orders marked New.
3. In the evening enter payments in column G.
4. Save a copy once a week.

Once customers return, the same data supports an [RFM analysis](/en/blog/rfm-analysis/). If several people use the file, set [Google Sheets permissions](/en/blog/google-sheets-sharing-permissions-for-staff/). When reminders, call records and many stages appear, consider a CRM.

## A filled example

Illustratively, order 101 worth 3,200,000 soums is delivered with 1,000,000 paid, so 2,200,000 is still owed and the customer goes on the call list. Order 103 worth 5,600,000 was due on 20 December and is still in production, so on 27 December the formatting highlights it.

## A debtor list and results by source

In Microsoft 365 =FILTER(A2:L500,(H2:H500>0)*(J2:J500<>"Cancelled"),"no debts") keeps the list current on a separate sheet. A small table with =COUNTIF(K:K,A2) and =SUMIFS(F:F,K:K,A2) totals orders per source. Divide ad spend by the number of orders from ads to get the cost of one order, converting dollars at one stated rate.

## Rules that keep it healthy

Never delete rows, mark them Cancelled. Keep one fact per cell, one date format and one person responsible for payments. When managers forget callbacks or one customer appears three times, it is time for a CRM.

## Four questions for a weekly review

Which orders are late and why, how much is owed and who is calling, which source grew or fell, and at which status orders wait longest. Give each answer an owner and a date.

Show the team the sheet with real orders, check it every evening during the first week and drop columns nobody uses. From old paper records move only the open orders.

## Questions and answers

### What if an order has several products?

Add an items sheet with order number, product, quantity and price, and total it with SUMIFS.

### How do I block duplicate numbers?

Use custom data validation on column A: =COUNTIF($A:$A,A2)=1.

### How should I store phone numbers?

Set Text format beforehand so the plus sign and zeros survive.

### One file per month or one file?

One file filtered by date is easier. When it grows large, archive last year.

## Conclusion

One row per order, a fixed status list, formulas for debt and lateness, and a source column that shows what your advertising returns.

## More on this topic

- [CRM template in Google Sheets: columns, formulas, routine](/en/blog/crm-template-in-google-sheets/)
- [How to make an invoice in Excel: layout and formulas](/en/blog/how-to-make-an-invoice-in-excel/)
- [How to filter and sort data in Excel: steps and formulas](/en/blog/how-to-filter-and-sort-data-in-excel/)
