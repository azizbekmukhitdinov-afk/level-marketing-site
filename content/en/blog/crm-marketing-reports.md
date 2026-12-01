---
title: CRM marketing reports: 6 reports and the fields they need
description: The 6 CRM reports marketing needs: leads by source, lead-to-sale rate, lost reasons, speed of first contact, deal value by source and revenue cohorts.
date: 2026-12-01
slug: crm-marketing-reports
type: article
tags: CRM, reporting, sales, marketing analytics, leads
key: crm-marketing-hisobotlari
rubric: sotuv
---

An ad account only sees the customer's path up to the moment they leave a lead. What happens next, who called, why the client said no, how much they paid, lives only in the CRM. If marketing never gets reports from the CRM, ads are judged by cheap leads and money flows into channels that do not sell. This article covers the 6 CRM reports marketing needs, the fields each one requires, and the decision each report should drive.

## Fields first: every report starts with them

You can build a report in a CRM in a few clicks, but if the fields are empty the report will be blank or misleading. Every lead should carry these fields.

| Field | Type | Filled by | Used in report |
|---|---|---|---|
| Lead date and time | Date-time | Automatic | All |
| Source (channel) | Dropdown | Automatic or sales rep | 1, 2, 5, 6 |
| Campaign | Text or UTM | Automatic | 1, 2, 5 |
| Assigned sales rep | User | Auto-assignment | 2, 4 |
| First contact time | Date-time | Automatic (call or message) | 4 |
| Status | Dropdown | Sales rep | 2, 3 |
| Lost reason | Dropdown, required | Sales rep | 3 |
| Deal value | Number | Sales rep | 5, 6 |
| Payment date | Date | Sales rep or accountant | 6 |
| Customer ID | Automatic | CRM | 6 |

Two rules decide everything. First: source and lost reason are dropdowns, not free text. Three spellings, "Insta", "instagram" and "IG", split one report into three rows. Second: moving a lead to "Lost" requires a lost reason. Clear status definitions are in [CRM lead statuses](/en/blog/crm-lead-statuses/), and recording the source automatically depends on [UTM tags](/en/blog/utm-tags/).

## Report 1. Leads by source

**Question:** how many leads did each channel bring, and does that match the ad account?

Table: source, campaign, number of leads, change versus last month, leads in the ad account, gap in percent. Remove duplicates first: if one client applied twice, that is one lead. More on this in [duplicate leads in your CRM](/en/blog/duplicate-leads-in-crm/).

**Decision:** if the gap between the ad account and the CRM is above 10%, check the integration before you discuss budget.

## Report 2. Lead-to-sale rate by source

**Question:** which channel's leads actually buy?

Table: source, leads, qualified leads, meetings or consultations, sales, lead → sale %. This is the most important report for marketing, because it exposes leads that are cheap but empty.

**Decision:** in a channel converting at half the average, change the audience and the lead form questions first; if that does not help, cut the budget.

## Report 3. Lost reasons

**Question:** why do leads not turn into sales, and is that a marketing problem or a sales problem?

Table: lost reason × source, shares in percent. It helps to split reasons into two groups:

- **marketing side:** "not a fit", "price higher than expected", "different city", "misunderstood the service";
- **sales side:** "did not answer", "no follow-up call", "chose a competitor", "will think about it".

**Decision:** if "price higher than expected" exceeds 30% in one channel, show a price range in the ad itself: you will get fewer leads, but better ones. If "did not answer" dominates, the problem is not the ad but the calling routine.

## Report 4. Speed of first contact

**Question:** how long after a lead arrives do we reach the client?

Table: source, sales rep, working hours or after hours, median in minutes, share of leads answered within 30 minutes. Use the median, not the average: one lead that arrives at night will stretch the average to hours.

**Decision:** put speed and conversion side by side. Leads handled quickly usually convert better; check it on your own data. At Level Marketing our standard is to reply to a lead within 30 minutes. More in [lead response time](/en/blog/lead-response-time/), and the breakdown by rep is in [sales rep conversion](/en/blog/sales-rep-conversion/).

## Report 5. Deal value by source

**Question:** which channel brings the bigger ticket?

Table: source, sales, average deal, median deal, total revenue. Two channels can convert at the same rate while clients from one of them pay twice as much. So judge a channel by revenue, not only by number of sales.

**Decision:** set the maximum allowed CAC per channel from that channel's average deal: a channel with bigger deals can afford more expensive leads.

## Report 6. Revenue cohorts

**Question:** how much do customers acquired in one month bring in over the following months?

