---
title: Data-driven attribution in Google Ads and GA4: how it works
description: What data-driven attribution is: how Google Ads and GA4 split a conversion between ads, how much data the model needs and its limits in small accounts.
date: 2026-11-30
slug: data-driven-attribution
type: article
tags: attribution, google ads, google analytics 4, ad reporting, paid ads
key: data-driven-atributsiya
rubric: target
---

Data-driven attribution is a model that splits a conversion between the ad touchpoints on a customer's path using the account's own data rather than a fixed rule. Last click gives the whole lead or sale to the last ad clicked; data-driven tries to estimate how much each click actually contributed. This article explains how the model works, what is left in Google Ads and GA4, how many conversions it needs and how a small business account should use it.

## How data-driven attribution works

Someone watches a dental clinic's video on YouTube today and clicks it, searches Google for "dentist Chilanzar" tomorrow, and three days later types the clinic's name and leaves a lead through a brand search ad. Last click hands that lead entirely to brand search. YouTube and generic search look "useless", even though they are what brought the customer in.

Data-driven asks a different question: **how do the paths of people who converted differ from the paths of people who did not?** According to Google's help centre, the model compares exactly these two groups of paths and estimates how each touchpoint changes the probability of conversion ([Google Ads Help](https://support.google.com/google-ads/answer/6394265)). The GA4 description adds that the model compares users exposed to an ad with similar users who did not have that touchpoint ([GA4 Help](https://support.google.com/analytics/answer/10596866)).

Put simply: if paths with a YouTube click convert noticeably more often than paths without it, YouTube gets more credit. If brand search almost always appears at the end but barely changes the outcome, its share goes down.

## Which models remain in Google Ads and GA4

In 2023 Google removed most rule-based models. The current picture:

