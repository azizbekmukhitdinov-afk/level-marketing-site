---
title: Meta ad account spending limits: account, daily and campaign
description: The three Meta ad account limits: account spending limit, daily limit on new accounts and campaign spending limit. How they differ and how they grow.
date: 2026-12-01
slug: meta-ad-account-spending-limit
type: article
tags: paid social, meta ads, ad account, ad budget
key: meta-kabinet-limiti
rubric: target
---

You raised the budget, but spend stayed exactly where it was. Or your ads suddenly stopped on a Friday evening and nobody knew why until Monday. Most often the culprit is one of the limits in your Meta ad account. This article separates the three limits: the account limit you set, the daily limit Meta sets and the campaign limit, and explains how each works, where to find it and how it grows.

## Three limits, three different logics

The confusion comes from the fact that all three are called a "spending limit", yet different people set them for different purposes.

| Limit | Who sets it | What it affects | What happens when reached |
|---|---|---|---|
| Account spending limit | You | Total spend of all campaigns in the account | All ads stop |
| Daily spending limit | Meta | Maximum spend per day | Daily spend does not exceed the limit |
| Campaign spending limit | You | Total spend of one campaign | That campaign stops |

On top of these sit ad set and campaign budgets, but a budget is a planning tool while a limit is a safety line.

## The account spending limit: your own brake

