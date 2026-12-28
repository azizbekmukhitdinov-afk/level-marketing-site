---
title: AI for 1C: explaining errors, queries and code drafts
description: AI for 1C: what a chat assistant can do (explain errors, draft queries and code, write instructions) and cannot. 8 prompts for accountants and developers, plus a check table.
date: 2026-12-12
slug: ai-for-1c
type: article
tags: AI, 1C, accountant, 1C developer, prompts
key: 1c-uchun-neyroset
rubric: biznes
---

AI for 1C means a chat assistant that explains an error message, drafts queries and code, writes formulas and prepares instructions for staff. It cannot see your database or know your configuration, so every answer must be tested on a test database. Never paste your client base or access keys into a chat.

## Best AI for 1C: the tool types

There is no single answer to "best AI for 1C": products and plans change every month. A better question is which *type* of tool fits which task.

| Tool type | Good for | Limit |
|---|---|---|
| General chat assistant | Explaining errors, drafting queries and formulas, instruction text | Cannot see your database, guesses metadata names |
| Dedicated assistant for 1C developers | Working with code, searching inside a project | Needs a developer environment and an access key; terms change |
| AI inside spreadsheets | Analysing a report exported from 1C | Works only on the exported copy |
| Automation (integrations) | Moving text or a document into 1C | Needs a developer and data-security control |