A cohort is the group of customers who first paid in the same month. Rows are first-payment month and source, columns are month 1, 2, 3 and so on, and cells show that group's revenue. This report matters for repeat-purchase businesses: clinics, training centres, wholesale suppliers, cafes.

**Decision:** a channel with a small first ticket but strong repeat purchases looks "expensive" in a first-month report. The cohort view keeps you from switching it off by mistake.

## Illustrative example: what the monthly report shows

The figures below are an illustrative example. A training centre with 600 leads a month and an average course price of 2.4 million soums.

| Source | Leads | Sales | Lead → sale | Average deal, m soums | Revenue, m soums | Reply, median |
|---|---|---|---|---|---|---|
| Instagram lead form | 340 | 17 | 5.0% | 2.2 | 37.4 | 42 min |
| Website (Google) | 160 | 19 | 11.9% | 2.6 | 49.4 | 18 min |
| Telegram bot | 100 | 9 | 9.0% | 2.5 | 22.5 | 25 min |
| Total | 600 | 45 | 7.5% | 2.4 | 109.3 | 30 min |

Instagram brings the most leads but has the lowest conversion and the slowest reply. Report 3 shows that 35% of Instagram leads are marked "did not answer". So the first step is not to cut the budget but to bring the reply time on the lead form down to 20 minutes. If conversion rises even to 7%, the same 340 leads produce about 24 sales instead of 17, roughly 15 million soums of extra revenue without adding a single soum to ad spend.

## How to run the reports

| Report | Frequency | Who reviews | Main decision |
|---|---|---|---|
| 1. Leads by source | Weekly | Marketer | Integration and budget pace |
| 2. Lead → sale | Weekly | Marketer + head of sales | Channel quality |
| 3. Lost reasons | Monthly | Head of sales | Ad message and script |
| 4. Response speed | Daily | Head of sales | Shifts and lead routing |
| 5. Deal value | Monthly | Owner | Maximum CAC |
| 6. Cohorts | Quarterly | Owner | Long-term value of channels |

If these reports are hard to build inside your CRM, export the data to Google Sheets and connect it to ad spend in a [Looker Studio report](/en/blog/looker-studio-report-template/). Then CAC and ROMI show up in one place, which is the foundation of [end-to-end analytics](/en/blog/end-to-end-analytics/).

## Common mistakes

- The status is set to "Won" but the amount is never entered, so reports 5 and 6 are empty.
- The source is not recorded for phone calls, so phone leads end up in an "unknown" row.
- Test leads and staff leads are never deleted.
- The report is built by sale date while ads are judged by lead date, so periods get mixed.
- "Other" takes 40% of lost reasons, which means the list was designed badly.

## A 30-minute weekly review

A report nobody reads is worthless. The simplest format is a 30-minute meeting between the marketer and the head of sales every Monday:

1. **5 minutes, report 1.** Is the gap between the ad account and the CRM normal? If not, who checks the integration and by when.
2. **10 minutes, report 2.** Which channel's conversion dropped versus last week? Look for the reason in report 3.
3. **10 minutes, report 4.** Which rep or which hours saw response speed get worse?
4. **5 minutes, decisions.** For each problem, write down one action, an owner and a deadline.

A meeting without written decisions is just reading numbers aloud. Next Monday, start by checking whether last week's decisions were carried out.

## Questions and answers

### Does a small business need all six reports?

Reports 1, 2 and 4 are enough to start. They only need the source, status and response time fields. Deal value and cohorts can come later.

### How do you capture the source of calls and Telegram chats?

In the first conversation the rep asks "where did you hear about us?" and picks the answer from a list. Separate phone numbers or separate bot links per channel also help.

### The ad account and the CRM show different lead counts. Which one is right?

For sales and decisions, the CRM. The ad account number is there for reconciliation: if the gap is large, there is an integration or duplicate problem.

### Do these reports need a dedicated analyst?

Usually not. With the fields set up correctly, the marketer and the head of sales can review the reports in about an hour a week.

## Conclusion

CRM reports move marketing from "how many leads" to "how much money each channel brings". Clean up the fields and dropdowns first, start with the three core reports, and tie each report to a specific decision. At Level Marketing our specialists' bonus depends on the client renewing the contract, so we track sales, not just leads. If you want to know how much your CRM is actually telling your marketing, book a free audit.

## More on this topic

- [Sales reports: daily, weekly and monthly templates](/en/blog/sales-reports/)
- [CRM deal pipeline design: stages for 3 business models](/en/blog/crm-deal-pipeline-design/)
- [Customer acquisition cost (CAC): how to calculate and lower it](/en/blog/customer-acquisition-cost-cac/)
