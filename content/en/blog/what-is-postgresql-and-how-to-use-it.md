---
title: What is PostgreSQL and how to use it: a simple guide
description: PostgreSQL is a free open source database: versions, installing it, a first table and query, backups, how it differs from MySQL and a business example.
date: 2026-12-26
slug: what-is-postgresql-and-how-to-use-it
type: article
tags: PostgreSQL, database, SQL, server
key: postgresql-nima-va-qanday-ishlatiladi
rubric: biznes
cohort: biz2
---

PostgreSQL is a free, open source relational database management system: data lives in tables and you read and change it with SQL queries. It serves as the store behind websites, CRMs, online shops and accounting systems, keeping customers, orders and payments linked and reliable.

## What PostgreSQL is used for

It suits software where many people write at once and records relate to each other. In a learning centre, students, groups, lessons and payments sit in separate tables that are linked, and the database stops you enrolling a student into a group that does not exist. Basics are in [what a database is](/en/blog/what-is-a-database/).

The official [licence](https://www.postgresql.org/about/licence/) is a liberal open source one, so there is no licence fee. Money goes on servers, setup and people.

## Versions and support

As of December 2026 the newest major version is 19, released on 19 November 2026. Each major version is supported for five years ([policy](https://www.postgresql.org/support/versioning/)).

| Version | Status | End of support |
|---|---|---|
| 19 | supported | November 2031 |
| 18 | supported | November 2030 |
| 17 | supported | November 2029 |
| 14 | ended | 12 November 2026 |

If you are on an old version, plan the upgrade and rehearse it on a test server.

## A first table and query

After installing, connect with `psql` or a graphical client. A minimal shop example:

```
CREATE TABLE customers (
  id serial PRIMARY KEY,
  name text NOT NULL,
  phone text UNIQUE
);
INSERT INTO customers (name, phone) VALUES ('Aziza', '+998900000000');
SELECT name, phone FROM customers WHERE name = 'Aziza';
```

A repeated phone number returns an error: the `UNIQUE` constraint blocks duplicate customers. For commands see [what SQL is](/en/blog/what-is-sql/).

## How tables relate: a learning centre

A foreign key makes one column refer to another table's key. A sample design: students (id, name, phone), groups (id, title, teacher), enrollments (student_id, group_id, date) and payments (id, student_id, amount, date). One student can join several groups, every payment has an owner, and "who has not paid this month?" becomes a single query. Do not store the same fact in two places.

## Indexes and speed

As tables grow, searches can slow. Put an index on a frequently searched column, for example `CREATE INDEX ON payments (date);`, but not on everything, because writes get slower. `EXPLAIN` shows why a query is slow.

## From Level Marketing's experience: messy customer data

Level Marketing is a marketing agency in Tashkent with more than 200 projects in three years, and we use our own CRM. Its AI assistant checks sales call quality and reminds the team about leads with no call, which is only possible with orderly data.

Before choosing technology, write down the required fields: phone, source, date, status, owner. If an ad lead has no source recorded, you cannot tell which advert worked. In B2B and production our ad accounts showed about $1.89 per lead, $1.33 in the regions against $2.18 in Tashkent, and that comparison needs a region field. To review how you collect data, [request a free audit](/en/request/).

Before choosing a database, write down who fills it in every day and who checks it.

## Installing and starting

1. Pick a package for your operating system on the official site, or a cloud service.
2. Set a strong administrator password and keep it safe.
3. Create a separate database and user; the app should not connect as superuser.
4. Open outside access only if needed.
5. Set up backups and test a restore.

## Backups

Use `pg_dump` for a logical copy:

```
pg_dump -Fc shop_db > shop_2026-12-26.dump
pg_restore -d shop_test shop_2026-12-26.dump
```

Keep the copy on another server or storage. Until a restore has been tested, assume you have no backup.

## PostgreSQL vs MySQL

| Criterion | PostgreSQL | MySQL |
|---|---|---|
| Complex queries and types | Rich (JSON, PostGIS for maps) | Handy for simpler cases |
| On hosting | Often needs a VPS | Common on cheap plans |
| Licence | PostgreSQL License | GPL and commercial |
| Choose when | Accounting, analytics, growing project | Ready-made CMS sites |

More in [MySQL for business](/en/blog/mysql-for-business/). The choice often depends on your developer's skills and the ready system you use.

## When it is overkill

A list of 100 customers fits in Google Sheets. With a ready CRM the vendor runs the database. Your own database makes sense if you have your own software and a technical person. Code is often written in languages such as [Python](/en/blog/what-is-python/).

## Roles and hosting

Create roles with only the rights needed: read-only for reporting, write for the app, structure changes for the administrator, and remove roles when people leave. A managed cloud PostgreSQL handles part of backups and updates for a monthly fee; your own server may be cheaper, but updates and security are yours.

## Questions and answers

### Is PostgreSQL free?

The software is free; you pay for servers and expertise.

### Are Uzbek letters stored correctly?

With UTF-8 encoding, Latin and Cyrillic text is stored properly.

### Where can I learn?

The official documentation and a test database are a good start.

### Are Postgres and PostgreSQL the same?

Yes, Postgres is the short name.

## Conclusion

PostgreSQL is a dependable free foundation. For an owner what matters most is deciding which fields to collect, limiting rights and testing restores.

## More on this topic

- [What is SQL: commands, query examples and who needs it](/en/blog/what-is-sql/)
- [MySQL for business: what a database is, phpMyAdmin backup](/en/blog/mysql-for-business/)
- [What is a database: types, structure and a shop example](/en/blog/what-is-a-database/)
