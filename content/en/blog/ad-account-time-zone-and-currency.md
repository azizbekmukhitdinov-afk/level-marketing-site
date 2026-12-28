---
title: Ad account time zone and currency: what they change
description: Ad account time zone and currency in Meta: how they affect daily budgets, reports and billing, what a wrong choice looks like, and what changing them really costs.
date: 2026-12-13
slug: ad-account-time-zone-and-currency
type: article
tags: paid social, meta ads, ad account, reporting
key: reklama-hisobi-vaqt-mintaqasi-valyuta
rubric: target
---

Ad account time zone and currency are two settings you pick once, when the account is created. Most people click "Continue" without looking, and later the daily budget resets at lunchtime and the daily numbers in Ads Manager never match the CRM. This article covers what each setting affects, what a wrong choice looks like, and what fixing it in Meta actually involves.

![Where to find your ad account time zone and currency](/img/blog/illus/reklama-hisobi-vaqt-mintaqasi-valyuta-1.jpg 1200x675)

## Where to find your ad account time zone and currency

Both settings sit in the same place. In Meta Ads Manager open payment settings and find the "Business info" block. It has a "Currency and time zone" line. You do not need to change anything to check it: just read what it says.

There is a quicker way too. When you choose a start date in an ad set, the time zone is written next to the time. If it shows another city or "Pacific Time" instead of Tashkent time, the account lives in a different zone.

How does that happen? Meta's [help centre](https://www.facebook.com/business/help/754049591334898) says new ad accounts default to Pacific Standard Time, so you should check the zone before creating campaigns. This is exactly what happens to owners who opened the account in a hurry, or had a friend abroad open it for them.

Currency works the same way: the account may have been opened in dollars, soums or something else. Which currencies appear in the list depends on the country and payment method, so check the exact options in your own account.

## What the time zone affects

The time zone does not change who sees your ads. It decides when a "day" starts and ends for the account. That one thing touches several others.

| What | How the time zone affects it |
|---|---|
| Daily budget | A new day starts at midnight in account time, and spend is counted from then |
| Daily reports | "Today", "yesterday" and every date are cut by account time |
| Week and month | Both close by account time, so month boundaries drift |
| Start and end time | The date and hour in the ad set are shown in account time |
| Automated rules | Conditions like "spend today" are counted from the account's day start |
| CRM comparison | Late and early leads land on the neighbouring day in Ads Manager |

