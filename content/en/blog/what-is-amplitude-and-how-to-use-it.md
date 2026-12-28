---
title: What is Amplitude and how to use it: product analytics
description: Amplitude tracks user behaviour inside products and websites. Free plan limits, an event plan template, funnels and a worked retention example.
date: 2026-12-26
slug: what-is-amplitude-and-how-to-use-it
type: article
tags: Amplitude, product analytics, retention, events
key: amplitude-nima-va-qanday-ishlatiladi
rubric: target
cohort: biz2
---

Amplitude is an analytics service that studies what users do inside an app or website, based on events. It shows funnels, retention, cohorts and session replays. It is for teams that want to know not only who came but what they did and where they stopped.

## What Amplitude measures

The basis is an event: "signed up", "added to cart", "paid". Events carry properties such as product category or channel, and from them you build funnels, retention and segments. [Google Analytics 4](/en/blog/google-analytics-4-basics/) is also event-based, but Amplitude focuses on behaviour inside a product.

## Plans and the free limit

According to the [pricing page](https://amplitude.com/pricing) as of December 2026:

| Plan | Price | Main limit |
|---|---|---|
| Free | free | 2 million events and 10,000 session replays a month |
| Plus | from $0 | first 2 million events free, up to 70 million |
| Growth and Enterprise | custom | advanced features |

Free has unlimited user seats and needs no card; Plus requires a card. Limits change, so check before signing up. A separate programme is announced for startups with under $10M funding and fewer than 20 employees.

## How to start

1. Create an account and project.
2. Write down 8–12 events you want to measure.
3. A developer connects them via SDK or a tag manager.
4. Verify each event with a test user.
5. Build your first funnel and retention chart.
6. Review weekly and make one decision.

## Event plan template

| Event | When | Properties |
|---|---|---|
| `signup_completed` | registration finished | source, city |
| `product_viewed` | product opened | category, price |
| `lead_submitted` | enquiry sent | service |
| `payment_success` | payment done | amount, method |

Name events consistently and keep a document. Do not send phone, name or passport data as properties.

## From Level Marketing's experience: numbers should lead to decisions

Level Marketing is a Tashkent agency: 3 years, 25+ specialists, 30+ brands, more than 200 projects. We work in 6 steps and present the monthly report in the client’s office. Our own CRM has an AI assistant that checks sales call quality and reminds the team about leads with no call.

The lesson: analytics is more than charts. In our Meta lead-form accounts the average lead cost is $0.39 for electronics stores and $2.02 for real estate (not website events). Only internal events show what happens after a cheap enquiry. To plan measurement together, [request a free audit](/en/request/).

We aim to reply to a lead within 30 minutes, so it helps to record "enquiry received" and "first call made" separately: the gap between them shows how speed affects sales. Remove any chart nobody uses to decide.

## A funnel example

Illustrative example: 1,000 people open the app, 400 view a product, 100 add to cart, 30 pay: 3% overall. View to cart is 25%, cart to payment 30%. Lifting the last step to 45% gives 45 orders, 15 more. At a 200,000-soum average order that is 3,000,000 soums extra.

## What retention shows

Retention is the share of users who return after a set time. Watch day 1, 7 and 30 separately. Comparing cohorts by channel may show that cheap ads bring people who never come back. See [cohort analysis](/en/blog/cohort-analysis/).

## Who needs it

Useful for an app, subscription service or online store whose team makes decisions weekly. A simple brochure site can live with Google Analytics. Without someone to connect events the tool stays empty. Ask which decision you track, who maintains events and who reads the report.

## Data and privacy

Check personal-data legal requirements with a lawyer, obtain consent and avoid unnecessary fields. Check in the contract where data is stored.

## A first-month plan

Week one: connect only the core path. Week two: verify events and fix duplicates and names. Week three: put one funnel and one retention chart on a dashboard. Week four: plan one change for the weakest step and watch it. If the event list grows, write which question each event answers and delete those without an answer. Describe the table so a new employee understands it.

## Common mistakes

| Mistake | Effect | Fix |
|---|---|---|
| Every click becomes an event | much data, little meaning | only decision-related events |
| Different names for one action | it splits in two | one naming rule |
| Test traffic mixed in | wrong conversion | a separate test project |
| No owner | broken events go unnoticed | monthly check |

Re-test core events after each app release: a renamed button can silently stop tracking. A sharp drop on a chart is often a measurement problem, so keep a dated change log.

## Alternatives

If you only need site traffic, Google Analytics 4 is enough. Heatmap and session tools show on-page behaviour. A very small project can answer first questions from its CRM and a spreadsheet. Add a complex tool when a question cannot be answered without it.

## Questions and answers

### Is Amplitude free?
There is a Free plan up to 2 million events a month.

### How is it different from Google Analytics?
It goes deeper into product behaviour and retention.

### Do I need a developer?
Usually, to connect events.

### Does a small business need it?
With an app or subscription, yes; a simple site does not have to.

## Conclusion

Amplitude shows the user path through events. Write the event plan first, then connect. A [free audit](/en/request/) can help link measurement to marketing.

## More on this topic

- [Google Analytics 4 basics: setup for a small business website](/en/blog/google-analytics-4-basics/)
- [Cohort analysis: a customer retention table in Google Sheets](/en/blog/cohort-analysis/)
- [Google Tag Manager basics: tags, triggers and clean setup](/en/blog/google-tag-manager-basics/)
