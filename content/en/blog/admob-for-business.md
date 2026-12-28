---
title: What is AdMob: app income, eCPM maths and payment threshold
description: What Google AdMob is, ad formats, an illustrative eCPM and fill rate calculation for 5,000 DAU, payment threshold, availability for Uzbekistan and AdMob vs Google Ads.
date: 2026-12-13
slug: admob-for-business
type: article
tags: AdMob, app monetisation, eCPM, mobile app, Google
key: admob-biznes-uchun
rubric: biznes
---

AdMob is Google's advertising platform for mobile apps: the app owner shows banners, interstitial or rewarded ads inside the app and earns revenue. It is the app version of AdSense, but do not confuse it with app install campaigns in Google Ads: in AdMob you get paid for showing ads, in Google Ads you pay for installs.

## What AdMob is and who makes it

AdMob is developed by Google. An SDK is added to your app, advertisers compete in an auction and the winner's ad appears on screen. Income depends on the number of impressions, the ad format and where your users are. The official [AdMob page](https://admob.google.com/home/) and help centre explain the terms, formats and payments.

If you have no app, you do not need AdMob. For a Telegram bot or a plain website there are other routes, and the options for building an app are covered in [AI for building a mobile app](/en/blog/ai-mobile-app-builder/).

## AdMob ad formats: banner, interstitial, rewarded, native, app open

