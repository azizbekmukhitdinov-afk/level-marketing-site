---
title: CAC payback period: how many months to earn back a customer
description: What the CAC payback period is, how to calculate it on margin, how it shapes cash flow and how much cash growth really needs. Illustrative example in soums and decision rules.
date: 2026-11-30
slug: cac-payback-period
type: article
tags: CAC, unit economics, cash flow, analytics
key: cac-qoplanish-muddati
rubric: biznes
---

The CAC payback period is the number of months it takes for the money spent acquiring a new customer to come back out of the gross profit (margin) that customer generates. Put simply, it is when a customer "pays for themselves". The number does not tell you whether the business is profitable; it tells you how much cash growth requires and how quickly you can scale advertising. It matters most for businesses with recurring payments: memberships, courses, delivery subscriptions.

## The formula

The basic formula is simple:

**Payback period (months) = CAC ÷ monthly gross profit per customer**

Where:

- **CAC** is the full cost of one new paying customer: ads, content, sales team pay, CRM and so on. More in [customer acquisition cost (CAC)](/en/blog/customer-acquisition-cost-cac/).
- **Monthly gross profit** is what the customer pays each month minus direct costs (teacher pay, cost of goods, delivery). Not revenue, but margin. We covered the difference in [margin vs markup](/en/blog/margin-vs-markup/).

Why not revenue? Because part of the 600,000 soums a customer pays goes straight to the teacher, the rent or the product. Only what is left covers CAC. If you calculate on revenue, the payback looks two or three times shorter, you scale ads too early and drain the till.

In one-off purchase businesses (furniture, renovation) the logic shifts slightly: if the margin on the first purchase is larger than CAC, payback is zero months and the customer paid for themselves on day one. If it is smaller, you need to work out when repeat purchases close the gap.

## Payback and neighbouring metrics

People often mix this metric up with LTV and ROMI. They answer different questions:

| Metric | Question it answers | Formula |
|---|---|---|
| CAC | What did one customer cost? | Acquisition costs ÷ new customers |
| LTV (on margin) | How much profit over the customer's lifetime? | Monthly margin × average lifetime (months) |
| LTV:CAC | Is the customer worth it at all? | LTV ÷ CAC |
| Payback period | When does the money come back? | CAC ÷ monthly margin |
| ROMI | Did marketing pay off over a period? | (Profit − cost) ÷ cost |

LTV:CAC answers "how much", payback answers "when". Two businesses can both have a 3:1 ratio, yet one gets its money back in 2 months and the other in 14. If the second tries to grow fast, it runs out of cash while being profitable on paper. On repeat purchases and LTV, see [repeat sales and LTV](/en/blog/repeat-sales-and-ltv/).

## Illustrative example: a language school

Illustrative example. An English school in Tashkent:

- Monthly fee: 600,000 soums
- Direct costs (teacher share, books, room share): 300,000 soums
- Monthly margin per student: 300,000 soums
- A student stays 5 months on average
- CAC: 900,000 soums (ads + admin time + trial lesson)

Payback period = 900,000 ÷ 300,000 = **3 months**.

LTV on margin = 300,000 × 5 = 1,500,000 soums. LTV:CAC = 1.67. So the student is profitable, but for the first 3 months they only repay their own cost; the profit arrives in months 4 and 5.

Now say the school brings in 40 new students every month. Acquisition costs 40 × 900,000 = 36 million soums a month. Each monthly group (cohort) yields 40 × 300,000 = 12 million soums of margin per month for 5 months.

| Month | Acquisition spend | Margin from all cohorts | Month result | Cumulative cash |
|---|---|---|---|---|
| 1 | 36m | 12m | −24m | −24m |
| 2 | 36m | 24m | −12m | −36m |
| 3 | 36m | 36m | 0 | −36m |
| 4 | 36m | 48m | +12m | −24m |
| 5 | 36m | 60m | +24m | 0 |
| 6 | 36m | 60m | +24m | +24m |

The takeaway: even though every student is profitable, growth needs **36 million soums of working capital**, and cash only gets back to zero in month 5. If the owner decides in month 2 that "the ads are working" and doubles the budget, the cash gap doubles too. That is why payback is the foundation of a cash-flow plan.

## What payback should be: decision rules

There is no universal norm; it depends on the business model and the cash you have. But some working rules hold:

