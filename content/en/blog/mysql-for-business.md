---
title: MySQL for business: what a database is, phpMyAdmin backup
description: MySQL explained for an owner: where clients and orders are stored, Community vs paid editions, a phpMyAdmin backup in 6 steps, a SELECT report and 7 developer questions.
date: 2026-12-13
slug: mysql-for-business
type: article
tags: MySQL, phpMyAdmin, database, website backup, SQL
key: mysql-biznes-uchun
rubric: biznes
---

MySQL is a free, open-source database system: a program that stores your site's or CRM's data (clients, orders, prices, messages) in tables and returns it on request. It is owned by Oracle. For an owner it matters for one reason: if the database is lost without a backup, the business loses its client list and order history.

## What a database is, in plain words

Think of an Excel workbook that thousands of people can open at the same moment without breaking it. A database is the same idea: tables with rows and columns, but with strict rules and a very fast search. The program that looks after those tables is called a database management system, and MySQL is one of the most widespread.

Almost every website built on WordPress, most online shops and many in-house CRMs keep their data in MySQL or a close relative (MariaDB). You do not see it: a visitor presses "Order", the site writes one new row into the `orders` table, and your manager later sees it in the admin panel.

If the difference between a domain, hosting and the server is still blurry, start with [Domain and hosting: what they are, costs and checklist](/en/blog/what-are-domain-and-hosting/).

## Where your clients and orders actually live

| What you see | What is behind it | Typical table |
|---|---|---|
| Order in the shop admin | one row in the database | orders |
| Customer account on the site | one row with phone and email | users / customers |
| Lead from a website form | one row with name, phone, time | leads |
| Product page | row with price and stock | products |
| Blog article | row with the text | posts |

The files of the site (pictures, design) and the database are two different things. A backup of only the files restores the look of the site but not a single order. That is the most common misunderstanding between an owner and a developer.

Personal data of customers sits in these tables, so the rules in [Customer database and personal data in Uzbekistan: a guide](/en/blog/customer-database-personal-data-uzbekistan/) apply to the database as well.

## MySQL Community vs paid editions

On the official site (mysql.com) MySQL is offered in several forms. The Community edition is the free, open-source version under the GNU General Public License; it is the one most hosting companies install. The same site lists paid products for large systems: Standard and Enterprise editions, and HeatWave, a cloud service from Oracle. The official page shows no price list; it directs buyers to MySQL sales, so any price you see elsewhere should be checked there.

For a small business the practical answer is simple: the free Community server is enough for a website, a shop or a CRM. Paid editions are bought by companies that need vendor support, special security tools or very large volumes. As of December 2026 this is how the official pages present them.

## MySQL Workbench, "MySQL online" and downloads

People search "mysql download", "mysql workbench" and "mysql online compiler". Short answers:

- **MySQL Community Server** is the database itself. Download it only from mysql.com; an owner whose site runs on ordinary hosting does not need to install it at all.
- **MySQL Workbench** is a graphical program from MySQL for connecting to a database, drawing a schema and running queries. It is a tool for a developer or an analyst, not for daily owner work.
- **Online SQL compilers** are web pages for practising SQL on test data. Use them to learn and to test a query on fake tables; never paste real client data into them.

## phpMyAdmin: backup in 6 steps

phpMyAdmin is a free web interface for MySQL. Most hosting panels (cPanel, for example) include it. The export function creates a file with SQL commands that can rebuild the database. The steps below follow the usual layout; menu names vary a little between panels.

1. Log in to the hosting panel and open phpMyAdmin.
2. In the left list click the database of your site (not `information_schema`).
3. Open the **Export** tab.
4. Choose the **Custom** method if you want to see the options, format **SQL**; tick compression (zip or gzip) for a smaller file.
5. Press **Export** and save the file on your computer.
6. Copy the file to a second place (an office disk or a corporate cloud) and write the date into its name: `shop_2026-12-13.sql`.