According to [Google's ad formats page](https://support.google.com/admob/answer/6128738) there are five main formats:

| Format | What it looks like | Fits |
|---|---|---|
| Banner | a strip at the top or bottom of the screen | simple utilities |
| Interstitial | a full-screen ad at natural breaks (for example after a level) | games |
| Rewarded | the user opts in to watch for a reward | games, premium features |
| Native | an ad styled like the app, inline with content | feeds, lists |
| App open | shown when the app is opened or resumed | frequently opened apps |

There is also a rewarded interstitial format (beta): it carries a reward, but the user does not opt in. Beta status changes, so check the help page.

A rule: put ads at the end of a user's action, not in the middle. A full-screen ad shown while someone is placing an order kills the sale.

## eCPM and fill rate: an illustrative calculation for 5,000 DAU

eCPM is revenue per 1,000 impressions. Fill rate is the share of ad requests that returned an ad. DAU is daily active users. The formulas:

- impressions = DAU × requests per user × fill rate;
- revenue = impressions / 1,000 × eCPM.

An illustrative example (the numbers are invented, not research; the rate is 12,000 soums per dollar):

| Item | Value |
|---|---|
| DAU | 5,000 |
| Ad requests per user per day | 3 |
| Requests per day | 15,000 |
| Fill rate | 85% |
| Impressions per day | 12,750 |
| eCPM (blended, illustrative) | $2 |
| Revenue per day | ≈ $25.5 |
| Revenue per month | ≈ $765 ≈ 9.2 million soums |

Even for one app these figures vary a lot: eCPM changes sharply by country, format and season. The calculation shows two things: revenue is directly proportional to the number of users, and each user brings very little. One user brings only $0.005 a day, so ads must not cost you users.

## Mediation: several ad sources

Mediation lets AdMob make several ad networks compete within one request. Official help pages describe the bidding and waterfall methods. The benefit: fill rate and eCPM can rise. The risk: every extra SDK makes the app heavier and complicates the privacy policy. Start with AdMob alone.

## AdMob policies: invalid traffic, clicking your own ads, children's apps

Under Google's policy, invalid traffic includes clicking your own ads, encouraging clicks, or bot traffic. When testing, do not click your own ads: Google provides test ad units. If your app is aimed at children, read AdMob's policy on children and privacy: extra restrictions apply to such apps. When preparing the app, also consider the requirements of [Google Play Console](/en/blog/google-play-console-for-business/).

## AdMob payment threshold and availability for Uzbekistan

In the list on [AdMob's availability page](https://support.google.com/admob/answer/16451422), Uzbekistan appears under the Europe, Middle East and Africa (EMEA) region, so sign-up is available. According to the [restrictions page](https://support.google.com/admob/answer/6163675), AdMob is not available in Crimea, Cuba, the so-called Donetsk and Luhansk People's Republics, Iran and North Korea.

On the [payment thresholds page](https://support.google.com/admob/answer/2772208) the threshold is $100 for US dollars and €70 for euros. The Uzbek som (UZS) is not in the table, so check the account currency and threshold in your own account. At sign-up you pick your country of residence and cannot change it later (per the official guide). For payment methods, in [Google's shared payment table](https://support.google.com/admob/answer/1714397) Uzbekistan is marked "Yes" for check and wire transfer and "No" for EFT and Hyperwallet; the table covers AdSense and YouTube accounts, so for AdMob check the options in your own account. For tax questions, ask your accountant or check soliq.uz. There is no guarantee that a payment will arrive.

## AdMob vs Google Ads app campaigns: the difference

| | AdMob | Google Ads app campaign |
|---|---|---|
| Your role | you show ads in your app | you are the advertiser |
| Money | you receive | you pay |
| Goal | income from the app | installs and actions |
| Metric | eCPM, fill rate | CPI, ROAS |

On the price of an install: [what is CPI](/en/blog/what-is-cpi-cost-per-install/). Which platform suits you: [Google Ads vs Meta Ads](/en/blog/google-ads-vs-meta-ads/).

## From Level Marketing's experience: what a user costs before the install

Level Marketing is a marketing agency in Tashkent: 3 years, more than 200 projects, over $700,000 of ad budgets. AdMob income depends on the number of users, so the main question for an app owner is what it costs to bring a user in. A few rules from what we see in our own ad accounts.

First rule: measure the cost of a lead or install, do not guess it. We transcribed about 3,000 of our own ad videos and compared hook rate (who stays in the first seconds), hold rate (who watches to the end) and lead cost. Compare your install videos on the same three numbers.

Second rule: Tashkent and the whole country differ. Across our ad accounts, in most niches a Tashkent-only audience costs more (for courses, $1.58 against $0.55). For an app, too, start with a wider audience and narrow it later.

Third rule: an install is not yet income. Lead costs are averages across our Meta accounts (for example electronics stores $0.39, education $1.59) and are ad numbers, not sales. In an app also watch the action after install; how to track it is covered in the [Firebase article](/en/blog/firebase-for-business/).

We work in 6 steps: brief, strategy, content, launch, optimisation and report. Want us to look at the advertising plan for your app? [Request a free audit](/en/request/).

## 3 cases: a delivery app, a game, a utility

**1. A delivery app.** The main income is the order commission. Showing an interstitial during ordering is risky: the user leaves the basket. If you still want ads, try a native or small banner on the "thank you" screen after the order and watch the number of orders. Most often the loss will exceed the income.

**2. A game.** Rewarded fits best: the user opts in to watch an ad for an extra life or a bonus. Show interstitials after a level, not after every one, say once every 2–3 levels. Too many ads leads to uninstalls.

**3. A utility (calculator, converter, QR scanner).** The user stays briefly, so a banner and an app open ad at launch fit. You need a large DAU here, otherwise the sums are small.

## How to connect AdMob: the main steps

1. Sign in to AdMob with a Google Account and choose your country of residence (it cannot be changed later).
2. Add your app: Android or iOS, with its package name.
3. Create an ad unit: a separate one for each format and placement.
4. Add the SDK and the unit ID to the app code; while testing, use only Google's test units.
5. Before publishing to the store, update the privacy policy and set up the user consent prompt.
6. In the first week watch impressions, fill rate and eCPM and compare them with the uninstall rate.

## The most common mistakes

| Mistake | Consequence | What to do |
|---|---|---|
| Placing ads next to a button | accidental clicks, account restricted | move them away from the button |
| Clicking live ads instead of test ones | invalid traffic | use test units |
| An interstitial on every screen | the user uninstalls the app | once per 2–3 actions |
| Expecting large income with a small DAU | disappointment | calculate first |
| No privacy policy | store rejection | write the policy |

## Before you build an app: a monetisation plan

Ads are not the only way to earn. Options: a subscription, a one-off payment, in-app purchases, or an app that brings customers to your main business. For a small business the last is often the better one: the app makes ordering easier and there are no ads. On app cost and alternatives: [what is FlutterFlow](/en/blog/flutterflow-for-business/).

## Conclusion

AdMob is a tool for apps with a large user base; with a small audience income is minimal while the harm to user experience is large. If you want to assess the install and income plan for your app, use Level Marketing's free audit.

## Questions and answers

### What is AdMob?

Google's advertising platform for mobile apps: the app owner shows ads and earns income.

### Does AdMob work in Uzbekistan?

AdMob's availability page lists Uzbekistan. Check payment terms and the threshold in your own account.

### What is eCPM?

Revenue per 1,000 impressions. Formula: revenue / impressions × 1,000.

### How does AdMob differ from Google Ads?

In AdMob you show ads in your app and get paid; in Google Ads you pay for installs or customers.

## More on this topic

- [Google Play Console explained: account, $25 fee, 12-tester test](/en/blog/google-play-console-for-business/)
- [Firebase explained: Spark vs Blaze pricing, push and analytics](/en/blog/firebase-for-business/)
- [What is CPI: cost per install and the metrics that follow it](/en/blog/what-is-cpi-cost-per-install/)
