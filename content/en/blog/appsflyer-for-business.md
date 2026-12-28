---
title: AppsFlyer explained: attribution, OneLink, SKAN and pricing model
description: What AppsFlyer is and why an app advertiser needs it: which ad brought the install and the payment, OneLink, SKAN, the pricing model and when Firebase is enough.
date: 2026-12-13
slug: appsflyer-for-business
type: article
tags: AppsFlyer, mobile attribution, OneLink, SKAN, app advertising
key: appsflyer-biznes-uchun
rubric: target
---

AppsFlyer is a mobile attribution platform (an MMP): it answers "which ad did this person come from, and what did they do in the app after installing". If you spend money advertising an app, it lets you count the cost of a paying user, not just the cost of an install. For a small app, Firebase and the Meta SDK are often enough.

## What AppsFlyer is in plain words

Imagine you ran ads in Instagram, Google and Telegram and by the end of the week the App Store and Google Play show 600 new installs. Which ad brought them? The store will not say. An attribution service links every install to a source (channel, campaign, creative) through code inside the app (an SDK) and tracking links.

AppsFlyer is one such service (appsflyer.com). The company was founded in Israel; people searching "appsflyer careers" will find vacancies in the careers section of the official site. "AppsFlyer login" means signing in through the official site; let your own team open the working account.

## Why an app advertiser needs attribution

Ad accounts (Meta, Google) show only their own data. Each credits the install to itself in its own report, so two platforms can claim the same install. Neutral attribution settles it: one install, one source.

The second reason is events after the install: registration, add to cart, payment. If you see them by ad source, you count the cost of a user who actually brought money instead of the cost per install (CPI). The general idea: [What is conversion rate? How to calculate and improve it](/en/blog/what-is-conversion-rate/).

## What OneLink and deep links are

OneLink is AppsFlyer's single link: depending on the device it was opened on, it launches the app, sends the person to the store if the app is missing, and after installation takes them to the right screen (for example a promo page). On the official pricing page "OneLink API" appears inside the "Deep Linking Suite"; which plans include what is not visible there, so ask in a demo or the help centre.

When you need it: a link in Instagram must open the app on the right screen; a QR code on print; an announcement in Telegram. Such links also work as source tags, like [UTM tags](/en/blog/utm-tags/) on a website.

## SKAN and privacy: what changed on iPhone

SKAdNetwork (SKAN) is Apple's privacy-oriented ad measurement system. If the user has not given permission, individuals cannot be tracked; the ad network receives an aggregated, delayed and less precise signal. That is why it is hard to know the exact source and events of iPhone installs.

AppsFlyer's pricing page lists several SKAN tools (including SKAN Conversion Studio and LTV modelling), and the starting package includes "SKAdNetwork support"; which plans contain the other tools the page does not show. Practical conclusion: read iOS numbers as a trend, not as an exact figure as on Android.

## AppsFlyer pricing: the model on the official page

As of December 2026 the pricing page (appsflyer.com/pricing) shows three plans:

| Plan | Terms |
|---|---|
| Zero | Free; 12,000 free conversions in the first year ("Welcome Package"); core marketing analytics and 30 days of access to selected premium add-ons; the page states it is not suitable for apps with paid activities |
| Growth | Pay-as-you-go: after the free 12,000, $0.07 per conversion |
| Enterprise | Custom price, through a demo |

A "conversion", as the official page defines it, is a successful install or user action that your efforts drove and AppsFlyer measured. Organic installs and actions are not counted and are free. So you pay only for ad-driven conversions. Before a contract clarify the terms, what exactly counts as a conversion (installs only, or events too) and what is paid separately. The page says nothing about payment and registration from Uzbekistan, so check.

Illustrative calculation (verify against the official rule): with 2,500 ad-driven conversions a month, 2,500 × $0.07 = $175. The free 12,000 are for the first year as a whole, not per month.

## AI features

On the pricing page Enterprise lists "AI insights" and the Deep Linking Suite lists an "AI Link Generator", but which plans include them is not stated. The site also mentions an Agentic AI Suite, MCP and an AI Assistant, though this page does not describe them. Read what they do in AppsFlyer's documentation; MCP is a way to connect an AI agent to the service's data, so decide what permissions you are giving it before connecting.

## From Level Marketing's experience: write down point B before the ads

We are a marketing agency in Tashkent, 3 years old; our founder has 6 years in marketing. 25+ specialists, 200+ projects and over $700 000 of ad budgets in Meta accounts. Our process has six steps: brief and point A, strategy (plan versus actual), content, launch, optimisation, report and point B. From that order comes direct advice for an app owner.

