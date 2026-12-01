---
title: AI in accounting: what is safe, what is risky and a checklist
description: Where AI helps in accounting and finance: categorising expenses, explaining reports, summaries. Why tax rules and final figures should never be left to it.
date: 2026-12-01
slug: ai-in-accounting
type: article
tags: AI, accounting, finance, reporting, tax
key: ai-buxgalteriyada
rubric: biznes
---

A business owner uploads a bank statement to an AI tool, asks "how was my month?" and gets a polished answer. The problem is that the answer sounds convincing, yet one of the numbers may be wrong or a tax rule may be out of date. AI is genuinely useful in accounting, but only for the right tasks. This article covers what you can hand to AI, what you should not, and what review routine to agree with your accountant.

## The core principle: AI organises, the accountant approves

A language model is not accounting software. It is good at spotting patterns in text and tables, but it can make mistakes in arithmetic and in legal rules: it may confidently state a wrong total or an article number that does not exist. So one rule is enough: **AI output is a draft; the final accounting and tax figure comes from the accountant or the accounting software.**

## Safe tasks and risky tasks

| Task | Risk | Why | Check |
|---|---|---|---|
| Categorising expenses | Low | Pattern matching, result is visible | Spot-check 10–20 rows |
| Explaining a report in plain language | Low | Comments on existing numbers | Numbers match the source |
| Monthly summary and question list | Low | Helps the owner focus | Discuss with the accountant |
| Writing Excel formulas | Medium | A formula can be wrong | Recalculate 3–5 rows by hand |
| Forecasts and scenarios | Medium | Depend on assumptions | Assumptions written down |
| Tax rates, deadlines, exemptions | High | Rules change, AI relies on old knowledge | Official source and accountant only |
| Tax returns, final report figures | High | An error means fines and refiling | Accounting software + accountant sign-off |
| Decision to pay a supplier | High | Money leaves and is hard to recover | People only, two-person approval |

## 5 jobs where AI helps

### 1. Categorising a bank statement

Export the statement to a spreadsheet, keep the counterparty name and payment description, and remove account numbers. Ask AI: "Assign each row a category: rent, salaries, advertising, raw materials, taxes, other. Flag separately any rows you are not confident about." That last sentence matters: if AI flags the doubtful rows itself, you only need to check those.

### 2. Explaining a report

Give AI the [profit and loss statement](/en/blog/profit-and-loss-statement/) your accountant prepared and ask: "Write the 5 main takeaways for the owner and 5 questions for the accountant." The owner learns to read the report and the meeting with the accountant becomes more useful. AI should not produce new numbers — only comment on the existing ones.

### 3. Showing the gap between profit and cash

Many owners do not understand "there is profit but no money". Give AI the P&L together with the [cash flow statement](/en/blog/cash-flow-statement/) and ask where the difference comes from: receivables, stock, loan repayments. This helps you see a [cash gap](/en/blog/cash-gap/) coming.

### 4. Formulas and table structure

AI writes formulas for margin, markup and unit economics quickly. But check every formula with a calculator on at least three rows. Mixing up margin and markup is the most common error; see [margin vs markup](/en/blog/margin-vs-markup/) for details.

### 5. Internal procedures

Expense report procedure, spending approval rules, a month-end close checklist — AI drafts documents like these well. The accountant only needs to edit them.

## Why tax questions should not go to AI

First, tax rules change often. A model is trained on texts up to a certain date and may not know the latest changes. Second, AI may present another country's rule as Uzbekistan's, because there are far more texts online about Russia or Kazakhstan. Third, the tone is equally confident whether the answer is right or wrong — you cannot tell from the text.

