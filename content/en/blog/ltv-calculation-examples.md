---
title: LTV calculation examples: 5 business models on margin
description: How to calculate LTV on margin for a training centre, clinic, cafe, B2B supplier and online store: the data each needs, the formulas and the common errors.
date: 2026-12-01
slug: ltv-calculation-examples
type: article
tags: LTV, unit economics, margin, customer value, business metrics
key: ltv-hisoblash-misollari
rubric: biznes
---

The LTV formula usually fits on one line, but in a real business it looks different every time. A training centre is paid every month, a cafe guest comes back whenever they like, and a B2B client starts with a small order that grows later. In this article we calculate LTV step by step for five business models — on **margin**, not revenue — and for each one show what data you need and where people usually go wrong.

## Why LTV is calculated on margin, not revenue

LTV (lifetime value) is the money a customer leaves with you over the whole relationship. If you count revenue, a customer who brought in 10 million soums looks valuable. But if 8 million of that went on cost of goods and variable costs, the customer really left you 2 million. Those 2 million are what decide how much you can pay for advertising.

So every example below uses one base formula:

| Part | What it includes |
|---|---|
| Revenue | All payments you expect from the customer within the chosen period |
| Variable costs | Cost of goods, teacher's or doctor's share, materials, delivery, returns, payment fees |
| **LTV on margin** | **Revenue − variable costs** |

Fixed costs such as rent or the receptionist's salary stay out of LTV: they do not change with the number of customers. To keep margin and markup apart: [Margin vs markup: the difference, formulas and a conversion table](/en/blog/margin-vs-markup/).

The second rule is the **horizon**. LTV is never calculated "forever". For a small business a 12- or 24-month horizon is more practical: forecasts further out almost always come out optimistic.

## 1. Training centre: a subscription model

A student pays every month and at some point leaves. LTV here comes from the monthly margin and the churn rate.

**Formula:** LTV = monthly fee × margin ÷ monthly churn

*Illustrative example.* The monthly fee is 800,000 soums. After the teacher's share, books and other variable costs, 60% remains, or 480,000 soums a month. Each month 12% of students leave, so the average student stays about 1 ÷ 0.12 ≈ 8.3 months.

LTV = 480,000 ÷ 0.12 = **4,000,000 soums**.

**Data you need:** each student's month-by-month payment history, the dates they joined and left, the teacher's rate. How to calculate churn: [Customer churn rate: formula, early warning signs and win-back](/en/blog/customer-churn-rate/).

**Typical error:** ignoring first-month churn. In many centres most students leave in the first one or two months, and churn settles after that. If you take an average churn across all months, the LTV of a new student comes out too high. The fix is a cohort table: look separately at how many months each intake group stays.

## 2. Clinic: treatment courses and the chance of return

Patients don't visit a clinic every month. They take a course of treatment, and some come back later. LTV here is built from the first service and the probability of return.

**Formula:** LTV = (first course + probability of return × value of later courses) × margin

*Illustrative example* (dental clinic, 3-year horizon). The first treatment averages 1,500,000 soums. Within three years 45% of patients come back and receive 2,000,000 soums of treatment on average. After the doctor's share and materials the margin is 45%.

Expected revenue = 1,500,000 + 0.45 × 2,000,000 = 2,400,000 soums.
LTV = 2,400,000 × 0.45 = **1,080,000 soums**.

**Data you need:** all visits and amounts per patient record, and the margin by service type (hygiene, fillings and implants have very different margins).

**Typical error:** one LTV for every patient. An implant patient and a one-off hygiene patient are completely different economics. Ad campaigns also target different services, so calculate LTV per service line. On the marketing side: [Marketing a clinic or dental practice: how to earn trust](/en/blog/marketing-a-clinic/).

## 3. Cafe: frequency and share of returning guests

Cafes often have no customer card, so LTV is hard to track precisely. A reasonable estimate is still possible.

**Formula:** LTV = average check × margin × (1 + share who return × yearly visits of those who return)

*Illustrative example* (12-month horizon). The average check is 120,000 soums. After food cost and packaging 60% remains — 72,000 soums. Of guests who first came from an ad, 35% return, and those who return visit 6 times a year on average.

Expected visits = 1 + 0.35 × 6 = 3.1.
LTV = 72,000 × 3.1 = **223,200 soums**.

**Data you need:** receipts linked to a loyalty programme or phone number, and first visits tracked with a promo code. If you have none of that, ask "is this your first visit?" at the till for a month to measure the share.

**Typical error:** applying the regulars' frequency to everyone. Everyone sees and remembers the guests who come twice a week; nobody counts those who came once and never returned. LTV ends up two or three times too high. More on promoting a cafe: [Restaurant and cafe marketing: how to fill the room in Tashkent](/en/blog/marketing-a-restaurant-or-cafe/).

## 4. B2B supplier: growing orders

In B2B the first order is often a trial and volume grows afterwards. Clients stay for years, but some leave every year. That makes it convenient to calculate LTV year by year.