First: before switching on ads, write point B as one event, "first payment" or "first order". If the event is not defined, both the attribution service and the report will show only the number of installs, which is not the number a business needs. Do not start with a big budget until the developer has added the event; run a small test first.

Second: keep a plan-versus-actual pair for an app too. Before the ads start, write one line with the plan for installs, paying users and their cost, and each week put the actual next to it. Without a plan nobody can say whether $62.50 per paying user is good.

Third: every figure in a report needs a source: who, from where, which event. We present the monthly report in person at the client's office, so every number must have a source underneath; let yours be the same.

Fourth: contact a person who registered within 30 minutes; in app advertising too, whoever answers a request fast has the advantage. If you need a free audit of your ads, [leave a request](/en/request/). The basics: [What is targeted advertising? A plain-language guide](/en/blog/what-is-targeted-advertising/).

## An event plan: what to ask the developer for

Before choosing an attribution service, draw up a list of events. The table below is a starting point; adapt it to your app:

| Event | Why it is needed | Is a value sent |
|---|---|---|
| Install | Source and CPI | No |
| Registration | Separate quality installs | No |
| Add to cart | Where the funnel breaks | Item price |
| First payment | Cost of a paying user | Payment amount |
| Repeat payment | Customer lifetime value | Payment amount |

The fewer events, the easier the checking. Under the official rule the cost depends on the number of measured actions, so for each event ask in advance whether it affects the price.

## When you do not need AppsFlyer

- The app is new, the budget small, one channel (for example Meta only): the Meta SDK and Firebase analytics are enough. More: [Firebase explained: Spark vs Blaze pricing, push and analytics](/en/blog/firebase-for-business/).
- There are no paid ads yet: even the free plan is described on the page as not meant for paid activities.
- The sale closes with payment on a website: then [Meta Pixel and Conversions API: 2026 setup guide and changes](/en/blog/meta-pixel-and-conversions-api/) is enough for the site.
- The app has no test version and its events are not defined: define events first.

If the app is only being created, what to expect: [AI to build a mobile app: mock-ups, no-code and real limits](/en/blog/ai-mobile-app-builder/).

## Questions for your developer

1. Which attribution SDK is installed and why that one?
2. Which events are sent: registration, cart, payment? Does the payment amount go with the event?
3. Are events named the same on Android and iOS?
4. Is OneLink or an equivalent set up, and what happens if the person does not have the app?
5. What data do we get if an iOS user did not give permission?
6. In whose name is the account registered and who can access it?
7. Are events sent back to the ad account (postback)?

## Cost per install versus cost per paying user (illustrative example)

Illustrative example: $500 spent on each of two channels.

| Metric | Channel A | Channel B |
|---|---|---|
| Spend | $500 | $500 |
| Installs | 400 | 200 |
| Cost per install (CPI) | $1.25 | $2.50 |
| Paying users | 8 | 10 |
| Payer rate | 2% | 5% |
| Cost per paying user | $62.50 | $50.00 |

Judged by CPI alone, channel A is half the price. Judged by cost per paying user, B is cheaper. The numbers are not real and show the logic; the practical conclusion is that if attribution does not tie the payment event to the source, you will grow the wrong channel. What to compare the cost with: the margin on the average payment minus the cost of a paying user must be positive. Budget planning: [Paid ads cost in Uzbekistan in 2026 and how to plan a budget](/en/blog/paid-ads-cost-in-uzbekistan/).

## Questions and answers

### Is AppsFlyer free?

The Zero plan is free, with 12,000 free conversions in the first year, but the page states it is not suitable for apps with paid activities. Current terms are on appsflyer.com/pricing.

### How is AppsFlyer different from Firebase?

Firebase is Google's app platform: analytics, push and more. AppsFlyer specialises in identifying the ad source. A small app may be fine with Firebase.

### Who installs the AppsFlyer SDK?

The developer. The owner opens the account, draws up the event list and checks the result.

### Does AppsFlyer work in Uzbekistan?

The official pricing page has no information about Uzbekistan. Ask the sales team about sign-up and payment terms.

## Conclusion

AppsFlyer answers "who brought them", but an app that has not yet grown into it will be fine with Firebase and the Meta SDK. Choose the events first, then the service. Your ad results can be reviewed together in Level Marketing's free audit.

## More on this topic

- [Firebase explained: Spark vs Blaze pricing, push and analytics](/en/blog/firebase-for-business/)
- [Meta Pixel and Conversions API: 2026 setup guide and changes](/en/blog/meta-pixel-and-conversions-api/)
- [UTM tags: how to know where every customer came from](/en/blog/utm-tags/)
