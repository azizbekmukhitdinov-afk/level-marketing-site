---
title: Power BI Copilot explained: requirements, price, 3 uses
description: Power BI Copilot explained: December 2026 prices, which licence and capacity you need, language limits, a sales dashboard, ad spend plus CRM report and a minimal data model.
date: 2026-12-12
slug: power-bi-copilot-for-business
type: article
tags: power bi, copilot, dashboard, reporting, ai tools
key: power-bi-copilot-biznes-uchun
rubric: biznes
---

Power BI Copilot is an AI assistant inside Microsoft Power BI: it creates report pages, answers questions about a report, writes short summaries and helps write DAX formulas. The key condition: Copilot works only with paid Fabric capacity (F2 or higher) or Power BI Premium (P1 or higher), and a Pro licence alone is not enough. Prices are as of December 2026.

## What Power BI is and what Copilot adds

Power BI is a Microsoft program that turns figures from Excel, a CRM and other sources into charts and tables. Power BI Desktop for Windows is a free download: you build a report in it, then publish it to the Power BI service (online) to share with colleagues.

Copilot is the AI part of the program. According to Microsoft's documentation (learn.microsoft.com, "Copilot for Power BI overview") it can:

- answer questions about an open report and summarise it through the Copilot pane;
- create and edit a report and add a narrative summary;
- write DAX queries and add descriptions to measures;
- for a model author: find problems in structure and naming (this part is still in preview).

An important change: the documentation announces that standalone Copilot and app-scoped Copilot are being retired; Copilot inside reports is not affected. So this article mainly covers Copilot inside a report.

## Power BI Copilot requirements: which licence and capacity

This is where most people go wrong. The requirements from Microsoft's documentation:

| Requirement | Details |
|---|---|
| Capacity | paid Fabric capacity (F2 or higher) or Power BI Premium (P1 or higher); trial capacities are not supported |
| Licence | Pro or Premium Per User (PPU) alone is not enough, you need organisational capacity |
| Admin setting | "Users can use Copilot and other features powered by Azure OpenAI" must be on (usually on, an admin may turn it off) |
| Region | the capacity must be in a supported region |
| Sovereign clouds | not supported |

One more condition: if your capacity is outside the US or EU data boundary, Copilot is off by default, and a Fabric admin must allow data to be processed for Azure OpenAI in another region. After buying new capacity, Copilot can take up to 24 hours to recognise it.

On language: the documentation says prompts in other languages may occasionally return relevant answers, but multilingual use is not officially supported. So test Uzbek and Russian prompts first; English is more reliable.

We could not confirm that you can buy and pay for Fabric capacity from Uzbekistan and we promise nothing: check your Microsoft account, payment method and region availability before signing anything.

## Power BI pricing: Desktop, Pro, PPU and Fabric (December 2026)

Prices come from Microsoft's Power BI pricing page, which says they may differ by currency and region.

| Option | Price | Copilot |
|---|---|---|
| Power BI Desktop | free | no (capacity needed) |
| Power BI Pro | $14 per user per month, billed yearly | no |
| Premium Per User | $24 per user per month, billed yearly | no |
| Fabric capacity | variable, calculated in Microsoft's calculator | yes (F2 and higher) |

We could not get the exact Fabric capacity price (F2 and others) from the page: the Azure page showed no figure. Work it out in the Azure pricing calculator for your region.

Illustrative 12-month example (without Copilot): a team of 5 takes Pro, which is $14 × 5 × 12 = $840. If you need Copilot, Fabric capacity comes on top, and for a small business that is a noticeable cost. The rule: if you need one or two reports and the team is small, a separate capacity just for Copilot may not pay off; Desktop and ordinary filters are enough.

## The Power BI data model: the minimum without which Copilot errs

Microsoft's documentation recommends preparing the semantic model before using Copilot: on an unprepared model it can misread the data and give a generic or inaccurate result. A minimal structure for a small business:

1. **One fact table.** Each row is one event: a lead, an order or a sale.
2. **A date table.** A list of days (with year, month and week columns) linked to the date column in the fact table.
3. **One or two lookup tables.** For example "Source" (Instagram, Google, referral) and "Manager".
4. **Clear names.** Write "Sales amount, soums" instead of "Amount" and "New leads" instead of "Leads".

An example fact table (illustrative example):

| Date | Source | Manager | Status | Spend, soums | Sales amount, soums |
|---|---|---|---|---|---|
| 2026-12-01 | Instagram | Madina | New lead | 35,000 | 0 |
| 2026-12-02 | Instagram | Madina | Sale | 0 | 4,800,000 |
| 2026-12-02 | Google | Jasur | New lead | 52,000 | 0 |

## From Level Marketing's experience: which numbers go on a dashboard