This is an optional setting where you decide how much the account can spend in total. Meta's API documentation describes it as the account's [spend_cap field](https://developers.facebook.com/docs/marketing-api/reference/ad-account/): a new limit applies only to spend from that point on, and zero means no limit.

When it helps:

- **Working with an agency or freelancer:** a guarantee that spend will not exceed the monthly budget.
- **When card funds are limited:** it lowers the risk of a declined payment and an outstanding balance. Payment mechanics are covered in our article on [paying for Meta ads from Uzbekistan](/en/blog/meta-ads-payment-uzbekistan/).
- **During a trial period:** the first month with a new offer or a new media buyer.

The main risk is forgetting it. When the limit is reached, every ad in the account stops, usually at the weekend or overnight. So tie the limit to the monthly budget and set a reminder when spend reaches 80%.

## The daily spending limit: a cap set by Meta

You do not set this one; Meta does. It usually appears on new ad accounts, new business portfolios or Pages with a short history. The logic is simple: Meta extends trust to a new advertiser gradually, reducing the risk of fraud and unpaid balances.

Key points:

- The limit can apply at the level of an ad account, a business portfolio or a Page, so several accounts may share one limit.
- You cannot change it directly. It grows as the account builds a good history.
- If the sum of your daily budgets is above the limit, ads will not spend in full, which looks like "Meta isn't spending my budget".

Check your limit in Billing or the Account overview; its location depends on the interface version. If spend gets stuck at the same amount for several days in a row, check this limit first. Other causes are in our article on [6 reasons your budget isn't delivered](/en/blog/ad-budget-not-spending/).

## The campaign spending limit: a ceiling for one campaign

A campaign spending limit caps the total spend of one campaign. According to Meta's API documentation, the [campaign spend cap](https://developers.facebook.com/docs/marketing-api/reference/ad-campaign-group/) must be at least USD 100 or the approximate local equivalent, and the campaign stops once it is reached.

When you need it:

- A fixed amount is allocated to a promotion or event.
- One account serves several lines of business (for example, two branches), each with its own budget.
- A test campaign must not go past a set amount.

A campaign limit does not replace a daily budget. It only sets the ceiling; the budget decides how spend is spread across days.

## A worked example

Illustrative example. A dental clinic in Tashkent opened a new ad account. Meta's daily limit is $250. The clinic launched three campaigns:

| Campaign | Daily budget |
|---|---|
| Implants, leads | $150 |
| Braces, leads | $100 |
| Retargeting | $50 |
| Total | $300 |

Because of the $250 limit, the account spent at most $250 a day rather than $300. You cannot control which campaign Meta trims: retargeting barely spent for several days, and the reports showed uneven results.

The fix: daily budgets were brought down to roughly 80–90% of the limit (implants $120, braces $70, retargeting $30 = $220). For two weeks payments went through and no ads were rejected, and once the limit grew the clinic raised budgets step by step. An account spending limit was also set so monthly spend would not exceed the planned $6,600.

## How the daily limit grows

Meta does not publish an exact formula, but in practice these help the limit grow:

| Factor | What to do |
|---|---|
| Payment history | No declined payments, a buffer on the card |
| Using the full limit | Keep budgets close to the limit and spend it several days in a row |
| Ad quality | No rejected ads or policy violations |
| Business details | Complete details in the business portfolio, verification where possible |
| Steady activity | Do not pause the account for weeks, do not keep changing cards and admins |

In a new account the limit can grow noticeably within a few weeks, but this is not guaranteed. Rejected ads and payment problems stall the growth, and a serious violation leads to restrictions; see our article on [a blocked ad account](/en/blog/ad-account-blocked/).

## Limits, budget growth and learning

When the limit grows, the temptation is to double the budget at once. That creates two problems. First, a sharp change affects the learning phase and makes results unstable; more in our article on [learning limited](/en/blog/meta-learning-limited/). Second, if the sales team cannot handle the leads, the extra budget is wasted. Before increasing, run the [7 checks](/en/blog/before-increasing-ad-budget/).

## Who owns the limits

Half of all limit problems are organisational rather than technical: several people work in the account and nobody is responsible for limits. The media buyer raises the budget, the accountant delays topping up the card, and the owner forgets they set an account limit themselves.

A simple split of duties helps:

| Task | Who is responsible |
|---|---|
| Setting and changing the account limit | Business owner or finance lead |
| Fitting daily budgets to Meta's limit | Media buyer |
| Keeping a buffer on the card | Accountant or finance lead |
| Weekly check | Media buyer, who sends the summary to the owner |

At Level Marketing the monthly report is presented in the client's office and compares plan against actual, so budget left unspent because of limits shows up there too.

## Common mistakes

- **Setting an account limit and forgetting it.** Ads stop on a day off and the flow of leads breaks.
- **Daily budgets that add up to more than Meta's limit.** This is not unspent budget but uncontrolled distribution.
- **Using a campaign limit instead of a daily budget.** The campaign may spend heavily early on and stop mid-month.
- **Opening new accounts because the limit isn't growing.** Many new accounts look suspicious, and each starts from zero.
- **Ignoring a shared limit across several accounts.** A limit at business portfolio level may cover all its accounts.

## Weekly checklist

- How much of the account limit is left; has spend passed 80%?
- Does Meta's daily limit match the sum of daily budgets?
- Do campaign limits fit the promotion dates?
- Were there declined payments or rejected ads in the last 7 days?
- Has spend been stuck at the same amount for several days?

## Questions and answers

### How do I tell the account limit from the daily limit?

You set the account limit yourself in Billing settings and can change it. Meta sets the daily limit, and it grows only with time and a good history. If there is no account limit in settings but spend stops at the same amount every day, it is Meta's limit.

### How do I restart a campaign that hit its limit?

Raise or remove the campaign limit, and if an account limit is set, raise or reset it. Ads will start spending again.

### Does business verification raise the limit?

A verified business can be an extra trust signal for Meta, but a higher limit is not guaranteed. Payment history and policy compliance remain the main factors.

### Can a campaign limit be set below $100?

According to Meta's documentation the minimum is USD 100 or the local equivalent. To control smaller amounts, use a daily or lifetime budget.

## Conclusion

Telling the three limits apart saves a lot of time: the account limit is your brake, the daily limit is Meta's measure of trust, and the campaign limit is a ceiling for one campaign. Fit budgets to Meta's limit, keep payments stable and raise budgets in steps as the limit grows. If your account is not spending its budget and you cannot find why, request a free audit from Level Marketing and we will review limits, payments and campaign structure together.

## More on this topic

- [Paying for Meta ads from Uzbekistan: cards, currency, failures](/en/blog/meta-ads-payment-uzbekistan/)
- [Paid ads cost in Uzbekistan in 2026 and how to plan a budget](/en/blog/paid-ads-cost-in-uzbekistan/)
- [Meta business portfolio (Business Manager): setup guide](/en/blog/meta-business-portfolio-setup/)
