---
title: Incrementality and lift tests: would the sale happen anyway?
description: What incrementality is: how holdouts, geo tests and platform lift tests show how many sales your ads really added. Formulas, methods and a worked example.
date: 2026-11-30
slug: incrementality-lift-test
type: article
tags: incrementality, lift test, ad effectiveness, attribution, paid ads
key: inkrementallik-lift-test
rubric: target
---

Incrementality is the extra result your advertising caused and that would not have happened without it: leads, sales or revenue. Ads Manager says "150 purchases", but some of them would have happened anyway: the person already knew your shop and would have come back on their own. A lift test compares a group that saw the ads with a group that did not, and measures exactly that difference. Below are the formulas, the types of test, what the platforms offer and practical methods for a small business.

## Attribution vs incrementality

The attribution question is: "Which ad gets credit for this sale?" The incrementality question is: "Without the ad, would this sale have happened?" The first splits credit; the second measures cause and effect.

Every attribution model, whether last click or [data-driven attribution](/en/blog/data-driven-attribution/), counts people who interacted with an ad and then bought. The trouble is that ads are often shown to people who are already about to buy. Retargeting, brand search and ads to existing customers show the best ROAS in the dashboard because they catch a "warm" audience. Their additional effect can still be small.

How the attribution window works, and why the dashboard overstates sales, is covered in our article on the [Meta attribution window](/en/blog/meta-attribution-window/).

## Core formulas

| Metric | Formula | What it shows |
|---|---|---|
| Control conversion rate | Control sales ÷ control group size | The "natural" rate without ads |
| Expected sales (no ads) | Test group size × control conversion rate | Sales in the test group that would happen anyway |
| Incremental sales | Test sales − expected sales | Sales the ads added |
| Lift, % | Incremental sales ÷ expected sales × 100 | How much the ads raised the result |
| iROAS | Incremental revenue ÷ ad spend | The real return |
| Cost per incremental sale | Spend ÷ incremental sales | The price of one extra customer |

The bigger the gap between dashboard ROAS and iROAS, the more "would-have-happened-anyway" sales the ads have claimed.

## Illustrative example: retargeting for an online cosmetics shop

Illustrative example. An online cosmetics shop runs Instagram retargeting to site visitors and its customer list. Monthly spend is 30 million soums and the average order is 300,000 soums. Under its attribution window, the dashboard shows 700 purchases: 210 million soums of revenue, ROAS = 7.

The shop randomly splits an audience of 200,000 people: 90% (180,000) see the ads, 10% (20,000) form a control group that sees none. The result:

| | Test group | Control group |
|---|---|---|
| Size | 180,000 | 20,000 |
| Purchases (site and CRM) | 1,080 | 100 |
| Conversion rate | 0.60% | 0.50% |

The maths:

- Expected purchases in the test group without ads: 180,000 × 0.50% = 900.
- Incremental purchases: 1,080 − 900 = 180.
- Lift: 180 ÷ 900 = 20%.
- Incremental revenue: 180 × 300,000 = 54 million soums.
- iROAS: 54 ÷ 30 = 1.8 (instead of 7 in the dashboard).
- At a 40% margin, incremental gross profit is 21.6 million soums, less than the 30 million spent.

Conclusion: the retargeting loses money even though the dashboard shows ROAS 7. The fix is to narrow the audience (for example, only people who added to cart in the last 7 days), cut frequency, move the freed budget to new audiences and test again. We show how to work out profit in our [ROMI article](/en/blog/how-to-calculate-romi/).

A caveat: 100 purchases in the control group is a small number, and random swings are large. In a real test the groups and duration must be big enough; otherwise a "20% lift" could really be 5% or 35%.

## Ways to measure incrementality

| Method | How it works | Who it suits | Weak spot |
|---|---|---|---|
| Platform conversion lift | The platform randomly splits the audience into test and control | Accounts with big budgets and many conversions | Limited access, minimum requirements |
| Geo test | Ads run in some regions and are switched off in similar ones | Businesses selling in several cities or districts | Regions are never identical; needs volume |
| CRM holdout | Part of the customer list gets no SMS, Telegram message or retargeting | Shops, clinics, training centres with their own list | Only for channels that work on your list |
| On/off over time | A channel is paused for 2–4 weeks and compared with the previous period | Better than nothing | Season, prices and competitors get mixed in |

### Conversion lift on Meta

