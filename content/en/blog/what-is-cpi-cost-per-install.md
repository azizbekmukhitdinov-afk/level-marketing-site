---
title: What is CPI: cost per install and the metrics that follow it
description: What CPI is: the cost per install formula for mobile apps, what drives it, why an install is not yet a user, and which post-install metrics show the real result of app ads.
date: 2026-11-30
slug: what-is-cpi-cost-per-install
type: article
tags: CPI, mobile apps, ad metrics, paid ads
key: cpi-nima
rubric: target
---

**CPI (cost per install)** is the metric that tells you how much one install of a mobile app from advertising cost. You calculate it by dividing app promotion spend by the number of installs. For delivery, taxi, banking, e-learning and shopping apps, CPI is one of the main advertising numbers. But an install is not yet a customer: some people who download the app never open it once. Below: how to calculate CPI, what drives it, and which post-install numbers show the real result.

## The formula and how an install is counted

**CPI = app ad spend ÷ installs from ads**

CPI is a special case of [CPA](/en/blog/what-is-cpa/) where the target action is an install. The catch is that different systems count an "install" differently:

- **The ad platform** counts installs after its own ads. For example, according to Google's help centre, in [App campaigns](https://support.google.com/google-ads/answer/12575501) a download conversion action tracks installs after users interacted with your ad, and for Android apps it can be created automatically through Google Play.
- **App stores** (Google Play Console, App Store Connect) show all downloads, from ads and without them.
- **In-app analytics** (Firebase/GA4 or mobile attribution services) usually counts the first open.

These three numbers will never match. Agree which source CPI is calculated from, and label that source in the report.

iOS adds another limitation: under Apple's rules, an app must get [permission through App Tracking Transparency](https://developer.apple.com/app-store/user-privacy-and-data-use/) to track a user across other companies' apps and websites. For users who decline, ad platforms see limited data, so iOS CPI is less precise than Android CPI.

## What drives CPI

It helps to break CPI into a chain:

**CPI = CPM ÷ (1000 × CTR × store page conversion rate)**

So the cost of an install is made of three links: the price of impressions ([CPM](/en/blog/what-is-cpm/)), the ad's click-through rate ([CTR](/en/blog/what-is-ctr/)) and the tap on "Install" on the store page.

| Link | What it depends on | How to improve it |
|---|---|---|
| CPM | audience, operating system, season, competition | broaden the audience, plan around seasons |
| CTR | creative, first seconds, clarity of the offer | show the app's benefit within 3 seconds, use real screens |
| Store page conversion | icon, screenshots, rating, reviews, app size | match screenshots to the ad's promise, answer reviews |

The cheapest improvement is often the store page. If the ad promises "delivery in 5 minutes" but the screenshots show only a menu and a sign-up screen, people leave without installing and the money is spent on a click.

## Why an install is not a user

An app business earns money not from installs but from actions inside the app: orders, payments, subscriptions. So after CPI, track this chain:

| Metric | Formula | What it shows |
|---|---|---|
| Sign-up rate | sign-ups ÷ installs | whether the app loses people on the first screen |
| Day 1, 7, 30 retention | users returning on day N ÷ installers | whether the app became useful |
| Cost per registered user | spend ÷ sign-ups | the real price of a user |
| Cost per first order | spend ÷ first-time buyers | what advertising costs the business |
| User lifetime value (LTV) | total profit per user | how much CPI you can afford |

Note the last row: an acceptable CPI, like any acquisition cost, is derived from [repeat sales and LTV](/en/blog/repeat-sales-and-ltv/) and [unit economics](/en/blog/unit-economics-for-small-business/).

## Worked example

**Illustrative example.** A grocery delivery app in Tashkent advertises through two sources, spending 3,000 dollars on each.

| Metric | Source A | Source B |
|---|---|---|
| Installs | 3,000 | 5,000 |
| CPI | $1.00 | $0.60 |
| Sign-ups | 1,500 (50%) | 1,500 (30%) |
| First orders | 225 (15% of sign-ups) | 75 (5%) |
| Cost per first order | $13.30 | $40.00 |

