---
title: Business owner dashboard: 15 metrics on one page
description: A one-page dashboard for the whole business: 15 metrics across finance, sales, marketing, team and customers, how often to update them and where the data comes from.
date: 2026-12-01
slug: business-owner-dashboard
type: article
tags: dashboard, management, business metrics, reporting
key: tadbirkor-dashbordi
rubric: biznes
---

Most owners in Uzbekistan run the business from three places at once: the accountant's spreadsheet, the sales manager's Telegram messages and their own memory. Each source answers a different question, and none of them shows the whole picture. A business owner dashboard is one page that answers a single question every week: is the company healthier than it was last week, and if not, where exactly is the problem? Below is how to build one with 12–15 metrics, what to put in each block and how to keep the numbers honest.

## Why a separate owner dashboard

A [marketing dashboard](/en/blog/marketing-dashboard/) shows how advertising turns into leads and sales. A sales report shows how managers work the pipeline. Both are useful, but they look at one department. The owner needs a different view: money, sales, marketing, people and customers on the same screen, so that a problem in one block can be connected to a cause in another.

A typical situation: revenue grows, but money in the account shrinks. The marketing dashboard looks great, the sales report looks great, and only a page that also shows receivables and cash balance explains that customers are buying on credit and not paying on time. That is the job of an owner dashboard: to show links between blocks, not just numbers inside them.

## Five blocks and 15 metrics

The rule is simple: no more than three metrics per block. If you cannot decide what to drop, you have not yet decided what matters.

| Block | Metric | Frequency | Data source |
|---|---|---|---|
| Finance | Revenue (actual vs plan) | Weekly | Till, bank, accounting |
| Finance | Gross margin, % | Monthly | P&L |
| Finance | Cash balance and weeks of runway | Weekly | Bank, cash book |
| Sales | Number of deals and average check | Weekly | CRM |
| Sales | Lead-to-sale conversion, % | Weekly | CRM |
| Sales | Receivables overdue more than 30 days | Weekly | Accounting, CRM |
| Marketing | Leads and cost per lead | Weekly | Ads Manager, CRM |
| Marketing | Customer acquisition cost (CAC) | Monthly | Ad spend + CRM |
| Marketing | Share of revenue from repeat customers | Monthly | CRM, loyalty base |
| Team | Revenue per employee | Monthly | Payroll + P&L |
| Team | Open positions and staff turnover | Monthly | HR file |
| Team | Overdue tasks of key people | Weekly | Task tracker |
| Customers | Complaints and refunds | Weekly | CRM, call log |
| Customers | Customer satisfaction score (NPS or 1–5) | Monthly | Survey after purchase |
| Customers | Lead response time | Weekly | CRM |

These 15 lines fit any service or retail company with 5–50 people. A production business would add a capacity utilisation line; an online store would add the share of returned orders. Replace, do not add.

### Finance: three numbers that cannot be skipped

Revenue shows the scale, gross margin shows whether the scale makes sense, and the cash balance shows whether you survive next month. Many owners watch only the first one. The full structure of income and costs is covered in [the profit and loss statement](/en/blog/profit-and-loss-statement/), and the movement of money in [the cash flow statement](/en/blog/cash-flow-statement/). On the dashboard you need only the results of those reports.

"Weeks of runway" is the cash balance divided by average weekly fixed costs. Below four weeks it is a red flag even if the P&L shows a profit.

### Sales and marketing: one funnel, not two

Leads, conversion, deals and average check are links of one chain. If revenue fell, the dashboard should show at a glance which link broke: fewer leads, weaker conversion or a lower check. How to calculate acquisition cost correctly is explained in [the CAC article](/en/blog/customer-acquisition-cost-cac/).

### Team and customers: the slow metrics

Turnover and customer satisfaction change slowly, so they are updated monthly. But they often predict next quarter's revenue better than anything else: if experienced staff leave and complaints grow, sales will drop two or three months later.

## Traffic light: plan, actual, colour

Numbers without a target are just numbers. Each line on the dashboard needs three columns: plan, actual and a colour.

- **Green** — actual is at plan or better.
- **Yellow** — deviation up to 10% in the wrong direction.
- **Red** — deviation of more than 10%, or a critical threshold (for example, less than four weeks of cash).

