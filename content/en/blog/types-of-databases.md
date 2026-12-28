---
title: Types of databases: 6 models and how a business chooses
description: Types of databases explained: relational, document, key-value, columnar, graph and vector, with examples, a comparison table and advice for small firms.
date: 2026-12-26
slug: types-of-databases
type: article
tags: databases, SQL, NoSQL, business
key: malumotlar-bazasi-turlari
rubric: biznes
cohort: biz2
---

Types of databases are defined by how they organise data: relational, document, key-value, columnar, graph and vector. For a small company's customers, orders and payments a relational database is almost always enough. The other types are added when a specific job appears that tables handle badly.

## Types of databases: comparison table

| Type | Data shape | Fits when | Example job | Known systems |
|---|---|---|---|---|
| Relational | linked tables | clear structure, calculations | orders and payments | PostgreSQL, MySQL |
| Document | flexible documents | fields differ | product catalogue | MongoDB |
| Key-value | key and value | very fast reads | cart, session | Redis |
| Columnar | stored by column | large reports | ad statistics | ClickHouse |
| Graph | nodes and links | relationships matter | recommendations | Neo4j |
| Vector | text or image vectors | search by meaning | AI assistant knowledge base | pgvector, Qdrant |

## Relational databases

A relational database keeps data in tables of rows and columns joined by keys. A customer ID is reused in the orders table, so the phone number is not typed again. Queries are written in SQL. Structure and keys are explained in [What is a database: types, structure and a shop example](/en/blog/what-is-a-database/).

## NoSQL: document, key-value, columnar and graph

NoSQL is not one technology but a label for non-table models. In a document database each record can have its own fields: memory size for a phone, size for a dress. A key-value store returns an answer for a key almost instantly. A columnar database sums a few columns across millions of rows. A graph database suits questions such as who referred whom.

## Vector databases

A vector database stores text or images as lists of numbers and finds entries with similar meaning. A customer asks "can you bring it over?" and the passage about delivery terms is found. Anyone building an AI assistant needs it: [What is a vector database: how it works, with example](/en/blog/what-is-a-vector-database/).

## From Level Marketing's experience: order beats database type

Level Marketing is a three-year-old marketing agency in Tashkent; more than 200 projects have passed through our ad accounts. The average cost of a Meta lead-form lead in our accounts is about $1.59 in education and $1.89 in B2B and manufacturing. Every lead is a new row, and a lost row is lost ad money.

In our own CRM an AI assistant reminds the team about leads that were never called. The practical advice: before choosing a database type, make three fields mandatory on every record: source, owner and status. Without them even a powerful system cannot say whose customer this is or where they came from.

We can review how your enquiries are stored in a [free audit](/en/request/).

## Where to keep it: deployment types

| Option | Who runs it | Advantage | Watch out for |
|---|---|---|---|
| Local computer | you | works offline | a breakdown means loss |
| Own server | developer or admin | full control | upkeep cost |
| Cloud service | provider | easy backups and scaling | monthly fee, hosting country |

If you process personal data, check Uzbekistan's [Law on Personal Data](https://lex.uz/docs/4396428) with a lawyer, including rules on where it is stored.

## Which one to choose

Ask how uniform the data is, whether calculation accuracy matters, how much there is and who will maintain it.

| Situation | Start with |
|---|---|
| 1–2 people, a few orders a day | a spreadsheet with disciplined columns |
| Sales team and calls | a ready CRM (relational inside) |
| Online store or app | PostgreSQL or MySQL |
| AI search over documents | relational database plus a vector extension |

For a spreadsheet start, see [Customer database sheet template: columns and status](/en/blog/customer-database-sheet-template/).

## Common mistakes

Choosing NoSQL for fashion and then struggling to link orders with payments; never testing a restore from backup; giving every employee full rights. Do a trial restore monthly and close a leaver's access the same day.

## Example: several databases in one learning centre

Take an illustrative learning centre with students, groups, payments, course descriptions and frequent questions.

| Data | Suitable type | Reason |
|---|---|---|
| Students, groups, payments | relational | sums and links must agree |
| Course descriptions | document or relational | fields vary by course |
| Login session | key-value | fast and temporary |
| AI search over questions | vector | people phrase things differently |

In practice one relational database is enough at first. Add a second type only for a problem it solves, since each new system needs backups, passwords and care. If a developer builds it, write down who owns the data, how often backups run, what export format you get and how access is handed over.

## Questions and answers

### Is Excel a database?

Not strictly. It is a spreadsheet with limited multi-user work, integrity rules and permissions.

### What is the difference between SQL and NoSQL?

SQL databases rely on strict tables and relations. NoSQL models serve flexible structures or special workloads.

### Can one project use two databases?

Yes, for instance core data in a relational database and a fast cache in a key-value store.

### Which database does a CRM need?

With a ready CRM you need not decide. What matters is that you can export the data.

## In short

There are many types, yet most companies are fine with one tidy relational database or a ready CRM. Add specialised types for a specific need. To find where leads get lost, [request an audit](/en/request/).

## More on this topic

- [What is a database: types, structure and a shop example](/en/blog/what-is-a-database/)
- [What is a vector database: how it works, with example](/en/blog/what-is-a-vector-database/)
- [Customer database sheet template: columns and status](/en/blog/customer-database-sheet-template/)