The cPanel side of this is described in [What is cPanel: hosting panel, login and 8 sections you need](/en/blog/cpanel-for-business/). Developers usually make backups from the command line with the official `mysqldump` utility, which, according to the MySQL documentation, produces a logical backup: a set of SQL statements that recreate the tables and data ([dev.mysql.com](https://dev.mysql.com/doc/refman/8.4/en/mysqldump.html)).

A backup that was never restored is only a hope. Once a quarter ask the developer to restore the file on a test copy of the site and show you that the last order is there.

## What never to do on a live database

- **Do not run `DELETE`, `UPDATE` or `DROP` without a backup made the same day.** A `DELETE` without a `WHERE` condition removes every row of the table.
- **Do not experiment on the live site.** Ask for a test copy.
- **Do not share the database password in a messenger.** Create a separate user for each person and remove it when the contract ends.
- **Do not leave phpMyAdmin open to everyone** under a guessable address; ask the hoster about access restrictions and two-step login.
- **Do not store card numbers or passwords in plain text.** Passwords must be stored as hashes.
- **Do not edit a table by hand in phpMyAdmin "just one field"** when a change can be made from the CRM; manual edits skip the system's checks and history.

## How AI helps write a simple SQL report

A question like "how many orders did we get last week, by source?" needs a short `SELECT` query. ChatGPT, Claude or Gemini can write it if you give the table structure and no real data. Prompt:

> Tables: `orders(id, created_at, source, amount, status)`. Write a MySQL query: number of orders and total amount per source for the last 7 days, only status = 'paid'. Explain each line in simple words.

A typical answer looks like this:

```sql
SELECT source, COUNT(*) AS orders, SUM(amount) AS total
FROM orders
WHERE status = 'paid'
  AND created_at >= NOW() - INTERVAL 7 DAY
GROUP BY source
ORDER BY total DESC;
```

Rules: run only `SELECT` queries; check the result against a number you already know (for example the day's orders in the admin panel); never paste client phone numbers or real exports into a chat. More prompts and error checks: [AI SQL query generator: 8 prompts and how to check errors](/en/blog/ai-sql-query-generator/).

## From Level Marketing's experience: why the database decides the quality of leads

Level Marketing is a marketing agency in Tashkent, three years old, with 25+ specialists. We have managed more than $700,000 of ad budgets across 200+ projects, and every one of them ends the same way: a lead from an ad lands in a table, and what happens to that row decides whether the budget paid off.

That is why a lead deserves a reply within 30 minutes, and why our own CRM has an AI assistant that checks the quality of sales calls and reminds the team about leads with no call. A reminder like that is possible only when each lead is a clean row with a status. For you the practical conclusions are these:

- Ask your developer which table receives form leads, and check that a test lead from a phone appears there within a minute.
- Keep the lead status, the date of the first call and the source in separate columns, not in one free-text note; otherwise a report by source is impossible.
- Add a unique rule on the phone number, so one person does not appear five times.
- Request a monthly export of leads and orders in a format you can open yourself.

Our monthly report is presented in person in the client's office, and our 6-step process (brief, strategy, content, launch, optimisation, report) ends with a report against point B, which needs source, lead and call recorded somewhere. If you want to know where your own leads end up, ask for a free audit: [apply here](/en/request/). On CRM choice see [What a CRM is and which one suits a small business](/en/blog/crm-for-small-business/).

## 7 questions to ask your developer about backups

| Question | Good answer |
|---|---|
| How often is the database backed up? | daily, more often for a shop |
| Where are copies stored? | at least one outside the hosting account |
| How many copies are kept? | at least 7 daily and several monthly |
| When was a restore last tested? | within the last quarter |
| Who has database access? | named people, separate users |
| Is the connection to the database encrypted? | yes, or the database is closed to outside access |
| What happens if the hosting account is blocked? | a copy outside it exists and the owner holds it |

## Illustrative example: cost of a lost week

Illustrative example: an online shop receives 20 orders a day with an average basket of 400,000 soums. The last backup is 7 days old and the database fails. Up to 140 orders (about 56,000,000 soums of turnover) exist only in the chat history and payment statements and must be restored by hand, while customers wait for confirmations. A daily backup would have cut the loss to one day. These numbers are made up to show the arithmetic; plug in your own.

## Questions and answers

### Is MySQL free for commercial use?

The Community edition is distributed under the GPL licence and is free to download from mysql.com. Paid editions exist for companies that need vendor support. If you only use a site on hosting, the hoster has already arranged the server.

### What is the difference between MySQL and phpMyAdmin?

MySQL stores the data. phpMyAdmin is a web window for looking at it and for export and import. Without MySQL there is nothing to open; without phpMyAdmin you can still work through the command line.

### Can I give ChatGPT my client list to analyse?

Do not upload real personal data to a public chatbot. Describe the table columns, ask for a query, run it yourself and look at the result locally.

### How often should I back up?

As often as you can afford to lose data. A shop with daily orders needs at least a daily copy; a business-card site can have a weekly one.

## Conclusion

A database is the least visible and the most valuable part of a site. Know where it lives, hold a fresh copy outside the hosting account and test a restore once a quarter. If you want an outside look at how leads from your ads move into your tables, Level Marketing offers a free audit.

## More on this topic

- [What is cPanel: hosting panel, login and 8 sections you need](/en/blog/cpanel-for-business/)
- [AI SQL query generator: 8 prompts and how to check errors](/en/blog/ai-sql-query-generator/)
- [Customer database and personal data in Uzbekistan: a guide](/en/blog/customer-database-personal-data-uzbekistan/)
