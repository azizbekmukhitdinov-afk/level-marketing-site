---
title: MRR and ARR: recurring revenue for subscription businesses
description: What MRR and ARR are, how to calculate them and how to split monthly change into new, expansion, contraction and churned MRR. With an illustrative gym example.
date: 2026-11-30
slug: mrr-and-arr
type: article
tags: MRR, ARR, subscriptions, analytics, churn
key: mrr-arr-nima
rubric: biznes
---

MRR (monthly recurring revenue) is the revenue a business receives every month from regular, repeating payments: memberships, monthly tuition fees, subscriptions. ARR (annual recurring revenue) is the same recurring revenue expressed per year, usually MRR × 12. Unlike plain revenue, these metrics leave out one-off payments and show how fast the "stable foundation" of the business is growing. For gyms, education centres, SaaS and water delivery services it is one of the most useful management numbers.

## How MRR is calculated

The simplest formula:

**MRR = number of active paying customers × average monthly payment**

The more precise way is to add up each customer's monthly-equivalent payment. Rules:

- **Convert annual and quarterly payments to monthly.** If a customer paid 4,800,000 soums for an annual membership, MRR gets 400,000 soums, not 4.8 million.
- **Leave out one-off payments.** Joining fees, uniforms, books, equipment and single personal sessions are revenue, but not MRR.
- **Account for discounts.** If a customer takes a 500,000-soum plan at 20% off, MRR gets 400,000 soums.
- **Leave out free trials and unpaid invoices.** If the money has not arrived or is uncertain, it is not MRR.

**ARR = MRR × 12.** ARR is not "annual revenue". It is a snapshot: what recurring revenue would be over a year if current MRR stayed the same. ARR is mostly used by B2B and SaaS companies on annual contracts; for a small business with monthly billing, MRR is enough and easier to read.

## MRR components: breaking down the monthly change

Watching only total MRR is risky: it can grow while customers leave in large numbers. So the monthly change is split into parts:

| Component | What it means | Example |
|---|---|---|
| New MRR | Customers who paid for the first time this month | A new member bought a membership |
| Expansion MRR | An existing customer now pays more | Moved from the basic to the premium plan |
| Contraction MRR | An existing customer now pays less | Moved from 3 lessons a week to 2 |
| Churned MRR | A customer stopped paying | Did not renew the membership |
| Reactivation MRR | A former customer came back | Returned after the summer break |

**Net new MRR = new + expansion + reactivation − contraction − churned**

This breakdown shows where marketing and sales are working and where the leak is. New MRR is the result of ads and sales. Expansion is the result of [upselling and cross-selling](/en/blog/upsell-and-cross-sell/). Churned MRR is a signal about service quality and retention; more in [customer churn rate](/en/blog/customer-churn-rate/).

## Illustrative example: a fitness club

Illustrative example. A fitness club in Tashkent starts the month with 400 active members paying 450,000 soums a month on average.

Opening MRR = 400 × 450,000 = **180 million soums**.

During the month:

- 50 new members at 450,000 soums: new MRR = +22.5m
- 20 members moved to a plan with a personal trainer (+200,000 soums): expansion = +4m
- 10 members moved to a cheaper daytime plan (−150,000 soums): contraction = −1.5m
- 30 members did not renew: churned MRR = −13.5m
- 5 former members came back: reactivation MRR = +2.25m

Net new MRR = 22.5 + 4 + 2.25 − 1.5 − 13.5 = **+13.75 million soums**.

Closing MRR = 193.75 million soums. ARR = 193.75 × 12 ≈ 2.33 billion soums.

Two more metrics:

| Metric | Formula | In the example |
|---|---|---|
| Gross revenue retention (GRR) | (Opening MRR − contraction − churned) ÷ opening MRR | (180 − 1.5 − 13.5) ÷ 180 = 91.7% |
| Net revenue retention (NRR) | (Opening MRR + expansion − contraction − churned) ÷ opening MRR | (180 + 4 − 1.5 − 13.5) ÷ 180 = 93.9% |
| MRR churn | Churned MRR ÷ opening MRR | 13.5 ÷ 180 = 7.5% |

What do these numbers say? The club is growing, but it loses about 8% of its existing base every month. A large part of the ad money spent on new members only replaces those who left. If ads stopped for a month, MRR would start falling below 180 million. For this club the cheapest growth is reducing churn, not increasing ads. More on fitness marketing in [fitness club marketing](/en/blog/marketing-a-fitness-club/).