Looking only at CPI, source B seems 40% cheaper and it is tempting to move the budget there. But by cost per first order, source A is three times more efficient. If, counting profit from the first and later orders, you can spend up to 20 dollars per customer, source B loses money. Even if source A's CPI rose to 1.50 dollars, its cost per first order would be about 20 dollars and stay within the limit.

## How to measure it in practice

- **Ad accounts.** Meta has an [App promotion objective](https://www.facebook.com/business/help/1438417719786914) for app ads; in Google, App campaigns can be optimised [for installs or in-app actions](https://support.google.com/google-ads/answer/6247380). The CPI in the ad account is the platform's own count.
- **App stores.** Google Play Console and App Store Connect: total downloads and store page conversion.
- **App analytics.** Firebase/GA4 or a mobile attribution service: sign-ups, retention and orders by source.
- **Google Sheets.** A weekly table: source, spend, installs, sign-ups, first orders, day-7 retention and three cost columns.

You also choose what the system optimises for. With enough volume, optimising for an in-app action such as sign-up or first order, rather than the install, brings fewer "empty" installs.

## Paid and organic installs

Not every install the ad account claims happened because of the ad. Someone heard about the app from a friend, then happened to see an ad, tapped it and installed: the account counts this as its own result. So ad-reported CPI looks cheaper than the real cost of an additional install.

A simple check: compare total daily store downloads in the weeks before ads and during the campaign. Illustrative example: without ads the app had 200 downloads a day, with ads 450, and the account claimed 350 installs. The real lift is 250, so at a daily spend of 350 dollars the real CPI is not 1 dollar but 1.40 dollars. It is safer to decide on budget increases using this incremental CPI.

## Decision rules

| Situation | What to do |
|---|---|
| CPI high, CTR low | refresh the creative: show the app's benefit in the first seconds |
| CTR good but few installs | fix the store page: screenshots, description, rating |
| CPI low, sign-ups low | check the audience and the promise, simplify the app's first screen |
| Sign-ups good, day-7 retention low | the problem is the product: onboarding, a first-order offer |
| One source has cheap CPI but expensive orders | allocate budget by cost per order |

## Common mistakes

- **Comparing sources on CPI alone.** Cheap installs often mean low-quality traffic or accidental clicks.
- **Mixing store and ad account numbers.** Installs counted by different systems in one report distort CPI.
- **Not checking whether you need an app at all.** A small business is often better served by a [Telegram Mini App](/en/blog/telegram-mini-apps-for-business/) or a good website, with no install barrier at all.
- **Viewing iOS and Android as one CPI.** Audiences, prices and measurement accuracy differ, so track them separately.
- **Deciding before retention is in.** To see day-7 retention you need at least a week after the campaign.

## Questions and answers

### How is CPI different from CPA?

CPI is a type of CPA where the action is an install. CPA can be for any action: sign-up, order, payment. For apps, track both together.

### What is a good CPI?

There is no universal norm: the spread by category, country, operating system and creative is huge. A good CPI is one that pays back through cost per first order and LTV. Calculate your own funnel rather than relying on other apps' numbers.

### Should an app campaign optimise for installs or for orders?

At the start, when in-app actions are few, optimising for installs gives the system data faster. Once in-app actions are steady, switching to sign-ups or orders brings better users, even if CPI goes up.

### What retention should I expect?

It depends on the category: people return to a delivery app and a banking app at different rates. The most useful approach is to record your own app's day 1, 7 and 30 retention month by month and compare each source against that baseline.

## Conclusion

CPI is only the front door of app advertising. Track it together with store page conversion, sign-ups, retention and cost per first order, and allocate budget by cost per order, not per install. If you want your app's ad funnel checked, or a website and bot instead of an app, book a free audit with Level Marketing.

## More on this topic

- [What is CPA: cost per action, formula and target CPA](/en/blog/what-is-cpa/)
- [Repeat sales and LTV: more revenue from existing customers](/en/blog/repeat-sales-and-ltv/)
- [Customer churn rate: formula, early warning signs and win-back](/en/blog/customer-churn-rate/)
