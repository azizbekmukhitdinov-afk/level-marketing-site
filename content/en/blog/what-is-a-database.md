---
title: What is a database: types, structure and a shop example
description: What is a database: tables and keys, relational and NoSQL types, how it differs from Excel, what a DBMS is and a ready structure for a small shop.
date: 2026-12-25
slug: what-is-a-database
type: article
tags: database, DBMS, CRM, business
key: malumotlar-bazasi-nima
rubric: biznes
cohort: biz
---

A database is an organised electronic store where information can be found quickly and used by several people at once. An online shop's products, a clinic's patient bookings and the leads in a CRM all live in databases. The software that manages the store is called a DBMS, or database management system.

## How a database is structured

In the most common kind, data is split into tables. Each table describes one thing: customers, products or orders.

- Row (record): one customer or one order.
- Column (field): name, phone, date.
- Primary key: a unique number for each row.
- Foreign key: a link from one table to another.

## Types of databases

The type depends on the shape of the information.

| Type | Good for | Examples |
|---|---|---|
| Relational | orders, payments, stock | MySQL, PostgreSQL |
| Document (NoSQL) | records with a flexible shape | MongoDB |
| Key-value | fast cache and sessions | Redis |
| Columnar | analytics on large volumes | ClickHouse |

Relational databases are queried in [SQL](/en/blog/what-is-sql/). For hands-on detail see the article on [MySQL for business](/en/blog/mysql-for-business/).

## Database vs Excel

A spreadsheet is great for calculations, but when several people type into linked sheets, mistakes multiply. A database separates permissions, rejects invalid values, keeps track of changes and searches millions of rows. A dozen entries a day fit in a sheet; a growing sales team needs a CRM or a proper database.

## Data integrity rules

A database helps only if its contents stay correct. Constraints handle that: the phone field cannot be empty, a price cannot be negative and an order cannot point to a product that does not exist. A transaction treats several actions as one: if money is taken but the order fails to save, everything is rolled back.

Another concept is the index. It works like the index at the back of a book: index a column you search often, such as phone, and lookups speed up. Indexing every column, however, slows down writing.

## Example: a small shop database

Copy this three-table structure and adapt it.

| Table | Fields |
|---|---|
| customers | id, name, phone, source, consent date |
| products | id, title, price_som, stock |
| orders | id, customer_id, product_id, quantity, total_som, date, status |

An order stores only the customer_id instead of repeating the name. If a phone number changes, you fix it once and every order shows the right one.

## From Level Marketing's experience: the forgotten lead

Level Marketing is a three-year-old marketing agency in Tashkent. We run our own CRM, where an AI assistant checks the quality of sales calls and reminds the team about leads nobody has called. It shows that a database can do more than store records: it can prompt action.

Our advice: before switching on ads, decide where each enquiry will land. Keep at least four fields: phone, source, date and status. If requests sink among messenger chats, the ad money is wasted. Make a habit of answering a lead within 30 minutes as well. We can review how your enquiries travel in a [free audit](/en/request/).

We also advise keeping the status list in the CRM short: new, contacted, meeting, sold, declined. When every status has a next step and a date, no lead is left without an owner.

## Keeping a database safe

Give each employee a separate login with only the rights they need, take regular backups and test that you can restore them. If you keep information about people, follow the rules on [customer databases and personal data](/en/blog/customer-database-personal-data-uzbekistan/).

## Questions before choosing

1. How many records are added each day?
2. How many staff work at once?
3. Which reports will you need?
4. Must it connect to the website, Telegram bot and till?
5. Who is responsible for backups and updates?

Illustrative example: a shop with 30 orders a day and three employees is usually served by a ready CRM or accounting program. Building your own from scratch makes sense only when ready tools cannot fit your process.

## Moving from spreadsheets

When moving from Excel, clean the columns first, merge duplicate customers and load a test batch of 100 rows. After the transfer, compare total revenue and customer count with the old file. Do not delete the original: keep it read-only in an archive for a few months.

## Common mistakes

The first is putting several values in one cell, such as two phone numbers separated by a comma. The second is re-creating a customer with every order, so one person appears as five in reports. The third is a shared login, which hides who deleted what. The fourth is having backups nobody has ever tried to restore. One value per field, one customer ID, personal accounts and a monthly test restore prevent all four.

## How the tables connect: sample rows

Keys are easier to understand on actual rows. Here is an illustrative fragment of a shop database.

| order id | customer_id | product_id | quantity | total, so‘m |
|---|---|---|---|---|
| 101 | 7 | 3 | 2 | 240,000 |
| 102 | 7 | 5 | 1 | 90,000 |
| 103 | 12 | 3 | 1 | 120,000 |

The clients table holds the name and phone of client 7 exactly once. The name and price of product 3 also live in one place. An order only points to them by number.

Questions now answer themselves: client 7 ordered twice and spent 330,000 so‘m; product 3 sold 3 units for 360,000 so‘m.

One subtlety: if the product price changes tomorrow, old order totals must not. So the total, or the price at the time of sale, is stored in the order itself. The client’s phone is the opposite case and lives in one place, because you always want the latest value. Ask this of every field when designing: do you need history or the current state?

## Questions and answers

### Is a customer list a database?

Yes, if it is organised. A phone contact list is not a full replacement.

### What is the difference between a database and a DBMS?

The database is the data itself; the DBMS is the software that writes, searches and protects it.

### Can I build one myself?

A simple version works in Google Sheets or a no-code builder. A complex system needs a developer.

### Where is a database stored?

On your own server or in a cloud service. Weigh price, backups and legal requirements.

## Summing up

Tables, keys and permissions are what keep data trustworthy. Write down the questions the database must answer first, then design the fields.

## More on this topic

- [What is SQL: commands, query examples and who needs it](/en/blog/what-is-sql/)
- [What is a server: types, jobs and which one a business needs](/en/blog/what-is-a-server/)
- [What a CRM is and which one suits a small business](/en/blog/crm-for-small-business/)
