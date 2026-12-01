---
title: Marketing data quality: a 20-minute monthly audit
description: How to find duplicates, empty source fields, wrong statuses, test leads and currency mix-ups in CRM and ad data: a monthly check and simple rules for the team.
date: 2026-12-01
slug: marketing-data-quality
type: article
tags: analytics, CRM, reporting, data
key: marketing-malumotlari-sifati
rubric: biznes
---

However polished a marketing report looks, it can't be better than the data inside it. If one customer appears three times in the CRM, half the source fields are empty and test leads are mixed in with sales, then CPL, conversion rate and every channel conclusion will be wrong. This article covers the five main data errors, how to find them in 20 minutes a month, and team rules that stop them coming back.

## Why this matters to the business owner

Data quality isn't a technical topic, it's a money topic. Decisions about which channel gets more budget and which one gets switched off are made from the report. And the report is built from rows in the CRM.

A simple calculation. If 15% of leads are duplicates, the real CPL is about 18% higher than the report says: 1 / 0.85 ≈ 1.18. If 30% of leads have no source, the channel comparison is made without a third of the data. Errors add up, and small deviations turn into a big wrong decision. There is a second effect too: once the owner catches the report in an obvious mistake a couple of times, they stop trusting the numbers altogether and go back to deciding by gut feeling. Winning back trust in a report is harder than cleaning the data once.

## Five main errors and their traces

| Error | What it looks like | What it breaks |
|---|---|---|
| Duplicates | several leads from one phone number | lead count, CPL, conversion |
| Empty source | "source" field empty or "other" | CAC and ROMI by channel |
| Wrong statuses | a sale stuck in "new", a rejection "in progress" | funnel conversion, forecast |
| Test leads | "test", "1111", a staff number | lead count, response time |
| Currency mix-up | soums and dollars in one column | revenue, average order, ROAS |

### 1. Duplicates

A customer fills in the form twice, then writes on Telegram, then calls — three leads in the CRM. How to handle duplicates and which record to keep as the main one is covered in [Duplicate leads in your CRM](/en/blog/duplicate-leads-in-crm/). For the audit, the key point is to store phone numbers in one format (for example, `998901234567`, no spaces or "+"). If formats differ, even a formula won't catch the duplicate.

### 2. Empty or messy source

A lead without a source doesn't count towards any channel in the report. The causes: the form doesn't pass UTMs, the manager forgets to fill the field, or one source is written ten different ways. The fix is a closed list and one dictionary, as shown in [UTM naming convention](/en/blog/utm-naming-convention/).

### 3. Wrong statuses

A customer who bought is stuck in "negotiation", a rejected lead sits in "new". As a result, lead-to-sale conversion looks low and the ads get blamed unfairly. Every status needs a precise definition and a transition rule — there's a template in [CRM lead statuses](/en/blog/crm-lead-statuses/).

### 4. Test leads

A developer, media buyer or manager setting up a form submits a lead to check it works. One or two go unnoticed, but in the month a new form is connected there can be dozens. They also distort response time: nobody calls a test lead.

### 5. Currency mix-ups

One manager records the deal amount in soums, another in dollars. The report shows a "deal" worth 1,200 soums or "revenue" of 15 billion dollars. Ad spend is often in dollars and sales in soums, so comparison needs one rate and one rule — for example, converting at the Central Bank's [official rate](https://cbu.uz/) for the month.

## The 20-minute monthly check

On the first working day of each month, before preparing the monthly report, export last month's leads from the CRM into a sheet and run these 8 checks.

| # | Check | How | Threshold (illustrative) |
|---|---|---|---|
| 1 | Duplicates | COUNTIF by phone > 1 | under 5% |
| 2 | Empty source | source empty or "other" | under 10% |
| 3 | Source not in dictionary | list with UNIQUE, compare with dictionary | 0 |
| 4 | Stuck statuses | in "new" for more than 14 days | 0 |
| 5 | No rejection reason | status "rejected", reason empty | 0 |
| 6 | Test leads | "test" in name/comment, staff numbers | 0 |
| 7 | Amount limits | deal amount outside the normal range | manual review |
| 8 | Ad account vs CRM gap | Meta/Google leads vs CRM leads | under 10% |

The thresholds are illustrative: set your own from 2–3 months of history. What matters is running the same checks every month and recording the result. Then you can see whether data quality is improving or getting worse.

If lead counts in the ad account and the CRM differ a lot, the causes are usually technical — [here are 7 causes and how to check them](/en/blog/ad-leads-vs-crm-mismatch/).