Level Marketing is a marketing agency in Tashkent, three years old, with 25+ specialists (targeting, SMM, video, analytics). We have managed more than $600,000 of ad budgets in Meta ad accounts. Practical advice on dashboards and reports follows.

1. **Start a dashboard from a question, not from sales.** "How much did we spend, how many leads, what did each cost, was there a call, who became a sale?" As long as this chain is unbroken, the report works.
2. **Join ads and CRM in one table.** If the lead count in the ad account and in the CRM differ, you will find it first. The AI assistant in our own CRM checks the quality of sales calls and reminds the team about leads with no call; your model should also have a "lead without a call" column.
3. **Read cost per lead by niche.** Average cost per lead across our ad accounts (lead-form ads, not sales): medicine $0.49, education $1.59, furniture and interior $4.39. On a dashboard "average cost per lead" should not be a single number: split by niche and region (education in Tashkent $1.27, in the regions $2.13).
4. **Present the monthly report in person.** We present the monthly report in the client's office. A dashboard does not replace the report: you still need to explain the decision behind the figure.

For the list of figures in an ad report, see [what an advertising report should include](/en/blog/what-an-ad-report-should-include/). We will look at what your dashboard is missing during a free audit: [leave a request](/en/request/).

## 3 business uses for Power BI Copilot

### 1. A sales dashboard from a 1C or Excel export

Export the sales list from your system to Excel, open the file in Power BI Desktop and align the column names with the model above. First page: sales amount by month, average cheque, top 10 products, a cut by salesperson. If you have Copilot, start with a "create a report page" prompt and fix the result by hand. For which metrics to include, see [business owner dashboard: 15 metrics](/en/blog/business-owner-dashboard/).

### 2. A report: ad spend and CRM leads

Take the daily spend and leads export from your Meta and Google accounts and lead statuses from the CRM, and link them by date and source. The result: spend, leads, cost per lead and the share that became sales on one screen. For conversion formulas, see [what is a lead](/en/blog/what-is-a-lead/).

### 3. Asking questions in natural language

In the report pane you can ask (English is more reliable): "Which source brought the most sales in November, and what was the cost per lead?". Copilot takes the answer from the report model; if the question is unrelated to the model it answers from general knowledge, so check the figure against the model. The same question on the same model and data within 24 hours returns from the cache.

## Power BI Copilot best practices: 6 rules

- State the period, the metric and the cut in the prompt ("number of leads by source in November"). A prompt can be up to 10,000 characters, but a short precise one works better.
- Clear the chat when you change topic.
- Give tables and columns clear names.
- Confirm an important figure from the measure's formula, not from Copilot's answer.
- Before adding confidential data (salaries, contracts) to the model, decide who will see it.
- Read Microsoft's page "Privacy, security, and responsible use for Copilot in Power BI".

## When Looker Studio or Excel is enough

| Situation | Recommendation |
|---|---|
| Ad report, 1–2 sources, team of 1–3 | [Looker Studio](/en/blog/looker-studio-report-template/) is free and fast |
| A one-off sales analysis | Excel and [Copilot in Excel](/en/blog/copilot-in-excel-for-business/) |
| Many sources, large volumes, role-based access | Power BI |
| Natural-language questions (Copilot) | Power BI + paid capacity |

For the general idea, see [marketing dashboard: a one-page panel for business owners](/en/blog/marketing-dashboard/).

## Questions and answers

### Is Power BI Copilot free?

No. Power BI Desktop is free, but Copilot needs paid Fabric capacity (F2 or higher) or Premium (P1 or higher). A Pro or PPU licence alone is not enough.

### Which languages does Power BI Copilot work in?

Microsoft's documentation says multilingual use is not officially supported, though prompts in other languages sometimes work. Test Uzbek and Russian prompts first; for a reliable result write in English.

### Where can I see a Power BI Copilot demo?

The official Microsoft Learn page has scenarios and screenshots. To try it on your own data you need paid capacity: trial capacities are not supported for Copilot.

### What is the Power BI Copilot agent?

The documentation mentions the "report agent" (the Copilot pane on the right of a report) and the "Power BI agent" (full-screen, in preview). These names change, so check the current state in Microsoft's documentation.

## Conclusion

Power BI Copilot pays off for teams with a good data model and paid capacity; a small business often gets by with Looker Studio or Excel. Put the model in order first (a fact table and a date table) and only then think about Copilot. For an outside view of your reports and dashboard, use Level Marketing's free audit.

## More on this topic

- [Marketing dashboard: a one-page panel for business owners](/en/blog/marketing-dashboard/)
- [Copilot in Excel: which plan, languages and 3 business tasks](/en/blog/copilot-in-excel-for-business/)
- [Looker Studio report for business owners: step-by-step build](/en/blog/looker-studio-report-template/)
