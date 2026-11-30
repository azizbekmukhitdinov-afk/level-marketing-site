---
title: What is ARPU: revenue per user and how it differs from ARPPU
description: What ARPU and ARPPU are, how to calculate them and how they differ from average order value and LTV. An example for subscriptions and apps, plus decision rules.
date: 2026-11-30
slug: what-is-arpu
type: article
tags: ARPU, ARPPU, subscription business, marketing metrics, LTV
key: arpu-nima
rubric: biznes
---

**ARPU (average revenue per user)** is a metric that shows how much revenue one user or customer brings in on average over a period, usually a month. Its close relative **ARPPU** (average revenue per paying user) counts only those who paid. These two numbers are among the key metrics for subscription services, mobile apps, Telegram bots, gyms and training centres: they show how much the product earns and how much you can afford to pay in advertising per user.

## The ARPU and ARPPU formulas

| Metric | Formula | Who it counts |
|---|---|---|
| ARPU | revenue for the period / average number of users in the period | All active users, including non-payers |
| ARPPU | revenue for the period / number of payers in the period | Payers only |
| Paying share | payers / all active users | Rate of moving from free to paid |
| Link | ARPU = ARPPU × paying share | — |

The last row matters most. It splits ARPU into two levers: how much payers pay (ARPPU) and what share of users pay at all. If ARPU drops, first find out which lever is responsible, because the fixes are completely different.

How do you count "average number of users"? The simplest way is the average of active users at the start and end of the period. What matters is defining "active" once and sticking to it: for example, someone who opened the app or used the service at least once during the month. If you count active users one month and all registered users the next, ARPU will "fall" artificially.

## ARPU, average order value and LTV: the difference

These three are often confused because they all sound like "how much money per customer".

| Metric | Divided by | Period | Useful for |
|---|---|---|---|
| ARPU | Number of users | Month, quarter | Subscriptions, apps, freemium |
| ARPPU | Number of payers | Month, quarter | Analysing paid plans and in-app purchases |
| Average order value (AOV) | Number of orders | Any | Retail, shops, delivery |
| LTV | One customer | The customer's whole "lifetime" | Working out how much you can pay for ads |

Average order value measures one purchase; ARPU measures one person over a period. If a customer buys three times a month for 50,000 soums each time, AOV is 50,000 and ARPPU is 150,000 soums. Ways to raise order value in a shop are covered in [upselling and cross-selling](/en/blog/upsell-and-cross-sell/), and items per receipt in the article on [UPT](/en/blog/units-per-transaction-upt/).

LTV is ARPU accumulated over time. For a subscription business, a simple estimate is: LTV ≈ ARPPU × gross margin / monthly churn rate. How to calculate and reduce churn is explained in [customer churn rate](/en/blog/customer-churn-rate/).

## Worked example: a language-learning app

*Illustrative example.* A Tashkent team has launched an app for learning English. Some lessons are free, the full course unlocks with a monthly subscription, and users can also buy extra lesson packs. October results:

| Data | Value |
|---|---|
| Active users during the month (average) | 12,000 |
| Users who paid | 900 |
| Number of payments (subscriptions + packs) | 1,080 |
| Revenue (after store commission and taxes) | 81 million soums |

Calculation:

- ARPU = 81,000,000 / 12,000 = 6,750 soums.
- ARPPU = 81,000,000 / 900 = 90,000 soums.
- Paying share = 900 / 12,000 = 7.5%. Check: 90,000 × 0.075 = 6,750 ✓.
- Average payment (order value) = 81,000,000 / 1,080 = 75,000 soums.

Now LTV and advertising. Assume a gross margin of 80% (after servers, content and payment costs) and monthly churn among payers of 10%. LTV ≈ 90,000 × 0.8 / 0.1 = 720,000 soums per payer. One install from ads costs 15,000 soums, and 7.5% of installers become payers. So acquiring one payer costs 15,000 / 0.075 = 200,000 soums. LTV / CAC = 720,000 / 200,000 = 3.6, a healthy ratio. More on how to calculate it: [customer acquisition cost (CAC)](/en/blog/customer-acquisition-cost-cac/).

Compare two scenarios:

- **A: raise the paying share from 7.5% to 9%** (better free trial, onboarding). ARPU = 90,000 × 0.09 = 8,100 soums (+20%). Cost per payer = 15,000 / 0.09 ≈ 166,700 soums. LTV / CAC ≈ 4.3.
- **B: raise the subscription price by 10%.** ARPPU rises to 99,000, but if the paying share falls to 6.5%, ARPU = 99,000 × 0.065 ≈ 6,435 soums, lower than before.