A note on the daily budget. Meta describes it as an average daily spend, not a hard ceiling: according to its [help page](https://www.facebook.com/business/help/190490051321426), on some days the system may spend up to 75% over the daily budget, but across the Sunday-to-Saturday week total spend will not exceed seven times the daily budget. So where the day and the week are cut matters, and the time zone is what cuts them.

With automated rules the effect is stronger. A rule such as "if more than 30 dollars is spent today, pause" resets at the start of the account's day, not at your midnight. We covered this in [automated rules in Ads Manager](/en/blog/ads-manager-automated-rules/).

## The wrong zone: how the day shifts

Tashkent is on UTC+5 and Pacific Standard Time is UTC−8. The gap is 13 hours. For an account opened in Pacific time, a new day starts at 13:00 Tashkent time (12:00 when the US is on daylight saving time).

Illustrative example: a learning centre in Tashkent with an account opened in Pacific time.

| What happened in Tashkent | Date in Ads Manager | Date in the CRM |
|---|---|---|
| 13 December, 09:30: a lead arrives | 12 December | 13 December |
| 13 December, 12:50: the daily budget runs out | 12 December is closing | n/a |
| 13 December, 13:00: spend starts again | 13 December begins | n/a |
| 13 December, 22:00: a lead arrives | 13 December | 13 December |
| 14 December, 08:00: the owner opens "yesterday" | 13 December is not over yet | 13 December is closed |

Three practical conclusions follow.

1. **The morning report is incomplete.** When the owner opens "yesterday" at 9:00, Ads Manager shows either a day still in progress or the date before it.
2. **Daily numbers do not match the CRM.** Morning leads are written to yesterday's date. Weekly totals almost match; daily ones never do.
3. **The budget resets at an odd hour.** The daily spend counter goes back to zero at lunchtime, not at midnight. That is the day boundary, not an algorithm fault.

Other reasons for the gap are in [Ads Manager leads don't match your CRM](/en/blog/ad-leads-vs-crm-mismatch/).

## What the currency affects

Currency does not change ad results, but everything about money is kept in it.

- **Budgets and bids.** You enter the daily budget, cost cap and account spending limit in this currency.
- **Reports.** Cost per lead, cost per thousand impressions and total spend are all in account currency. If the account is in dollars, you apply the exchange rate yourself to compare with sales in soums.
- **Invoices.** Meta charges and issues documents in the account currency.
- **Payment methods.** Meta's help centre says the available payment methods depend on the currency you choose.
- **Conversion.** If your card is in another currency, the bank applies its own rate and fee on every charge. That is a bank cost, not a Meta cost: you will not see it in reports, only in the bank statement.

So the main rule is simple: the account currency should match the currency of the card that pays for the ads. Card choice and declined payments are covered in [paying for Meta ads from Uzbekistan](/en/blog/meta-ads-payment-uzbekistan/).

One more detail is bookkeeping. If the account is in dollars and the company account is in soums, agree with your accountant in advance which rate is used to record ad spend each month. Otherwise the figure in the marketing report and the figure in the bank statement will differ slightly every month, and someone will lose time hunting for the difference.

![From Level Marketing's experience: one yardstick so numbers can be compared](/img/blog/illus/reklama-hisobi-vaqt-mintaqasi-valyuta-2.jpg 1200x675)

## From Level Marketing's experience: one yardstick so numbers can be compared

We are Level Marketing, an agency in Tashkent. In three years we have run more than 200 projects and managed over 700,000 dollars of ad budgets in Meta ad accounts. With that many accounts side by side, one thing is obvious: you can only compare numbers between accounts that are measured the same way.

The table below shows the average cost per lead for lead-form ads across our ad accounts. These are ad numbers, not sales.

| Niche | Average cost per lead |
|---|---|
| Electronics and tools stores | $0.39 |
| Clinics and medicine | $0.49 |
| Education (schools, learning centres, courses) | $1.59 |
| B2B and production | $1.89 |
| Furniture and interior | $4.39 |

These figures fit into one table for a plain reason: they were counted in one currency. If half the accounts were kept in another, every row would need converting at an exchange rate, and the rate changes every month. That gives the first rule for the reader: **if you have several accounts, keep them in the same currency and the same time zone.** Then branches, product lines and months can be compared at a glance.

The second rule is about the zone. In our accounts a Tashkent-only audience costs more than a country-wide one in most niches: for a tools store, $0.68 against $0.45. To see a difference like that, days and weeks have to be cut cleanly. If the account's day changes at lunchtime, the "Monday" column holds half of Sunday, and you cannot draw conclusions by day of the week.

The third rule is about process. Our work has six steps: brief and point A, strategy, content, launch, optimisation, report and point B. Our advice: when you write down point A, record the account currency and time zone as a separate line. We present the monthly report in person at the client's office, so the numbers must read the same way for both sides: which day, up to which hour, and in which currency.

You can read how we worked on ads for an electronics store in [iComfort case: Instagram and paid ads for an electronics store](/en/blog/case-icomfort/).

If you are not sure about your account settings, [request a free audit](/en/request/) and we will look at them together.

## Can you change them: Meta's rule

Short answer: yes, but it is not "editing a setting". It is a move to a new account.

According to Meta's help centre, if you change the time zone or currency:

- the system creates a **new ad account** with the new settings;
- the old account is **closed** and all ads in it stop running;
- a closed account cannot be reactivated;
- the old account stays visible in the account list in Ads Manager, so you can still open its past statistics;
- ads that ran from the old account are billed in the old currency.

Currency has extra conditions: you can change it once every 60 days, and only when there is no current balance due. You must be an admin of the ad account to manage payment settings. Advertisers who pay by monthly invoicing cannot change currency after the account is created.

The path itself is short: payment settings, then "Business info", "Edit", "Currency and time zone", the new value, "Save", "Continue". That shortness is the danger: four clicks stop every running campaign.

## Should you change them: a decision table

A move is not always necessary. Assess the situation first.

| Situation | Recommendation |
|---|---|
| The account is new and no ads have run | Fix it now, there is nothing to lose |
| The account has run for 1–2 months with few campaigns | A move is worth it, pick a quiet week |
| The account has run for a long time with stable results | Do not rush: first try living with the old zone |
| Middle of a season or a promotion | Do not move, wait until the promotion ends |
| Currency does not match the card currency | Work out what conversion costs per month, then decide |

### Living with it without a move

- **Switch to weekly reporting.** Within a week the day shift is barely visible.
- **Write the account's day boundary down for the team.** "The Ads Manager day changes at 13:00 Tashkent time" is one line that closes many questions.
- **Recalculate start and end times.** If a promotion must end on 20 December at 23:59, enter the matching hour in account time in the ad set.
- **Fit automated rules to the day boundary.** Periods such as "last 3 days" behave more steadily than "today".
- **Compare with the CRM over the same period.** Weekly or monthly, not daily.

## Moving to a new account: 7 steps

If you decide to move, do it in order.

1. **Pick a quiet time.** A promotion, the run-up to a holiday and the end of a month are bad choices.
2. **Export reports from the old account.** At campaign, ad set and ad level, by month. The old account stays visible, but keep your own copy.
3. **List the ads that are running.** Which creative, which copy, which audience, what budget: you will rebuild these in the new account.
4. **Pay off the balance due.** For a currency change this is Meta's condition.
5. **Decide who makes the change.** Only an account admin can. If an agency runs the account, see [giving an agency access to your Meta ad account](/en/blog/give-agency-access-meta-ad-account/) for ownership and roles.
6. **Make the change and check the new account.** Payment method, spending limit, people's access, whether the pixel and audiences are connected: look at each one yourself and do not assume it carried over.
7. **Relaunch campaigns and watch for a week.** New campaigns go through learning from the start, so do not judge by the cost per lead of the first days.

In a new account the daily spending limit that Meta sets may also start from the beginning. See [Meta ad account spending limits](/en/blog/meta-ad-account-spending-limit/).

![The most common mistakes](/img/blog/illus/reklama-hisobi-vaqt-mintaqasi-valyuta-3.jpg 1200x675)

## The most common mistakes

- **Leaving the defaults when the account is created.** The cheapest fix is a check on day one.
- **Changing in the middle of a promotion.** All ads stop and the new account starts learning from zero.
- **Assuming "only the setting changes".** It does not: a new account opens and the old one closes.
- **Comparing daily numbers with the CRM and blaming the sales manager.** Check the zone first.
- **Opening an account in a different currency for each branch.** A combined report will then need converting at an exchange rate every month.
- **Entering the promotion end time in Tashkent time.** If the account is in another zone, ads will run a few hours too long or too short.

## Questions and answers

### Does the time zone affect the hours when ads are shown?

Not directly. Ads are shown when the audience is active. The zone sets the account's day boundary: when the budget resets and where the date is cut in reports.

### The account is in dollars. Should I switch it to soums?

It depends on your card. If ads are paid with a dollar card, a dollar account works without conversion. If the card is in soums, work out what bank conversion costs you and check which currencies your account offers. Closing a working account just because another currency "looks more familiar" is not worth it.

### Will the old account's statistics disappear?

According to Meta, the old account stays visible in the account list but is closed. Even so, export the main reports before the change: numbers in the new account start from zero, and you cannot view the two accounts on one chart.

### How many times can the currency be changed?

According to Meta's help centre, once every 60 days and only with no current balance due. In practice it should be a one-off: every change means a new account.

### Is it the same in Google Ads?

The logic is similar: currency and time zone are also chosen at account level there and need to be set correctly from the start. The exact rules differ, so check the Google Ads help centre.

## Conclusion

Ad account time zone and currency take a minute to choose and affect the account for years. The zone sets the day boundary, which drives budgets, reports and the CRM comparison. The currency sets budgets, invoices and bank conversion. In a new account, check both on day one. In an old one, do the sums first: is a move worth it, or is it easier to live with weekly reporting? If you are not sure which zone and currency your account runs in, request a free audit from Level Marketing and we will go through the settings and reports together.

## More on this topic

- [Paying for Meta ads from Uzbekistan: cards, currency, failures](/en/blog/meta-ads-payment-uzbekistan/)
- [Meta ad account spending limits: account, daily and campaign](/en/blog/meta-ad-account-spending-limit/)
- [Ads Manager leads don't match your CRM: 7 causes and a check](/en/blog/ad-leads-vs-crm-mismatch/)