## Illustrative example: how the report changes after cleaning

Illustrative example. A clinic spent $2,000 on ads in November. CRM report: 500 leads, CPL $4, 60 appointments. Audit findings:

- 45 duplicates (same phone number);
- 15 test leads (from when the form was connected);
- 25 appointments left in "negotiation" status, although the patients came;
- 120 leads with an empty source, of which 70 were recovered from call recordings and comments.

| Metric | Before cleaning | After cleaning |
|---|---|---|
| Leads | 500 | 440 |
| CPL | $4.00 | $4.55 |
| Appointments | 60 | 85 |
| Lead-to-appointment conversion | 12.0% | 19.3% |
| Cost per appointment | $33.3 | $23.5 |
| Unknown source | 24% | 11% |

The picture changed completely: a lead is slightly more expensive, but a customer is much cheaper. Looking at the uncleaned report, the clinic manager might have cut the ads as "ineffective". In reality the problem was that the sales team wasn't updating statuses.

## Team rules so errors don't come back

Cleaning is treatment. Prevention is rules at the point of entry:

1. **Required fields.** Source, phone, status — the CRM won't save a lead without them.
2. **Drop-down lists.** Source, rejection reason, currency — chosen from a list, not typed freely.
3. **Phone format.** Automatic cleaning on entry or an input mask (`998XXXXXXXXX`).
4. **Test marker.** A test lead is submitted only with a name starting with "TEST" and moved to a "test" status straight away.
5. **Status deadline.** A lead that sits in "new" for more than 24 hours becomes visible to the manager.
6. **One currency.** Deal amounts in soums only; a dollar contract is converted at the day's rate, with the original amount in the comment.
7. **Data owner.** Each field has an owner: source belongs to marketing, status and amount to sales.

When storing customer data, don't forget the legal requirements — see [Customer database and personal data in Uzbekistan](/en/blog/customer-database-personal-data-uzbekistan/).

## Reading the check results month by month

One check shows the current state; a series of checks shows the trend. Keep a simple table: rows are months, columns are the 8 checks. An illustrative example over three months:

| Month | Duplicates | No source | Stuck statuses | Test |
|---|---|---|---|---|
| September | 11% | 27% | 34 | 9 |
| October | 7% | 15% | 12 | 2 |
| November | 4% | 9% | 3 | 0 |

The decision rule is simple. If a number jumped after a change (a new form, a new manager, a new integration), look for the cause in that change. If it stays high for several months, the entry rule isn't working — make it mandatory in the CRM instead of reminding people verbally. And don't compare CPL across two months whose duplicate shares differ twofold: that comparison shows a difference in data quality, not in advertising.

## Who does what

| Role | Task | Time |
|---|---|---|
| Marketing lead | runs the 8 checks, records the result | 20 minutes a month |
| Head of sales | fixes statuses and amounts | 30 minutes a month |
| Business owner | reviews the check result with the report | 5 minutes |

Important: the check result should sit on the first page of the report. A line like "duplicates 4% this month, no source 9%" shows immediately how far the report can be trusted. Make that line one of the required parts of [an advertising report](/en/blog/what-an-ad-report-should-include/).

## Questions and answers

### Do I need to clean everything at once?

No. Clean the last 3 months — that's enough for decisions. Clean older data only when you need a year-on-year comparison.

### Should duplicates be deleted or merged?

Merged. Deleting a duplicate also deletes its source, while knowing which channel brought the customer's first and later enquiries is useful.

### Does a small business with 50 leads a month need this?

Yes, even more so: at small volumes one error shifts the shares a lot. 5 test leads out of 50 is 10%.

### Can this be automated?

Partly. Checks in a sheet can be calculated automatically with formulas, and the CRM can enforce required fields and lists. But someone still needs to review whether statuses are right.

## Conclusion

Data quality isn't a one-off project but a monthly habit: 8 checks, 20 minutes and rules at the point of entry. After that, you can trust the CPL, conversion and channel comparison in your report. If your reports don't agree with each other, Level Marketing's free audit will check your ad account and CRM data together and show where the gaps are.

## More on this topic

- [Duplicate leads in your CRM: when one client applies twice](/en/blog/duplicate-leads-in-crm/)
- [CRM lead statuses: definitions, entry and exit rules](/en/blog/crm-lead-statuses/)
- [What an advertising report should include](/en/blog/what-an-ad-report-should-include/)