Practical rule: check any claim about a rate, deadline or exemption in the current version of the Tax Code ([lex.uz](https://lex.uz/docs/4674893)) or on the State Tax Committee website ([soliq.uz](https://soliq.uz)), and confirm it with your accountant. If you do use AI, ask it to "give the article number as the source" — then open that article and read it yourself.

## Confidentiality: accounting data is the most sensitive

Bank statements, salaries, the supplier list — these are a business's most confidential data. Employee salaries are also personal data. Before giving anything to AI:

- remove account and card numbers, tax IDs and passport details;
- replace staff names with a role or code (Manager-1);
- use a business plan rather than a personal account, and check the setting for using data to train models;
- never give AI the password to your bank, tax portal or accounting software.

What happens to data on different plans is covered in [AI and data privacy](/en/blog/ai-data-privacy/).

## Worked example: analysing a month of expenses

Illustrative example. A café owner wants to categorise the October bank statement — 340 rows. By hand this takes about 3 hours.

The process:

1. Account numbers are removed from the statement (10 minutes).
2. AI assigns categories and flags 28 rows as "not confident".
3. The owner fixes those 28 rows and spot-checks another 20 (30 minutes).
4. The result is reconciled against the totals in the accounting software.

| Category | AI result, soums | Accounting software, soums | Difference |
|---|---|---|---|
| Raw materials | 61,200,000 | 61,200,000 | 0 |
| Salaries | 38,500,000 | 38,500,000 | 0 |
| Rent | 15,000,000 | 15,000,000 | 0 |
| Advertising | 6,800,000 | 5,600,000 | +1,200,000 |
| Other | 9,300,000 | 10,500,000 | −1,200,000 |
| Total | 130,800,000 | 130,800,000 | 0 |

The total matched, but a 1.2 million soum row landed in the wrong category: AI put a supplier payment under "advertising" because the description contained the word "promo". If advertising's share of revenue had been calculated from this figure, the conclusion would have been wrong. That is why you reconcile totals by category, not just the grand total.

Time: about 1 hour instead of 3. But the result is trustworthy only because the review step was done.

## A monthly routine: 4 steps for the owner

If you use AI every month in the same way rather than once, results become easy to compare. An illustrative schedule:

| When | Who | What happens | Time |
|---|---|---|---|
| Days 1–3 | Owner or assistant | Export the statement, remove confidential columns, categorise with AI | 1 hour |
| Days 3–5 | Accountant | Reconcile category totals with the accounting software | 30 minutes |
| Days 5–7 | Owner | AI takeaways and questions on the P&L and cash flow | 20 minutes |
| Days 7–10 | Owner and accountant | Discuss the questions, record decisions | 45 minutes |

Keep the same prompt and the same category list. Each time you find an error, add a new rule to the prompt: for example, "if the counterparty is a supplier, it is raw materials, even if the description says 'promo'". After three or four months the number of doubtful rows drops noticeably, because AI takes your business rules from the prompt instead of guessing.

## A checklist to agree with your accountant

Before bringing AI into accounting, agree the following in writing with your accountant:

| No. | Question | Sample agreement |
|---|---|---|
| 1 | What do we use AI for? | Categorising, summaries, formulas, document drafts |
| 2 | What do we not use it for? | Tax accounting, returns, payment decisions |
| 3 | What data do we remove? | Accounts, cards, tax IDs, names |
| 4 | Which tool and plan? | One business account, no shared password |
| 5 | How do we check? | Category totals against the source, spot-check 20 rows |
| 6 | Who approves? | The accountant; final figures only from the accounting software |
| 7 | What happens when we find an error? | Add a rule to the prompt, recheck next month |

This list applies the principle from [what not to delegate to AI](/en/blog/what-not-to-delegate-to-ai/) to accounting.

## Questions and answers

### Can AI replace an accountant?

No. AI cuts the accountant's manual work — categorising, explaining, drafting. But applying the law, filing reports and responsibility for the figures stay with a person.

### What format is best for the data?

A spreadsheet (CSV or Excel) is better than a PDF: AI sees the columns clearly and makes fewer mistakes. Give each column a clear name.

### Can I ask AI to "check the calculations"?

You can, but AI can make arithmetic errors. Calculate large totals with spreadsheet formulas, and ask AI about logic instead: "which expenses changed sharply from last month, and why might that be?"

### What if a small business has no accountant?

Then use AI only for organising and explaining, and have tax reports confirmed by an outside accountant or an outsourcing service. A tax mistake can cost more than the accountant.

## Conclusion

AI works best in accounting when it drafts and a person approves: categorising, summaries, explanations and formulas. Tax rules, returns and payment decisions go only through official sources and your accountant. Once your finances are in order, the next question is how many leads and sales your ad budget brings. To find out, book a free audit with Level Marketing.

## More on this topic

- [Profit and loss statement: a P&L guide for business owners](/en/blog/profit-and-loss-statement/)
- [Cash flow statement: why profit is not money in the bank](/en/blog/cash-flow-statement/)
- [What not to delegate to AI: 7 costly business mistakes](/en/blog/what-not-to-delegate-to-ai/)