Meta has conversion lift studies that randomly split the audience into test and control groups. However, Meta's developer documentation says the tool is currently limited and you need to contact a Meta representative for access ([Meta for Developers](https://developers.facebook.com/docs/marketing-api/guides/lift-studies)). In practice: open Experiments in Ads Manager and check whether a lift test option appears in your account. If it does not, geo tests and CRM holdouts remain.

### Conversion Lift in Google Ads

In Google Ads, user-based Conversion Lift runs from the Lift studies tab under Campaigns → Experiments. According to the help centre it is not available to every account, needs at least 1,000 observed conversions per month and a minimum campaign budget of 5,000 US dollars; the holdback is set between 1% and 50%, and running longer than 14 days is recommended ([Google Ads Help](https://support.google.com/google-ads/answer/12005564)). Most small accounts in Uzbekistan do not reach these thresholds.

### Geo tests and GeoLift

In a geo test, ads run in some regions and not in others, and sales are compared. Meta's open-source GeoLift package (in R) uses a synthetic control method to help choose test and control regions and to estimate the result ([GeoLift on GitHub](https://github.com/facebookincubator/GeoLift)). Its documentation recommends more than 20 geographic units and at least 25 pre-test periods. Uzbekistan has 14 top-level regions, so in practice you work with cities or districts and collect a longer history.

## A practical plan for a small business

- **1.** Pick the channel you doubt most: usually retargeting, brand search or messages to existing customers.
- **2.** Write the hypothesis down: "Without retargeting, sales will fall by no more than 20%." How to write and score hypotheses is covered in [marketing experiments](/en/blog/marketing-experiments-ice/).
- **3.** Choose the control group at random: in the CRM by the last digit of the phone number, by region, or with a platform tool. Do not put your "worst customers" in control.
- **4.** Measure the result from your CRM and till, not the dashboard: sales in both groups must be counted the same way.
- **5.** Run the test for at least one full purchase cycle, usually 2–4 weeks, and do not stop it halfway.
- **6.** Compare iROAS with your margin and decide.

## Decision rules

| Result | Interpretation | Action |
|---|---|---|
| iROAS × margin > 1 | The channel makes a profit | Raise the budget in steps and test again |
| iROAS × margin ≈ 1 | Break-even | Optimise audience, frequency and offer |
| iROAS × margin < 1 | The channel mostly claims sales that would happen anyway | Cut it, move budget to new audiences |
| Lift statistically unclear | The test was too small | Extend it or increase the control share |

This check is worth doing before scaling a budget; otherwise you risk "multiplying zero". More in [before you increase your ad budget](/en/blog/before-increasing-ad-budget/).

## Common mistakes

- **Treating dashboard ROAS as iROAS.** The dashboard attributes; it does not measure incrementality.
- **A non-random control group.** For example, Tashkent as test and the regions as control: these are two different markets.
- **Changing things during the test.** A price change, promotion or new creative breaks the result.
- **A test that is too small.** Drawing conclusions from 20–30 sales in control means mistaking chance for a finding.
- **Testing only once.** Audiences and seasons change; re-check key channels every six months.

## Questions and answers

### What budget does a lift test need?

Platform tests have minimums (for example, a 5,000 dollar campaign budget for Google Conversion Lift). A CRM holdout or a simple geo test needs no extra budget: you simply do not show part of your ads to the control group.

### Isn't withholding ads from the control group lost sales?

Some sales may be lost in the short term. In return you learn whether a channel that costs millions of soums a year actually works. You can cap the control share at 10–20%.

### Are a lift test and an A/B test the same thing?

No. An A/B test compares two versions (which creative is better); a lift test compares "ads" with "no ads". The difference is covered in [A/B vs multivariate testing](/en/blog/ab-vs-multivariate-testing/).

### Which channel should I start with?

The one that looks best in the dashboard and works on the warmest audience: retargeting, brand search, messages to your list. The gap between report and reality is usually largest there.

## Conclusion

Incrementality answers the most honest question about advertising: did this money bring extra sales, or did it claim sales that would have happened anyway? Platform lift tests are not open to everyone, but CRM holdouts and geo tests are realistic for a small business. If you are not sure where to start testing your key channels, book a free audit with Level Marketing and we will draw up a test plan together.

## More on this topic

- [Data-driven attribution in Google Ads and GA4: how it works](/en/blog/data-driven-attribution/)
- [A/B vs multivariate testing: which to use and when](/en/blog/ab-vs-multivariate-testing/)
- [ROMI: is your marketing paying off, and how to calculate it](/en/blog/how-to-calculate-romi/)
