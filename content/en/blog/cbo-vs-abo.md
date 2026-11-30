---
title: CBO vs ABO: campaign budget or ad set budget in Meta
description: Advantage campaign budget (CBO) or ad set budget (ABO) in Meta: decision rules for testing and scaling, ad set spend limits and the most common mistakes.
date: 2026-12-01
slug: cbo-vs-abo
type: article
tags: paid social, meta ads, campaign budget, optimisation
key: cbo-yoki-abo
rubric: target
---

Every Meta campaign needs a decision about where the budget lives: at campaign level (CBO, now called Advantage campaign budget) or on each ad set (ABO). There is plenty of debate around this choice, but in practice it comes down to one question: do you want the algorithm to allocate the money, or do you need control over each ad set? Below we explain how both options work, when to use which, and how to apply spend limits without breaking optimisation.

## How CBO and ABO work

**CBO (Advantage campaign budget).** You set one budget for the campaign, and Meta distributes it across ad sets in real time, towards where it predicts more results ([Meta developer docs](https://developers.facebook.com/docs/marketing-api/bidding/guides/advantage-campaign-budget)). All ad sets in such a campaign share one bid strategy.

**ABO (ad set budget).** Each ad set has its own budget, and the system spends it within that ad set. You decide how much money each audience or each test receives.

**The middle option.** With ad set budgets, Meta offers ad set budget sharing: up to 20% of an ad set's budget can move to other ad sets in the same campaign when they have better opportunities. It works only with daily budgets and is switched on when the campaign is created ([Meta developer docs](https://developers.facebook.com/documentation/ads-commerce/marketing-api/bidding/guides/adset-budget-sharing)).

Common to both: a daily budget is not a hard ceiling for each day. On good days Meta may spend more than the daily budget (currently up to 75% more), but over a week spend stays within seven times the daily budget. The rules are in the help article [About daily budgets](https://www.facebook.com/business/help/190490051321426); check the current figures there, as they have changed before.

## The key thing to understand about CBO

CBO does not split the budget evenly. With three ad sets, it is perfectly normal for one to get 70% of the money, the second 25% and the third 5%. That is not a bug: the algorithm puts money where it predicts the cheapest result for the chosen event.

Two consequences follow:

- **An ad set that got almost no money is not necessarily bad.** It simply hasn't had a chance to show what it can do. You can't conclude "this audience doesn't work" from 10,000 soums of spend.
- **Cheaper does not mean better.** CBO optimises the cost of the event in Ads Manager, not lead quality. If one ad set produces cheap but empty leads, CBO will happily give it the entire budget. So quality still has to be checked in your CRM.

## When to use ABO and when to use CBO

| Situation | What to choose | Why |
|---|---|---|
| Testing new creatives or audiences on equal terms | ABO | Every variant gets the same budget and a fair chance |
| New account, little data | ABO, 1–2 ad sets | Less risk of the algorithm locking onto a lucky early leader |
| Scaling proven ad sets | CBO | The algorithm moves money to the best ad set during the day |
| Ad sets of very different sizes (broad + retargeting) | Separate campaigns or ABO | In CBO a small warm audience often gets almost no budget |
| Fixed budget per region or product | ABO or separate campaigns | You need to control spend by line for reporting |
| One ad set in the campaign | Doesn't matter | There is nothing to distribute; pick what is convenient |

The short rule we use: **test in ABO, scale in CBO**. And if your budget is small and you have one ad set, the CBO-versus-ABO debate stops mattering — the structure we described in [Meta ads account structure](/en/blog/meta-ads-account-structure/) matters more.

## Ad set spend limits in CBO

In a campaign with Advantage campaign budget you can give an ad set a minimum and a maximum spend. How it works:

- **The minimum** is a target, not a guarantee. Meta tries to spend that amount but is not obliged to.
- **The maximum** is a ceiling the ad set will not spend above.
- Limits work as an average over the period, so spend on individual days can differ.

When limits help:

- **A maximum on retargeting**, so a small audience doesn't get an excessive frequency.
- **A minimum on a new ad set** that you added to a running campaign and want to give a chance.
- **A maximum on an ad set with cheap but low-quality leads**, while you fix the form.

When limits hurt: if every ad set has both a minimum and a maximum, you have effectively built ABO the hard way. The algorithm has no freedom left, and you lose the point of CBO. Meta ads specialist Jon Loomer also warns that combining a minimum and a maximum heavily restricts the algorithm ([Jon Loomer](https://www.jonloomer.com/qvt/ad-set-spend-limits-and-cbo/)). Apply limits selectively, to one or two ad sets.

## Testing and scaling: a working process

**1. Test (ABO).** A separate campaign with 2–4 ad sets or creatives on equal budgets. It runs until each one has enough results to draw a conclusion; how many that is, we calculate in [Sample size for tests](/en/blog/sample-size-for-tests/). The full method is in [A/B testing ad creatives](/en/blog/ab-testing-ad-creatives/).

**2. Selection.** Pick the winner by cost per qualified lead or per sale from your CRM, not only by cost per result in Ads Manager.

**3. Move to the main campaign (CBO or one large ad set).** The winning creative is added to the main campaign; the losers are switched off.

**4. Budget growth.** Meta treats a significant budget change as a significant edit that can send an ad set back into learning ([Meta Business Help](https://www.facebook.com/business/help/269269737396981)). So we raise budgets in steps — for example by 15–20% every few days — and watch whether cost per result holds. Before increasing the budget, check that your sales team can cope; see [Before you increase your ad budget](/en/blog/before-increasing-ad-budget/).

## The maths: how CBO can "hide" retargeting

Illustrative example. A furniture store runs CBO at 450,000 soums a day across three ad sets: a broad audience, a lookalike audience, and retargeting to website visitors (a small audience).

| Ad set | Daily spend | Enquiries | Cost per enquiry | Sales share in CRM |
|---|---|---|---|---|
| Broad | 300,000 soums | 10 | 30,000 soums | 8% |
| Lookalike | 125,000 soums | 4 | 31,250 soums | 8% |
| Retargeting | 25,000 soums | 0.6 | 41,700 soums | 25% |

In Ads Manager, retargeting looks the worst: its enquiries cost more. But according to the CRM, its enquiries turn into sales three times as often. Cost per sale: broad — 30,000 ÷ 0.08 = 375,000 soums; retargeting — 41,700 ÷ 0.25 ≈ 167,000 soums. CBO can't see this, because it optimises for enquiries, not sales.

The fixes: move retargeting into its own campaign with its own budget, or set a minimum spend for it inside CBO. As long as sales data is not sent back to Meta, the algorithm will keep undervaluing the warm audience.

## Common mistakes

- **Switching off a CBO ad set because it spent little.** Low spend means the algorithm didn't choose it, not that it failed.
- **Mixing cold and warm audiences in one CBO** without limits. The warm audience almost always loses on volume.
- **Switching between CBO and ABO every week.** Each switch is a major change and a new round of learning.
- **Running CBO with 10 ad sets on a 200,000-soum budget.** The budget is too small for each ad set to get anything meaningful.
- **Missing that the budget isn't spending at all.** Sometimes the problem is not CBO but the bid or the audience — see [Meta ads not spending](/en/blog/ad-budget-not-spending/).

## Questions and answers

### Can I switch a running campaign from ABO to CBO?

Usually yes, in the campaign settings. But it is a major change: budget allocation shifts and the ad sets have to learn again. It is often easier to create a new CBO campaign and move your best creatives into it.

### What is the minimum budget for CBO?

There is no fixed threshold, but the logic is simple: the budget should let at least the main ad set get enough results. If you can only afford one ad set, keep one ad set — CBO changes nothing there.

### Why does CBO give almost the whole budget to one ad set?

Because the algorithm predicts the cheapest result for the chosen event there. That is expected. Step in only if your CRM shows that this ad set's cheap results are poor in quality.

### Does the bid strategy affect the CBO or ABO choice?

Yes: in CBO all ad sets use the campaign's single bid strategy. If you need different strategies for different ad sets, use ABO or separate campaigns. More in [Meta bid strategies](/en/blog/meta-bid-strategies/).

## Conclusion

ABO gives you control and fair tests; CBO gives speed and automatic reallocation of money to the best ad sets. Test in ABO, scale in CBO, use spend limits selectively, and judge results by sales, not only by cost per lead. If you want to know whether the budget in your account is allocated well, Level Marketing can run a free ad audit.

## More on this topic

- [Meta ads account structure: campaigns, ad sets and ads](/en/blog/meta-ads-account-structure/)
- [Meta bid strategies: which one should a small business pick](/en/blog/meta-bid-strategies/)
- [Learning limited in Meta ads: why results are unstable](/en/blog/meta-learning-limited/)