The owner reads only red and yellow lines. If everything is green, the meeting takes five minutes.

## Worked example

Illustrative example: a furniture showroom in Tashkent with 14 employees. The weekly plan is 300 million soums of revenue.

| Metric | Plan | Actual | Colour |
|---|---|---|---|
| Revenue for the week | 300 mln soums | 282 mln soums | Yellow (−6%) |
| Leads | 220 | 241 | Green |
| Cost per lead | 45,000 soums | 41,000 soums | Green |
| Lead-to-sale conversion | 8% | 6.2% | Red |
| Average check | 17 mln soums | 18.8 mln soums | Green |
| Receivables over 30 days | under 60 mln soums | 94 mln soums | Red |
| Cash runway | 6 weeks | 3.5 weeks | Red |

What the owner sees in one minute: marketing is doing its job (more leads, cheaper), but conversion fell from 8% to 6.2%. 241 leads × 6.2% = 15 deals instead of the 18 the plan required. At the same time receivables are growing, and the cash runway has dropped to 3.5 weeks. The decisions are clear: review how managers process leads (call recordings, speed of the first call) and give one person responsibility for collecting overdue payments. No one argues about advertising, because the dashboard shows it is not the problem.

## How to build it without a programmer

You do not need a BI system to start. A good first version is a Google Sheet with two tabs:

1. **Data** — one row per week, one column per metric. Filled in by the people responsible: the accountant enters revenue and cash, the head of sales enters CRM figures, the marketer enters leads and spend.
2. **Dashboard** — formulas that take the last week, compare it with the plan and colour the cells with conditional formatting.

Rules that keep it alive:

- Each metric has one owner and one deadline (for example, Monday by 10:00).
- The definition of each metric is written down once: what counts as a lead, what counts as a deal, revenue with or without returns.
- Numbers are taken from systems (CRM, bank, till), not from memory. If your sales are not yet in a CRM, start there: see [choosing a CRM for a small business](/en/blog/crm-for-small-business/).
- The dashboard is reviewed at a fixed weekly meeting, not "when there is time".

After 3–4 months, when the definitions are stable, you can move it to Looker Studio or another BI tool and connect sources automatically.

## Common mistakes

- **40 metrics instead of 15.** A long dashboard is not read. Everything secondary goes to department reports.
- **Only lagging metrics.** Revenue and profit show the past. Leads, conversion and response time show the future. You need both.
- **No plan.** Without a target column there is no colour, and without a colour there is no decision.
- **Different definitions.** If the marketer counts every message as a lead and the sales manager counts only qualified ones, the conversion rate will be fiction.
- **Dashboard without actions.** Every red line should end with a name and a deadline, otherwise next week it will be red again.

## Questions and answers

### How many metrics should an owner dashboard have?

Between 12 and 15. Fewer than 10 and you miss a whole block (usually team or customers); more than 20 and nobody reads it to the end.

### How often should it be updated?

Fast metrics (revenue, leads, conversion, cash) weekly; slow ones (margin, CAC, turnover, satisfaction) monthly. A daily dashboard makes sense only for retail or restaurants with a large number of checks.

### How is it different from KPIs?

KPIs are targets for specific people or departments, as described in [what is a KPI](/en/blog/what-is-kpi/). The owner dashboard collects the most important of them on one page and adds metrics that no single employee is responsible for, such as cash runway.

### Do I need special software?

No. A shared Google Sheet filled in from CRM, bank and accounting is enough for the first months. Software is worth buying once the metrics and their definitions have stopped changing.

## Conclusion

An owner dashboard is not a pretty report but a habit: one page, 15 numbers, a plan next to each and a weekly half hour to deal with the red lines. It shows where the business is losing money before the losses reach the bank account. If you want to start with the marketing and sales block, Level Marketing will run a free audit of your advertising and lead handling and show which numbers to put on your dashboard first.

## More on this topic

- [Marketing dashboard: a one-page panel for business owners](/en/blog/marketing-dashboard/)
- [Profit and loss statement: a P&L guide for business owners](/en/blog/profit-and-loss-statement/)
- [Sales reports: daily, weekly and monthly templates](/en/blog/sales-reports/)
