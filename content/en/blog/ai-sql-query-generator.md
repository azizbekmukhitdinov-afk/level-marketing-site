---
title: AI SQL query generator: 8 prompts and how to check errors
description: AI for SQL queries for non-programmers: turn a table description into a query, 8 prompts, a sample schema, JOIN errors, read-only access and no customer data.
date: 2026-12-12
slug: ai-sql-query-generator
type: article
tags: AI SQL generator, SQL queries, CRM report, prompts, database
key: sql-sorovlar-uchun-neyroset
rubric: biznes
---

An AI SQL query generator is a chat assistant that writes a SELECT query from a description of your tables and your question, and explains an existing query. An owner or marketer with no programming background can pull leads by source, repeat purchases and manager conversion. Send the AI only the table structure, never customer data, and run the query with read-only rights.

## What AI can do for SQL queries

People who search "AI to write SQL queries" usually mean: "I want a number out of my CRM database without waiting for a developer". That is possible, in the right order.

| Step | Tool type | What a human checks |
|---|---|---|
| Phrasing the question ("what are we counting?") | you | "lead" and "sale" defined the same way |
| Describing the tables | you (names, columns, relations) | no confidential data in the description |
| SQL draft | chat assistant | the columns and tables really exist |
| Explanation | chat assistant | the logic matches your question |
| Running | SQL client or reporting tool, read-only rights | the number makes sense |
| Checking | by hand, on a small sample | duplicates and empty values |

For spreadsheets and Excel, see [AI for data analysis: cleaning, pivots and checking the maths](/en/blog/ai-for-data-analysis/) and [Excel prompts: 22 ready-made prompts and a formula check](/en/blog/excel-prompts/).

## How to describe your database to AI: a sample schema

The AI cannot see your tables. It invents column names, which is the most common error. So give the schema at the start of every conversation. A sample schema (use the names from your own database):

```
leads(id, created_at, source, campaign, manager_id, status)
managers(id, name)
orders(id, lead_id, amount, created_at)
```

Here `source` is the channel (Instagram, Telegram, website), `status` is the lead status, `amount` is the order value in soums. You do not need columns with names, phones or addresses: to write a query, the AI needs the column names, not the values.

To keep statuses and definitions consistent, use [CRM lead statuses: definitions, entry and exit rules](/en/blog/crm-lead-statuses/).

## 8 copyable prompts: AI for SQL queries

**1. Role and schema.**

> You are an SQL assistant. I am not a programmer. Here is my database structure: [the 3 lines above]. Use only these tables and columns; do not invent new names. If my question needs data that is not there, say which column is missing. Write SELECT only, never INSERT/UPDATE/DELETE.

**2. Leads by source.**

> Count leads for the current month by source. Result: source, count, share in percent. Sort by count descending. Explain which date filter you used.

**3. Manager conversion.**

> For each manager: how many leads they received, how many reached the status "sale", conversion in percent. Division by zero must not cause an error.

**4. Repeat purchases.**

> List the leads with 2 or more orders: lead id, number of orders, total amount. Tell me what you did to avoid counting orders twice.

**5. Explaining an existing query.**

> Here is a query: [code]. Explain it in plain language in 5 sentences: what it counts, which tables it joins, which period, which rows it drops. Then name 3 possible errors.

**6. Finding a bug.**

> This query shows twice as many leads as I expected: [code]. Could the cause be a JOIN or duplicates? Give a corrected version and say what changed.

**7. Safety check.**

> Does the query above contain anything that changes the database or loads it heavily? If so, give a safe version with LIMIT or a date filter.

**8. Reading the result.**

> Here is the query result (no customer data, only totals): [table]. Write a conclusion for the owner in 5 sentences and say which numbers not to trust (small sample, date boundaries).

## Query examples and typical errors

A query for prompt 2 and the schema may look like this (illustrative example; replace the names with yours):

```sql
SELECT source,
       COUNT(*) AS leads,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS share_pct
FROM leads
WHERE created_at >= DATE '2026-11-01'
  AND created_at <  DATE '2026-12-01'
GROUP BY source
ORDER BY leads DESC;
```

Syntax differs slightly by database type (PostgreSQL, MySQL and others): tell the AI which database you use.

The most common error is duplicate rows after joining orders to leads. Illustrative example: 1,200 leads, 150 of which have 2 orders each. A plain `JOIN` with `COUNT(*)` gives 1,350, which is 150 too many. The right way: `COUNT(DISTINCT leads.id)`.

| Error | Sign | Fix |
|---|---|---|
| Duplicates after JOIN | more leads than reality | `COUNT(DISTINCT id)` |
| Invented column | the query returns an error | pass the schema again |
| Wrong period | the last day is missing | `>= start` and `< start of the next day` |
| Empty values (NULL) | totals lower than expected | `COALESCE` or check separately |
| Wrong definition | the wrong status counts as a "sale" | give the list of statuses |

## From Level Marketing's experience: CRM numbers and reporting rules

