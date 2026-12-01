---
title: Sales cycle length: measuring it from CRM and shortening it
description: How to measure sales cycle length from CRM dates, median by product and source, its effect on cash flow, ad evaluation and forecasting, and practical ways to shorten it.
date: 2026-12-01
slug: sales-cycle-length
type: article
tags: sales cycle, CRM, sales pipeline, cash flow, sales forecast
key: sotuv-sikli-davomiyligi
rubric: sotuv
---

How much time passes between a lead's first enquiry and the payment? Most owners answer "a week or two", but the dates in the CRM often tell a different story. Sales cycle length is one of the most overlooked numbers in a business: it decides when you can fairly judge your ads, how much working capital you need and how accurate your sales forecast will be. Below is how to calculate it, read it and shorten it.

## What the sales cycle is and why it matters

The sales cycle is the number of days from the date a lead appears to the date the deal is closed with a payment. We calculate it on won deals only. Lost deals get a separate metric: "time to rejection".

This number drives three decisions directly:

- **Judging ads.** If the cycle is 30 days, most sales from a campaign launched this month will show up next month. Switching it off on day 10 because there are "no sales" is a mistake.
- **Cash.** Ad spend leaves today, revenue arrives at the end of the cycle. The longer that gap, the more working capital you need. We cover this in detail in the article on the [cash gap](/en/blog/cash-gap/).
- **Forecasting.** To know which deals can close before month end, compare their "age" with the cycle.

## How to calculate it from CRM data

Every deal needs two dates: **lead created date** and **payment date** (or the date it moved to "won"). Most CRMs record both automatically, but if sales reps close deals a week after the payment, the date is distorted. Set a rule: a deal is closed on the day of payment, and if that slips, the date is corrected by hand. For status definitions, see [CRM lead statuses](/en/blog/crm-lead-statuses/).

Then build a simple table:

| Column | Contents |
|---|---|
| Deal ID | CRM number |
| Lead date | day of first enquiry |
| Payment date | day of first payment |
| Cycle, days | payment date − lead date |
| Product | which service or product |
| Source | ads, Telegram, referral, etc. |
| Amount | deal value |

Export won deals for the last 3–6 months and calculate the "Cycle, days" column. If a customer first enquired and then wrote again two months later, use the first enquiry date, otherwise the cycle looks artificially short. These cases usually come from [duplicate leads in the CRM](/en/blog/duplicate-leads-in-crm/).

## Use the median, not the average

Every sales cycle has a few very long deals: a customer who thought for three months and came back. They pull the average up. So the main metric is the **median**: half of deals close faster, half slower. Also calculate the **80th percentile**: 80% of deals close within that time. This is the number that tells you when an ad result can be treated as final.

Illustrative example. A training centre had 120 payments in the last 4 months:

| Metric | Value |
|---|---|
| Average cycle | 19 days |
| Median | 9 days |
| 80th percentile | 24 days |
| Longest deal | 140 days |

The 19-day average suggests "wait three weeks", yet half of customers pay within 9 days. At the same time, a campaign should not be judged before day 24, because only then are 80% of its sales visible.

## Breaking it down by product and source

One overall number is of limited use. Look at the cycle in two cuts.

**By product.** In a clinic a consultation may sell in 2 days and an implant in 45. Mix them and you draw the wrong conclusion about both.

**By source.** A referred customer usually decides faster because they already trust you. Cold ad leads close more slowly. Illustrative example:

| Source | Median, days | 80th percentile, days | Deals |
|---|---|---|---|
| Referral | 4 | 10 | 22 |
| Instagram ads | 11 | 28 | 61 |
| Google search | 6 | 15 | 25 |
| Telegram channel | 9 | 21 | 12 |

The practical takeaway: judging Instagram ads after 7 days shows you roughly half of their real result. Search "ripens" faster because it captures demand that already exists.

If a cut has fewer than 15–20 deals, the number is noise. Combine several months or group sources together.

A third useful cut is by sales rep. If one rep's median is 6 days and another's is 14 with the same sources and products, the difference is not the customers but how the deal is run: how fast a meeting is set, when the price is named, whether the next step is recorded. Discuss this cut as a reason to review calls together, not as a ranking for punishment. More in [sales rep conversion](/en/blog/sales-rep-conversion/).