| Situation | What it means | What to do |
|---|---|---|
| 0–1 month | The customer pays back on the first payment | Raise budget in steps; the only limit is sales capacity |
| 1–6 months | Healthy, but needs working capital | Match the growth pace to cash, offer prepayment |
| 6–12 months | Cash is frozen for a long time | Lower CAC or raise early-month margin; sort out financing before scaling |
| Longer than average customer lifetime | Every new customer loses money | Do not scale ads; fix retention and pricing first |

The last row is the critical one. If a student stays 3 months on average but pays back in 4, the more the ads work, the bigger the loss. In that case reduce churn first; early warning signs are in [customer churn rate](/en/blog/customer-churn-rate/).

## How to shorten payback

Four levers move the number:

- **Lower CAC.** Lead cost, lead-to-sale conversion and response speed. Often the cheapest lever is the sales team: replying to leads fast and calling after the trial lesson.
- **Higher monthly margin.** A price rise, a pricier plan or an add-on service. Each +10% of margin shortens payback by roughly the same share.
- **Prepayment.** A 3- or 6-month package with a small discount. Illustrative example: 3 months at 10% off costs 1,620,000 soums. Three months of direct costs are 900,000 soums, so 720,000 soums of margin lands on day one and CAC is covered almost immediately. Great for cash, but the discount lowers total margin, so account for it.
- **Lower early churn.** If a customer leaves after 1–2 months, there is no payback at all. Onboarding, a first-week call and showing results early cost less than ads.

## How to measure it in practice

You need three sources:

- **Costs:** spend in ad accounts (Meta Ads Manager, Google Ads, Yandex Direct) and a monthly sales cost sheet.
- **CRM:** each customer's source, first payment date and later payments. With no CRM, a simple Google Sheets table is enough: customer, channel, month, amount paid.
- **Margin:** the direct cost percentage per product or plan.

The most reliable method in Google Sheets is cumulative margin by cohort. For each month's group of customers, record the cumulative margin at months 1, 2, 3 and mark the month it exceeds CAC × number of customers. This beats the average-based formula because it includes customers who left. Calculate payback per channel: customers from Instagram ads and from referrals often differ sharply.

## Common mistakes

- **Calculating on revenue.** Payback looks misleadingly short. Margin only.
- **Only ad spend in CAC.** Sales managers' and admins' time is an acquisition cost too.
- **Ignoring churned customers.** If the "average monthly payment" counts only those who stayed, the result is too optimistic.
- **Treating prepayment as profit.** Six months' fees are in the bank, but the service has not been delivered yet. Cash and profit are different things.
- **Blending all channels into one number.** An average of 3 months can hide one channel at 1 month and another at 8.
- **Calculating payback without planning cash.** Build a month-by-month cash plan like the table above. It is also the basis for [planning a marketing budget](/en/blog/planning-a-marketing-budget/).

In a recurring-payment business, track this number alongside monthly recurring revenue; see [MRR and ARR](/en/blog/mrr-and-arr/).

## Questions and answers

### Is payback the same as the break-even point?

No. Break-even shows when the whole business covers its costs (rent, salaries and so on). Payback shows when the acquisition cost of one customer comes back. A business past break-even can still drain its cash during fast growth if payback is long.

### Does a one-off purchase business need this metric?

Yes, in a different form. If first-purchase margin exceeds CAC, payback is zero and the main question is ROMI. If the first purchase does not cover CAC (a cosmetics shop, for instance), use cohorts to see how many months repeat purchases need to close the gap.

### What counts as a "good" payback period?

Other companies' numbers will not help you. The right question is: is payback clearly shorter than the average customer lifetime, and do you have the working capital that growth will need? If both answers are yes, your payback is good for you.

### How often should I recalculate it?

Every month, once a new cohort closes. And always before a sharp change in ad budget.

## Conclusion

CAC payback is a cash metric that tells you how fast you can scale advertising. Calculate it on margin, split it by channel and use it with a month-by-month cash plan. If you would like a second pair of eyes on where your numbers leak, book a free audit with Level Marketing and we will check the whole ads → sales → reporting chain together.

## More on this topic

- [Unit economics: how to know how much you can pay for ads](/en/blog/unit-economics-for-small-business/)
- [Break-even point: in units and money, plus your ad budget](/en/blog/break-even-point/)
- [ROMI: is your marketing paying off, and how to calculate it](/en/blog/how-to-calculate-romi/)