The takeaway: raising the price does not always raise ARPU. Improving conversion is often the safer path, and price changes should first be tested on part of your users.

## Where ARPU is used

- **Subscription services and SaaS.** CRM, accounting software, online cinema. ARPU evaluates pricing and plan structure.
- **Mobile apps and games.** In freemium, most users never pay, so the gap between ARPU and ARPPU is huge.
- **Telegram bots and paid channels.** Many subscribers, few payers: the same logic as an app.
- **Gyms, training centres, internet providers, water delivery.** Membership models: ARPU shows how well add-ons (personal trainer, extra course) sell.

In one-off purchase businesses (furniture, real estate) ARPU is of little use; average order value and conversion matter more.

## How to measure it in practice

1. Export payments from your billing system, App Store / Google Play reports or CRM: date, user ID, amount.
2. Take active users from analytics (app analytics, Yandex Metrica, bot statistics), with the same definition of "active" every month.
3. Build a monthly table in Google Sheets: revenue, active users, payers, ARPU, ARPPU, share. SUMIFS and COUNTUNIQUE (or UNIQUE + COUNTA) are enough.
4. Also look at ARPU by sign-up month (cohorts): newer users naturally have lower ARPU than older ones.
5. Split ARPU by ad channel: users from which source pay more. For budget allocation this matters more than CPI or cost per lead.

If you add ARPU to your [KPI](/en/blog/what-is-kpi/) system, always show it with paying share and churn, or a single number may mislead.

## Decision rules

| Signal | Likely cause | What to do |
|---|---|---|
| ARPU fell, ARPPU unchanged | Paying share dropped or many free users arrived | Check the quality of new traffic and the step to the paid offer |
| ARPPU fell, share unchanged | Downgrades to cheaper plans, discounts, fewer add-ons | Review your discount policy and the gaps between plans |
| ARPU rose but churn rose too | Price went up, users unhappy | Calculate LTV: is a shorter lifetime eating the higher ARPU? |
| ARPU is high but users are not growing | Product serves a narrow audience | There is a case for more ad budget: check LTV / CAC |
| ARPU differs 2x+ between channels | Different audience quality | Shift budget to high-ARPU channels; do not judge by CPI alone |

To know exactly how much you can pay for advertising, add ARPU to your [unit economics](/en/blog/unit-economics-for-small-business/), and check overall marketing efficiency with [MER](/en/blog/marketing-efficiency-ratio-mer/).

## Common mistakes

- **Using gross revenue.** Without subtracting app store commissions, payment costs and refunds, ARPU looks higher than it really is.
- **Counting every registered user.** People who signed up a year ago and forgot about you drag ARPU down and distort the picture.
- **Booking an annual plan in one month.** Spread the annual payment across 12 months, or January's ARPU will spike and the following months will look weak.
- **Using ARPU instead of LTV.** ARPU is a monthly metric; the amount you can pay for ads is set by LTV.
- **Trusting the average.** If 5% of "whales" bring half of revenue, the average ARPU says nothing about the majority. Segment it.

## Questions and answers

### Are ARPU and average order value the same thing?

No. Average order value is the size of one purchase; ARPU is revenue per user over a period. If a customer buys several times a month, or not at all, the two numbers differ sharply.

### What is a good ARPU?

There is no universal benchmark: it depends on price, model and market. Rather than comparing with other companies, track your own trend and compare ARPU with CAC: LTV should be several times higher than acquisition cost.

### Should ARPU be monthly or annual?

For subscriptions and apps, monthly ARPU is usually convenient because payments are monthly. In a seasonal business, quarterly or annual ARPU gives a steadier picture. The key is to compare without changing the period.

### Do free users spoil ARPU?

They lower ARPU, but that is not distortion; it is the real state of the model. That is exactly why you should look at ARPPU and paying share next to ARPU: it shows where the problem is.

## Conclusion

ARPU shows how much the product earns per user; ARPPU shows how much payers pay. Read them in one formula with paying share and it becomes clear what growth needs: a higher price or better conversion. Update one table every month and connect ARPU with LTV and CAC. If you want to understand which users your ad channels bring and how much they pay, ask Level Marketing for a free audit.

## More on this topic

- [Repeat sales and LTV: more revenue from existing customers](/en/blog/repeat-sales-and-ltv/)
- [Unit economics: how to know how much you can pay for ads](/en/blog/unit-economics-for-small-business/)
- [Customer churn rate: formula, early warning signs and win-back](/en/blog/customer-churn-rate/)