## Effect on cash: a worked example

Illustrative example. A business spends 40 million soums a month on ads, monthly revenue is 200 million, and the median cycle is 30 days. So today's ad spend turns into cash roughly a month later. If the business raises the budget from 40 to 80 million, spend doubles in month one while the extra revenue arrives mostly in month two. In between, a hole of about 40 million soums opens in the cash balance, and salaries and rent still have to be paid.

Cut the cycle from 30 to 15 days and that gap shrinks by about half. That is why the cycle is a finance question as well as a sales one. The difference between profit and cash is shown well by a [cash flow statement](/en/blog/cash-flow-statement/).

## Using it in ad reports and forecasts

**In the ad report.** Besides sales closed this month, add a cohort view: how many sales from October leads came in October and how many in November. Then a campaign is judged on time, and late sales do not drift into another month's numbers.

**Decision rule.** Before judging a new campaign on sales, wait until the 80th percentile. Until then, look at leading indicators: cost per lead, share of qualified leads, meetings booked.

**In the forecast.** Compare the age of open deals with the cycle. If a deal has been open for twice the 80th percentile, its chance of closing drops sharply. Remove it from the forecast or ask the rep to get a final answer. Methods are in [sales forecasting](/en/blog/sales-forecast/).

## How to shorten the cycle

A long cycle usually comes not from slow customers but from pauses in the process. Measure how long a deal sits at each stage and fix the longest stop first.

| Cause | Sign | What to do |
|---|---|---|
| Slow first reply | the lead waits for hours | 30-minute standard, an on-duty rep |
| No next step | calls end with "I'll think about it" | every call ends with a specific date |
| Price comes late | the customer waits days for a price | price range in the first conversation |
| No decision maker | "I'll check with my boss" | find out early who decides |
| Awkward payment | "no card", "I'll bring cash" | payment link, instalments |
| Random follow-up | the rep forgets | CRM tasks, a touch schedule |

First-reply speed is covered in [lead response time](/en/blog/lead-response-time/). A ready touch plan is in [sales follow-up cadence](/en/blog/sales-follow-up-cadence/).

A word of caution: shortening the cycle does not mean pressuring the customer. If you shorten it with fake deadlines like "today only", conversion and trust fall. The goal is to remove time where we are slow, not where the customer is thinking.

## Common mistakes

- **Looking only at the average.** One 200-day deal distorts the whole picture.
- **Counting a repeat enquiry as a new lead.** The cycle looks short though the customer arrived two months earlier.
- **Closing deals late.** The CRM close date is used instead of the payment date.
- **Mixing products.** Cheap and expensive services merge into one number.
- **Calculating once and forgetting.** Price, season or offer change, and so does the cycle. Update it every quarter.

## Questions and answers

### What is a "normal" sales cycle?

There is no universal norm. Cheap goods may sell in hours, education and healthcare in weeks, B2B and real estate in months. Compare with your own past, not with others.

### What if we have no CRM?

A spreadsheet is enough: for each customer, record the first enquiry date and the payment date. After 2–3 months you can calculate a first median.

### Should lost deals be included?

Not in the cycle. But "time to rejection" is useful on its own: if customers drop out on day 3, the problem is in the first conversation or the price.

### What if a deal has several payments?

Use the first payment date for the cycle. Later payments belong in the cash flow plan.

## Conclusion

The sales cycle tells you when to judge ads, how much cash reserve you need and how many sales to expect by month end. Measure it with the median and 80th percentile, by product and source, and shorten it starting from the longest pause. At Level Marketing we work in 6 steps, and our monthly report shows plan versus actual together with the sales cycle. If you want to see where your numbers are leaking, book a free audit.

## More on this topic

- [Sales forecasting: pipeline, run-rate and seasonality](/en/blog/sales-forecast/)
- [Sales follow-up cadence: a day-by-day touch plan for leads](/en/blog/sales-follow-up-cadence/)
- [Cash gap: why a profitable business runs out of money](/en/blog/cash-gap/)