*Illustrative example* (packaging supplier, 4-year horizon). In year one a client orders 15 million soums a month on average, then grows to 25 million. Margin is 18%. Each year 70% of clients renew.

| Year | Probability of staying | Yearly revenue | Expected margin |
|---|---|---|---|
| 1 | 100% | 180 m | 32.4 m |
| 2 | 70% | 300 m | 37.8 m |
| 3 | 49% | 300 m | 26.5 m |
| 4 | 34% | 300 m | 18.5 m |
| **Total** | | | **≈ 115 m soums** |

**Data you need:** monthly sales by client, contract start and end dates, discounts, payment terms.

**Typical error:** forgetting payment terms and discounts. If a client pays 60 days late, you are financing their goods with your own money for that whole time. A 3–5% volume discount eats a visible part of an 18% margin. In B2B, calculate LTV with discounts and the cost of money included. Related: [B2B marketing: how to attract corporate clients](/en/blog/b2b-marketing-uzbekistan/).

## 5. Online store: orders per cohort

An online store has every order in its database, so the most accurate method is a cohort: take everyone who first bought in a given month and see how many orders they placed on average over 12 months.

**Formula:** LTV = margin per order × orders in 12 months

*Illustrative example.* The average order is 350,000 soums. After cost of goods 30% remains, but delivery subsidies, returns and payment fees take another 5%, so the real margin is 25%, or 87,500 soums per order. The March cohort placed 1.6 orders per customer over 12 months.

LTV = 87,500 × 1.6 = **140,000 soums**.

**Data you need:** an orders table (customer ID, date, amount, return flag). How to build it: [Cohort analysis: a customer retention table in Google Sheets](/en/blog/cohort-analysis/).

**Typical error:** not subtracting returns, and using a sale-month cohort as the baseline. Customers won with a deep discount usually come back less often.

## The five models side by side

| Business | What LTV depends on most | Main data source | Illustrative LTV |
|---|---|---|---|
| Training centre | Churn, especially in the first months | Payments table | 4,000,000 soums |
| Clinic | Probability of return and service type | Patient records | 1,080,000 soums |
| Cafe | Share of returning guests | Loyalty programme, survey | 223,200 soums |
| B2B | Volume growth and yearly retention | Contracts, accounting system | ≈ 115 m soums |
| Online store | Number of repeat orders | Orders database | 140,000 soums |

The numbers themselves are not for comparing — these are different businesses. What matters is that each model has **its own lever**. In a training centre, cutting first-month churn raises LTV fastest; in a cafe, it's prompting the second visit; in an online store, repeat-order campaigns. More on this: [Repeat sales and LTV: more revenue from existing customers](/en/blog/repeat-sales-and-ltv/).

## 7 common LTV mistakes

- **Using revenue.** Ad budgets are paid out of margin, not revenue.
- **A horizon that is too long.** Justifying today's CAC with a five-year LTV is risky: the money leaves today, the margin arrives over years.
- **One average for all customers.** LTV by channel, service and customer type often differs two- to fivefold.
- **Looking only at good customers.** Keep the ones who left in the database too, or churn will look too low.
- **Forgetting discounts and returns.**
- **Adding referrals into LTV.** Count referred customers separately, or the same money gets counted twice.
- **Stale data.** When price or margin changes, update LTV — at least once a year.

Once you have LTV, compare it with acquisition cost: [LTV:CAC ratio: calculating it on margin and what 3:1 means](/en/blog/ltv-to-cac-ratio/). And when you raise the budget, remember that each additional customer gets more expensive: [marginal CAC](/en/blog/marginal-cac/).

## Questions and answers

### How do I calculate LTV for a new business with no history?

Make a cautious assumption for the first months: keep the probability of return low and the margin realistic. Then replace the assumption with actual cohort data every month. After three to six months you will have a first reliable number.

### Which horizon should I choose — 12 or 36 months?

For ad decisions a shorter horizon is safer: 12 months for retail and services, 24–36 months for B2B and long courses. The key is to write the horizon down and use the same one in every calculation.

### Should I subtract CAC from LTV?

No. LTV and CAC are calculated separately and then compared. The difference is the customer's net contribution, which is useful too, but don't call it LTV or your team will get confused.

### How often should LTV be updated?

In a stable business, once a quarter is enough. When price, margin or your main channel changes — immediately.

## Conclusion

LTV is not one universal formula but a calculation fitted to the logic of each business model. Calculate it on margin, with a fixed horizon and by customer segment, and your decision on how much to pay for ads will rest on numbers rather than gut feeling. If you'd like to look at your business's LTV and CAC together, book a free audit with Level Marketing — we'll use your own numbers to show where money is leaking.

## More on this topic

- [LTV:CAC ratio: calculating it on margin and what 3:1 means](/en/blog/ltv-to-cac-ratio/)
- [CAC payback period: how many months to earn back a customer](/en/blog/cac-payback-period/)
- [Unit economics: how to know how much you can pay for ads](/en/blog/unit-economics-for-small-business/)