A report whose number does not reach sales stays a story about advertising. Level Marketing is a marketing agency in Tashkent: 3 years old, more than 25 specialists (targeting, SMM, video, analytics), more than 200 projects and over $700,000 of ad budgets managed in Meta accounts. These are our rules for working with reports from a database.

First rule: ad numbers and sales are different things. Our average lead costs are figures from Meta lead-form ads, not sales. So in SQL count "lead" and "sale" as separate statuses and read them side by side: leads by source and how many of them reached a sale.

Second: compare the figure with the plan. One of the six steps in our process is strategy, which means plan versus actual. Let the SQL result look like that too: "plan 300 leads a month, actual 240", not a lone figure. We present the report to the client in person in their office once a month, so numbers must not change from yesterday to today: fix the period boundaries.

Third: link leads and calls. The AI assistant in our CRM checks call quality and reminds the team about leads with no call. You can pull the same list with a query: "leads from the last 24 hours with no call"; our rule is to reply to a lead within 30 minutes.

| Question | What to count in SQL |
|---|---|
| Which source works? | leads and sales by source, separately |
| Is a manager stalling? | lead to sale conversion by manager |
| Who got no reply? | leads with no call for over 30 minutes |

If you want to look together at how your leads and sales are counted by source, [request a free audit](/en/request/).

## SQL for business: what owners and marketers ask

**Leads by source.** Which channel (Instagram, Telegram, website) brings leads. Use: reallocating budget. Report structure: [CRM marketing reports: 6 reports and the fields they need](/en/blog/crm-marketing-reports/).

**Repeat purchases.** How many days until a customer's second order. Use: choosing the moment for a reminder and a discount.

**Manager conversion.** The lead to sale share. Formula and definitions: [What is conversion rate? How to calculate and improve it](/en/blog/what-is-conversion-rate/). What a lead is: [What is a lead? Enquiries, qualified leads and lead generation](/en/blog/what-is-a-lead/).

When working with numbers, do not take the AI's word, check: recount the result by hand on a small sample (say, 10 leads). If there is a difference, the query is wrong. The AI states a wrong answer just as confidently; the defence is described in [AI hallucinations: why AI invents facts and how to check them](/en/blog/ai-hallucinations/).

## Improving a query step by step

Do not ask for everything at once. This order works: first a simple query on one table, then the period, then the second table, then grouping. After each step compare the total with a number you already know from a CRM report or a manual count. If the lead count jumps after adding a JOIN, duplicates appeared, and that is the step to examine. This is easier than hunting for a bug in a 40-line query the AI gave you in one go.

One more rule: ask the AI to use clear aliases and short comments in the query. A month later you or a colleague will open the file and understand what is counted and for which period.

## Safety: read-only and no customer data

1. **Read-only.** Give the account that runs the query SELECT rights only. Then a faulty AI query cannot change or delete data.
2. **Test on a copy first.** Connect to a reporting copy or a test database, not the live one.
3. **Do not send customer data.** Names, phones, amounts and conversation text must not reach the chat. Table structure (names) is enough for the AI. Rules: [AI and data privacy: what never to paste and which plan to use](/en/blog/ai-data-privacy/).
4. **Clean the result before sending.** If you send a result in prompt 8, keep only totals: "Instagram: 410 leads", "Telegram: 290 leads".
5. **Passwords and keys.** Never write a database password, API key or connection string to an AI.

## When to hire a specialist

You need a developer or data analyst when you must write to the database (update, delete), queries are slow on big tables, several databases must be combined, a report must be sent automatically, or customers' personal data is involved. For an ordinary report the AI is enough, but do not give it the right to change the database. Boundaries of tasks: [What not to delegate to AI: 7 costly business mistakes](/en/blog/what-not-to-delegate-to-ai/).

## Questions and answers

### Can a non-programmer write SQL?

Simple report queries, yes: give a description of the tables and the AI will write a SELECT. But you must learn to check the result on a small sample, otherwise you will decide on a wrong number.

### Which AI is best for SQL queries?

There is no single best: a clear answer, remembering the schema and explaining errors matter. Give one prompt to 2–3 assistants and check the results on the same sample. Check plans and limits on the official site.

### Can I send customer data from my database to an AI?

No. Send only table and column names. Names, phones and order details must not go into the chat.

### Can an AI query break my database?

If the account has write rights, yes. So give read-only rights and test on a copy first.

## Conclusion

AI writes and explains SQL fast, but it may invent column names and create duplicates in JOINs. The rules are simple: give the schema, read-only rights, no customer data, check the result by hand. To review together how your report numbers connect with sales, [request a free Level Marketing audit](/en/request/).

## More on this topic

- [AI for data analysis: cleaning, pivots and checking the maths](/en/blog/ai-for-data-analysis/)
- [AI and data privacy: what never to paste and which plan to use](/en/blog/ai-data-privacy/)
- [CRM marketing reports: 6 reports and the fields they need](/en/blog/crm-marketing-reports/)
