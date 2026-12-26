---
title: What is Microsoft Access and how to use it: build a base
description: What is Microsoft Access and how to use it: tables, forms, queries and reports, official limits, how it differs from Excel and a client base example.
date: 2026-12-26
slug: what-is-microsoft-access-and-how-to-use-it
type: article
tags: Microsoft Access, database, Excel, business
key: microsoft-access-nima-va-qanday-ishlatiladi
rubric: biznes
cohort: biz2
---

Microsoft Access is a database program for Windows computers. Data is stored in tables, entered through forms, selected with queries and printed as reports. Unlike Excel, it is built for tables that are linked to one another.

## Why use Microsoft Access

You need it when data starts repeating and one spreadsheet turns into a muddle. Customers, orders and products sit in separate tables linked by codes: change a phone number once and every order shows the new one.

It suits a small internal system, not an online shop or a chain of branches working over the internet.

## Types of Access objects

| Object | Job | Example |
|---|---|---|
| Table | stores data | Customers |
| Form | convenient entry | new order |
| Query | selects and calculates | buyers over 1 million soum this month |
| Report | print-ready output | monthly sales |
| Macro and module | repeated actions | export by a button |

## Where to get it and what it costs

According to [Microsoft support](https://support.microsoft.com/en-US/Access/access-included-as-part-of-microsoft-365-and-office-365-subscriptions), Access comes with certain Microsoft 365 subscriptions, including Business Standard and Premium. There is also a one-time purchase, Access 2024. It runs on Windows only, not on a Mac. Check the current price on Microsoft’s site as of December 2026 and compare plans in [Microsoft 365 for business](/en/blog/microsoft-365-for-business/).

## Limits

The [official specifications](https://support.microsoft.com/en-us/access/access-specifications) cap one .accdb file at 2 GB and allow up to 255 concurrent users. In practice, sharing a file in a network folder can bring slowdowns or corruption long before those limits. Back it up regularly.

## Getting started: a customer base

1. Sketch tables on paper: Customers, Products, Orders, Order lines.
2. Give each a unique ID.
3. Create the tables and choose field types (text, number, date, currency).
4. Link them in the Relationships window.
5. Build an entry form and a monthly report.
6. Test with sample records.

A sample layout:

| Table | Fields |
|---|---|
| Customers | ID, name, phone, district |
| Orders | ID, customer_ID, date, status |
| Lines | ID, order_ID, product_ID, quantity, price |

## From Level Marketing's experience: the base shows ad results

Level Marketing is a marketing agency in Tashkent with more than 25 specialists and over 30 brands as clients. Our process compares plan with actual results, which needs source and status fields in the customer base. Across our ad accounts a furniture and interior lead averages $4.39, so losing one is expensive.

We suggest adding columns for the ad a customer came from, date of first reply and reason for not buying. Then you see how close advertising gets to a sale. A small team may also do well with a CRM, so compare both. To check how ads and your base connect, [book a free audit](/en/request/). At month end, one query showing leads and buyers by source tells you far better where to add budget.

## Access versus Excel

| Criterion | Excel | Access |
|---|---|---|
| Job | calculation and analysis | linked records |
| Duplicates | appear easily | fewer thanks to links |
| Entry | into a cell | through a form |
| Learning | quick | takes time |

For a short list, the comparison [Excel vs Google Sheets](/en/blog/excel-vs-google-sheets/) is enough. If many people must work from a browser, look at [customer base basics](/en/blog/what-is-a-customer-base/) and a web system.

## A useful query

One of the most valuable is finding customers who bought before but not this month. In the query designer add Customers and Orders and set a condition on the last order date. Use the list for follow-up.

## Personal data and security

If the base holds names and phones, limit access and password-protect the file. The rules are covered in [customer database and personal data](/en/blog/customer-database-personal-data-uzbekistan/). Do not collect more than you need.

## When Access is the wrong choice

- The team works on Macs.
- Website orders must arrive automatically.
- Several branches use one base over the internet.
- Full work from phones is needed.

Then plan a web CRM or a server database with a developer.

## Check queries and reports

Verify a query by hand: pick three customers, count their orders and compare with the report. A mismatch usually means a wrong relationship or a customer entered twice. Make the phone field unique and mark required fields in the form.

## Good habits

- Copy the file to another disk every week.
- Give tables and fields clear names.
- Consider splitting data from forms and reports.
- Grant access by role.
- Note why each field exists, so the base stays understandable when staff change.

## A small illustrative example

An air conditioner repair shop in Tashkent has 400 clients, and in Excel one client appears three ways. In Access the client is entered once, each call is a separate record, and the list of people whose last service was 12 months ago comes from one query. A reminder to them may bring repeat orders, which you should measure.

Before building, agree who fills the base every day, because even the best structure is useless without entries.

## Questions and answers

### Does Access run on a Mac?

No, Microsoft offers it for Windows only.

### Can I import Excel files?

Yes, Access imports external data; tidy column names first.

### Is it hard to learn?

Tables and forms take a few days, complex queries need practice.

### How many people can use one base?

The official limit is high, but a shared network folder can cause problems, so test it.

## Conclusion

Access suits a small single-office base, not an internet system. Sketch the tables first. If ad customers get lost in your records, a [free audit](/en/request/) helps.

## More on this topic

- [What is a customer base? Fields, building it and value](/en/blog/what-is-a-customer-base/)
- [Excel vs Google Sheets: which one for business](/en/blog/excel-vs-google-sheets/)
- [Microsoft 365 for business: plans, free web apps and Copilot](/en/blog/microsoft-365-for-business/)