## Defining MRR in different businesses

MRR comes from SaaS, but it works for ordinary businesses in Uzbekistan too. You just need to agree the rules in advance:

- **Gym, yoga studio:** monthly memberships are MRR. Drop-in visits and personal training packs are tracked separately.
- **Education centre, language courses:** the monthly fee is MRR. Decide upfront how to treat the summer break: is a "freeze" contraction or churn? The rule must be the same every month. More in [marketing an education centre](/en/blog/marketing-an-education-centre/).
- **Water delivery:** a formal subscription (say, 2 bottles a week) is MRR. Habitual orders without a subscription are repeat revenue but not MRR. Track them separately as "regular customer revenue". More in [water delivery marketing](/en/blog/water-delivery-marketing/).
- **B2B services (accounting, IT outsourcing, SMM):** the monthly contract amount is MRR; a one-off project is not.

## How to measure it in practice

You cannot read MRR from an ad account; it is calculated from your CRM or payments sheet.

- **CRM or billing system:** for each customer you need the plan, monthly amount, status (active, frozen, churned) and date of change.
- **Google Sheets:** one row per customer per month: customer, month, monthly amount. Then compare each customer's amount this month with last month and label the difference as new, expansion, contraction, churned or reactivation. Simple IF formulas do the job.
- **Linking to ads:** split new MRR by channel (Instagram ads, Google search, referrals). Then you can compare ad spend with new MRR: how much monthly recurring revenue each soum of advertising brought.

Before the first calculation, write the rules down on one page: who counts as an active customer, how freezes, instalments and discounts are treated, and on which day of the month you take the snapshot. If rules change retroactively, comparing months becomes meaningless. A good check: last month's closing MRR must exactly match this month's opening MRR. If it does not, a customer went missing or a plan changed without being recorded in the CRM.

One table per month: opening MRR, the five components, closing MRR, NRR and MRR churn. For an owner it says more than a revenue report.

## Decision rules

- **Churned MRR is more than half of new MRR**: before raising ads, work on retention: first-month onboarding, renewal reminders, asking why people leave.
- **NRR above 100%**: existing customers cover churn through expansion. That is a strong position, and scaling ads is safer.
- **Expansion MRR close to zero**: you have no higher plan or add-on, or nobody offers it. Review your plan ladder.
- **Contraction is rising**: customers are reassessing price or value. It is often the step before leaving.
- **New MRR is falling**: check lead volume and conversion first, then the ads. On what a new customer costs and when the money comes back, see [CAC payback period](/en/blog/cac-payback-period/).

## Common mistakes

- **Booking an annual payment as one month's MRR.** MRR spikes in one month and "drops" for the next 11. Always convert to monthly.
- **Adding one-off payments.** Joining fees and product sales inflate MRR artificially.
- **Counting frozen and overdue customers as active.** No payment, no MRR.
- **Looking only at total MRR.** Without the components you cannot see churn.
- **Presenting ARR as an annual revenue forecast.** ARR is a snapshot of the current state, not a forecast.

## Questions and answers

### How is MRR different from monthly revenue?

Revenue is all the money that came in during the month: one-off sales, annual prepayments, joining fees. MRR is only the regular recurring part, in monthly equivalent. In a month when annual payments arrive, revenue is far higher than MRR.

### Does a small business need ARR?

Usually not. A gym or education centre with monthly billing is well served by MRR and its components. ARR is useful with annual contracts and in conversations with investors.

### Are MRR churn and customer churn the same?

No. Customer churn is the share of customers who left; MRR churn is the share of money that left. If mostly low-plan customers leave, customer churn is high while MRR churn is lower.

### How often should I calculate it?

Once a month, after the month closes, always using the same rules.

## Conclusion

MRR and ARR show the stable foundation of a subscription business, and the MRR components show where growth comes from and where money leaks out. Track the five components and NRR every month, and judge your ad budget together with churned MRR. If you would like help getting your numbers in order, book a free audit with Level Marketing.

## More on this topic

- [Customer churn rate: formula, early warning signs and win-back](/en/blog/customer-churn-rate/)
- [Repeat sales and LTV: more revenue from existing customers](/en/blog/repeat-sales-and-ltv/)
- [CAC payback period: how many months to earn back a customer](/en/blog/cac-payback-period/)