| Where | Available models | Key detail |
|---|---|---|
| Google Ads | Data-driven, last click | First click, linear, time decay and position-based are no longer supported ([source](https://support.google.com/google-ads/answer/6259715)) |
| GA4 | Data-driven, paid and organic last click, Google paid channels last click | The other models have not been available since November 2023 ([source](https://support.google.com/analytics/answer/10596866)) |

In Google Ads, data-driven is the default for most conversion actions and covers clicks and video engagements on Search (including Shopping), YouTube, Display and Demand Gen. In GA4 the model sees clicks from all channels, but direct visits get no credit unless the whole path is direct.

For how Meta counts results under its own rules, and why Google's model cannot see them, read our article on the [Meta attribution window](/en/blog/meta-attribution-window/).

## How much data it needs

Google's current rule: every conversion action is eligible for data-driven attribution regardless of volume. But the help centre recommends at least **200 conversions and 2,000 ad interactions** in supported networks within 30 days. With less data the model still runs; it just assigns credit from broader patterns and less precisely.

This matters for a typical service business in Uzbekistan. A clinic, training centre or furniture workshop getting 40–80 leads a month is well below that threshold. In their account, data-driven is closer to a general statistical estimate than a "smart split".

## Illustrative example: a clinic with three campaigns

Illustrative example. A dental clinic runs three Google Ads campaigns: YouTube video, generic search (queries like "implant price") and brand search. It gets 100 online leads a month on a 30 million soum budget.

| Campaign | Spend, mln soums | Leads, last click | Leads, data-driven | Cost per lead (last click) | Cost per lead (data-driven) |
|---|---|---|---|---|---|
| YouTube video | 10 | 8 | 22 | 1.25 mln | 455k |
| Generic search | 14 | 32 | 43 | 437k | 326k |
| Brand search | 6 | 60 | 35 | 100k | 171k |
| Total | 30 | 100 | 100 | 300k | 300k |

The total number of leads did not change; only the split did. Under last click, YouTube looks like it should be switched off. Under data-driven, a YouTube lead costs only a little more than average, and the video works at the start of the path. Brand search turns out not to be the "cheap star" it seemed.

One important caveat: data-driven also rests on **correlation**. It sees that people who clicked on YouTube leave leads more often, but it cannot fully answer whether they would have come anyway. Holdout and geo tests answer that question; see our article on [incrementality and lift tests](/en/blog/incrementality-lift-test/).

## Limits for a small account

- **Few conversions.** Well below 200 a month, the split can jump from week to week. Do not move budget sharply because of one month's change.
- **Google touchpoints only (in Google Ads).** An Instagram ad, a Telegram channel post or a street banner never enters the Google Ads model. If Instagram started the journey, the credit is still shared among Google campaigns.
- **Views without clicks.** GA4 works with clicks; if someone only saw a Meta ad and later searched for the brand, that ad is not on the path.
- **Online conversion is not a sale.** If your conversion is "form submitted", the model splits lead counts, not money. Without importing sales from your CRM, a junk lead is valued the same as a good one. On getting leads into a CRM, see [connecting a Meta lead form to your CRM](/en/blog/connect-meta-lead-form-to-crm/).
- **Consent and devices.** A click on a phone and a lead from a laptop are not always joined into one path.

## How to set it up and check it

- **1.** In Google Ads go to Goals → Conversions → Summary and check the attribution model of each primary conversion action. Choose "Data-driven" from the menu if needed.
- **2.** In GA4, check the reporting model and conversion window under Admin → Attribution settings. Changing them requires at least the Marketer role at property level. For general setup see [Google Analytics 4 basics](/en/blog/google-analytics-4-basics/).
- **3.** Note the date you changed the model. Campaign results in reports will shift, and that is easy to misread as "the ads got worse".
- **4.** Tag every source with UTM parameters so GA4 builds channel paths correctly. Details: [UTM tags](/en/blog/utm-tags/).
- **5.** Once a month, open the model comparison report: which campaigns gain the most "extra credit" under data-driven, and which lose it.

## Decision rules

| Conversions per month (30 days) | How to treat data-driven | What to do |
|---|---|---|
| Under 50 | The split is noisy | Keep data-driven, but decide based on CRM sales and overall cost per lead |
| 50–200 | It shows direction | Watch the trend for 2–3 months, move budget in 15–20% steps |
| 200+ with 2,000+ interactions | Meets the recommendation | You can rely on data-driven for smart bidding and budget decisions |
| Any volume, large spend | Model is not causation | Run a holdout or geo test for key channels |

## Common mistakes

- **Switching models and saying "the ads improved".** Total conversions are the same; only the split moved.
- **Adding up Google Ads and Meta numbers.** Each platform uses its own model, and one sale can show up in both. Check overall performance against your CRM and till, for example by calculating [ROAS](/en/blog/what-is-roas/) on real revenue.
- **Making micro-conversions primary.** If "phone click" and "lead" carry the same weight, the model and bidding drift towards cheap actions.
- **Switching off brand search.** Even if data-driven lowered its share, that does not mean it is unnecessary. Only a test settles that.

## Questions and answers

### Does data-driven attribution cost extra?

No, it is a standard feature in Google Ads and GA4. There is no extra charge, but its value depends on how much data you have.

### With 30 leads a month, should I go back to last click?

Not necessarily. At low volume both models are imprecise. What matters is deciding on CRM sales, overall cost per lead and trends over time rather than one model's numbers.

### Does data-driven count Instagram ads?

In the Google Ads model, no: it only sees touchpoints on Google networks. In GA4 a visit from an Instagram click enters the path if the link is UTM-tagged. An ad that was only seen is not counted.

### How long does the model take to "learn"?

There is no fixed period; it depends on data volume. A practical rule: after a model change, wait at least one full decision cycle in your niche before drawing conclusions.

## Conclusion

Data-driven attribution is fairer than last click, especially to video and generic search that work early in the path. But it only sees clicks Google knows about, is imprecise on small data and does not prove cause and effect. Use it as a direction signal and confirm decisions with CRM sales and tests. If you want to check that attribution and conversions are set up correctly in your account, book a free audit with Level Marketing and we will look together at where the numbers mislead.

## More on this topic

- [Incrementality and lift tests: would the sale happen anyway?](/en/blog/incrementality-lift-test/)
- [Meta attribution window: how to read results in your report](/en/blog/meta-attribution-window/)
- [Google Analytics 4 basics: setup for a small business website](/en/blog/google-analytics-4-basics/)