The 1C company itself has an assistant for developers, 1C:Napernik. According to the official page [code.1c.ai](https://code.1c.ai), as of December 2026 it is built into 1C:EDT (version 2025.1 or later), explains and edits code, and in agent mode works across a whole project. It needs a 1C:ITS account and an access key; the page says it is free until 1 February 2027 and names no terms after that. Whether it works from Uzbekistan and on what terms, check on the official page or with your 1C partner; we promise nothing.

For the general rules of wording, see [How to write prompts: role, context, task and format](/en/blog/how-to-write-prompts/). What 1C is and which configurations exist for Uzbekistan is covered in [1C in Uzbekistan: what it is, configurations, cloud and CRM link](/en/blog/1c-for-business/).

## What AI can do inside 1C work

AI works with text, so it takes over only the 1C tasks that can be turned into text.

- **Explain an error message.** "Field not filled", "no rights", "document not posted": in plain words, with a checklist.
- **Draft a query in the 1C query language.** The structure (SELECT, GROUP BY, parameters) is usually right.
- **Draft code.** A small procedure, string handling, date arithmetic.
- **Write an instruction for staff.** The steps for "how to register a goods return".
- **Formulas and report analysis** in a spreadsheet after export.

## What AI cannot do

First, it does not know your database. It cannot see register, document or attribute names: even a standard configuration may have been modified. It will confidently write a name that does not exist. More on this behaviour: [AI hallucinations: why AI invents facts and how to check them](/en/blog/ai-hallucinations/).

Second, tax and accounting rules. It may quote an outdated rate, deadline or report form. You check that part on the official tax authority page; what is safe and what is risky is listed in [AI in accounting: what is safe, what is risky and a checklist](/en/blog/ai-in-accounting/).

Third, responsibility. If a document is posted wrongly, you answer for it, not the AI.

## AI for 1C programming: developer prompts

Replace the brackets with your data. If you have no real names, tell the AI: "do not invent names, write <...> instead".

**1. Query draft.** "You are an experienced 1C query-language developer. Task: [sales amount per item for a period]. I do not know the register name, so write <RegisterName>, parameters &StartDate and &EndDate. Give only the query and a 3-line comment."

The skeleton looks like this (illustrative example; names in your configuration differ):

```
SELECT
    Sales.Item AS Item,
    SUM(Sales.Amount) AS Amount
FROM
    <RegisterName> AS Sales
WHERE
    Sales.Period BETWEEN &StartDate AND &EndDate
GROUP BY
    Sales.Item
ORDER BY
    Amount DESC
```

**2. Finding an error.** "Here is the query and the console error: [text]. Name the cause, give the corrected version and list separately what you changed."

**3. Explaining code.** "Here is a procedure: [code]. Explain each line in plain words and point out risky places (a query inside a loop, locks)."

**4. Speeding up.** "This query runs for 40 seconds. Name 5 likely causes and how to check each." This is a list of hypotheses, not a diagnosis: you do the checking.

## AI for working in 1C: accountant prompts

**5. Explaining an error.** "Posting a document in 1C gave this message: [text without numbers]. Write a 5-step checklist for an accountant: what to open and what to look at."

**6. Staff instruction.** "Write an instruction for a new employee: [how to register a return from a customer]. 7 steps, each with the document name and what to click. Interface: [cloud version]. Mark anything you are unsure of as 'verify'."

**7. Formula.** "In a table exported from 1C: column A is the date, B the client, C the amount. Write a formula for monthly totals per client and the change against the previous month." More examples: [AI for Excel and Google Sheets: formulas, cleaning, pivots](/en/blog/ai-for-spreadsheets/).

**8. Report reconciliation.** "Below are two tables: sales from 1C and ad leads (no names, only date and count). Compare them by week and show where the gap is largest."

## Step → tool type → what a human checks

| Step | Tool type | What a human checks |
|---|---|---|
| Understand the error text | Chat assistant | Whether the suggested step exists in your configuration |
| Query draft | Chat assistant | Register and field names; compare the total with a normal report |
| Code draft | Chat assistant or developer assistant | Run on a test database, transactions and locks |
| Instruction | Chat assistant | Every step with a screenshot |
| Tax or accounting rule | Do not trust AI | Official source, chief accountant |
| Ads versus 1C reconciliation | Spreadsheet assistant | Same period and currency |

## Worked example: time spent on instructions and queries

Illustrative example, numbers are made up. A trading company has 4 accountants and 1 developer who configures 1C. Each month brings 6 recurring errors and 3 requests for new reports.

- Explaining an error and writing the instruction: it used to take 40 minutes each, 6 of them = 4 hours. AI draft plus checking: 15 minutes each, 1.5 hours in total.
- A new report: it used to take 90 minutes each, 3 of them = 4.5 hours. Draft plus check on a test database: 50 minutes each, 2.5 hours in total.

Total: 8.5 hours became 4, a saving of 4.5 hours a month. At 40,000 soums an hour that is 180,000 soums a month. A small sum; the real benefit is elsewhere: an instruction is written once and a newcomer reads it without questions. The main risk is here too: one wrong instruction spreads to everybody, so it is first walked through step by step with screenshots.

## From Level Marketing's experience: 1C numbers next to the ad report

Level Marketing is a marketing agency in Tashkent with 25+ specialists (targeting, SMM, video, analytics), more than 200 projects and over $700,000 of ad budgets managed in Meta accounts. Below is how to put 1C sales next to ad numbers.

Across our ad accounts (lead-form ads, all periods to November 2026), B2B and production leads cost $1.89 on average ($1.33 in the regions, $2.18 in Tashkent). That is an ad number, not sales. Sales sit in your 1C database. The rule that follows: until a lead is linked to a contract and a payment in 1C, the cost per lead says nothing about profit.

One more B2B observation: a call button often works better than a form. So the result of each call has to be recorded too: who, when, what was agreed. The AI assistant in our CRM checks the quality of sales calls and reminds the team about leads with no call; it closes the gap between ads and sales but does not replace accounting in 1C.

For staff instructions the rule is this: never run an AI draft for the first time on the live database. We reply to a lead within 30 minutes and present the report to the client in person at their office; the same discipline fits a 1C instruction: every step has an owner and a deadline.

Our public B2B case: [TEH case: a power tools wholesaler went online, 18,661 enquiries at $0.51](/en/blog/case-teh-power-tools/). If you want ads and sales in one table, [leave a request for a free audit](/en/request/).

## Safety: what never goes from 1C into an AI chat

- **Client base, phone numbers, tax IDs, bank details.** Do not paste them. Before uploading a report, delete the columns or replace clients with "Client-1, Client-2".
- **Keys, passwords, API tokens, ITS key.** Never type them in a chat. If you pasted one by mistake, replace the key at once.
- **Configuration code.** If it holds trade secrets, give fragments with renamed objects.
- **Plan.** Check the business plan terms and the training-on-your-data settings on the official page; details in [AI and data privacy: what never to paste and which plan to use](/en/blog/ai-data-privacy/).
- **Staff rules** should be written: [A company AI policy: a one-page template and rules](/en/blog/company-ai-policy/).

## When you need a 1C specialist

- Posting transactions, locks, exchange setup (CRM, bank, online cash register).
- Configuration updates and modified (non-standard) parts.
- A report goes to the tax authority and the numbers do not match.
- User rights and roles in the database.

On the profession's future, see [Will AI replace programmers? What stays and what changes](/en/blog/will-ai-replace-programmers/): drafting gets faster, responsibility stays.

## Questions and answers

### Which AI is best for 1C?

There is no single best one; it depends on the task. A general chat assistant is enough for explaining errors and writing instructions, while code work suits a tool connected to the developer environment. Terms change fast, so check prices and limits on the official page.

### Can AI create a document in 1C?

Usually not: it is not connected to your database. It gives a draft of text or code, and the document is created by you or by a configured integration. The result still needs checking.

### Can I trust a query written by AI?

The structure is usually right, but names and logic may be wrong. Run it on a test database and compare the total with an ordinary report.

### Can an accountant upload 1C data to ChatGPT?

Personal and commercial data should not be uploaded. If you must, give a table without names and details and follow your company's rules.

## Conclusion

AI saves time in 1C, but it does not know your database and does not take responsibility. Use it for explaining errors, drafts and instructions, and check every result on a test database. If you need to line up ad numbers with 1C sales, Level Marketing will run a free audit.

## More on this topic

- [1C in Uzbekistan: what it is, configurations, cloud and CRM link](/en/blog/1c-for-business/)
- [AI in accounting: what is safe, what is risky and a checklist](/en/blog/ai-in-accounting/)
- [AI SQL query generator: 8 prompts and how to check errors](/en/blog/ai-sql-query-generator/)
