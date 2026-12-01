---
title: Yandex Direct bidding strategies: choosing by goal and data
description: Maximum clicks, Maximum conversions paid per click or per conversion, manual bids: how Yandex Direct strategies work and which to choose for your data volume.
date: 2026-12-01
slug: yandex-direct-bidding-strategies
type: article
tags: yandex direct, bidding strategies, pay per conversion, search ads
key: yandex-direkt-strategiyalari
rubric: target
---

A strategy in Yandex Direct decides how much to pay for each impression and click and which result to aim for. The same campaign with the same ads can bring leads at 5 dollars or at 15, purely because of the strategy and its limits. Below we look at which strategies exist today, what data they need and how to choose the right one at each stage of an account's life.

## What a strategy is and why there is one per campaign

A strategy is a set of rules the system uses to bid in each auction. Only one strategy can run in a campaign, and it applies to every ad in that campaign. So if you have two services with very different lead costs, it is better to split them into separate campaigns: a shared strategy will average them and overfeed the cheaper service.

In its [strategy help page](https://yandex.ru/support/direct/ru/strategies/select-strategy), Yandex recommends automatic strategies over manual management and advises against frequent changes, because every restart disrupts learning. If you are new to the platform, first read [Yandex Direct in Uzbekistan: when it helps and how to start](/en/blog/yandex-direct-in-uzbekistan/).

## Strategies in the Unified Performance Campaign

| Strategy | Aims for | You pay for | What you can limit |
|---|---|---|---|
| Maximum clicks | More clicks within budget | Clicks | Weekly budget, average cost per click |
| Maximum clicks with manual bids | Clicks at your bids | Clicks | Bid per targeting condition, weekly budget |
| Maximum conversions, pay per click | More goal visits | Clicks | Budget, average cost per conversion or ad cost share (ACoS, "DRR") |
| Maximum conversions, pay per conversion | Conversions at a set price | Conversions only | Conversion price or ad cost share, budget |
| Maximum profit | Profit rather than conversion count | Depends on settings | Needs revenue data; check the conditions in the help centre |

A few rules apply on top of all strategies (per the Direct help centre):

- without bid adjustments, a bid never goes above 10% of the weekly budget;
- with pay per click, the system spends no more than 35% of the weekly budget in one day;
- the minimum weekly budget for conversion strategies is 300 roubles or 10 dollars, depending on the account currency ([help centre](https://yandex.com/support/direct/ru/strategies/average-cpa-clicks)).

## Maximum conversions: two payment models

This is the main strategy for a business that needs leads. It requires Metrica with goals on the site; setup is described in [How to set up Yandex Metrica: counter, goals and Webvisor](/en/blog/how-to-set-up-yandex-metrica/).

**Pay per click.** You pay for every click, and the system tries to get as many conversions as possible within one limit: weekly budget, average conversion cost or ad cost share. The average cost is held over a calendar week, so individual days can deviate a lot. The first week is the learning period.

**Pay per conversion.** You pay only for a reached goal. According to the [Direct help centre](https://yandex.com/support/direct/ru/strategies/average-cpa-conversions):

- the conversion price cannot exceed 50,000 roubles;
- the weekly budget must be at least 10 times the conversion price;
- conversions within 21 days after the click are charged;
- if several different goals are reached in one visit, each is charged; the same goal reached several times in one visit is charged once.

The main rule follows from this: with pay per conversion, the goal must be a real lead, not "viewed three pages". Otherwise you will faithfully pay for something that does not make money.

## How much data learning needs

The [strategy help page](https://yandex.ru/support/direct/strategies/average-cpa.html) gives a benchmark of at least 10 conversions per week. It advises judging results after 7–14 days, and changing the goal or the attribution model restarts learning.

For a small business in Tashkent, 10 leads a week per campaign is not always realistic. What to do:

- **Merge campaigns.** Two campaigns with 5 leads each learn worse than one with 10.
- **Add a more frequent goal.** For example, a click on the phone number or a Telegram link alongside the form submission. This speeds up learning but lowers quality, so watch the share of real leads.
- **Start with Maximum clicks**, collect statistics, then move to conversions.

How much data you need to compare variants is covered in detail in [Sample size for tests: how much traffic and how many leads](/en/blog/sample-size-for-tests/).

## Which strategy to choose: a table by stage

| Account stage | Conversions per week | Recommended strategy | Limit |
|---|---|---|---|
| New, no Metrica goals | 0 | Maximum clicks | Weekly budget, no strict cost per click |
| Goals exist, little data | 1–9 | Maximum conversions, pay per click | Weekly budget |
| Steady leads | 10 or more | Maximum conversions, pay per click | Average conversion cost slightly above actual |
| Strict lead cost control needed | 10 or more | Maximum conversions, pay per conversion | Conversion price = your real allowable CPL |
| Online store with revenue in Metrica | Many | Maximum conversions with ad cost share | Ad cost share |
| Narrow niche, manual control needed | Any | Maximum clicks with manual bids | Bids per targeting condition |

Calculate the allowable lead cost from your economics, not your wishes: how much you earn per customer and what share of leads reach a sale. How to do that is in [Cost per lead (CPL): what it is and how to lower it](/en/blog/cost-per-lead-cpl-how-to-lower/).

## Worked example

Illustrative example. A training centre in Tashkent sells an English course. The average order is 120 dollars, and 2 out of 10 leads buy. So one lead "brings" 24 dollars of revenue on average. The owner is willing to spend at most 30% of revenue on ads, so the allowable lead cost is about 7 dollars.

**Month 1. Maximum clicks**, weekly budget 150 dollars. The average cost per click came out at 0.30 dollars, about 500 clicks a week. The site converts at 3%, which is 15 leads a week at about 10 dollars each. Expensive, but now there is enough data.

**Month 2. Maximum conversions, pay per click**, goal = form submission, average conversion cost 9 dollars (slightly below actual, so as not to choke volume). After two weeks of learning: 17 leads a week at 8.5 dollars.

**Month 3. Pay per conversion**, conversion price 7 dollars. The weekly budget must be at least 70 dollars (10 × 7); we set 150. The system takes less traffic, but you pay only for leads: at 16 leads a week, spend is 112 dollars. The rest of the budget stays unspent, and that is normal.

Result: the cost per lead fell from 10 to 7 dollars through consecutive steps rather than one sharp switch. Had the owner immediately set pay per conversion at 5 dollars, the system would most likely have barely spent the budget.

## Common mistakes

- **An unrealistic conversion price.** Set CPA at half the actual and the strategy cuts impressions. The Direct help centre warns directly that an unreachable price and a small budget hurt results.
- **A goal that is not a lead.** "Visited the contacts page" grows easily, sales do not. Check that leads are good: see [Qualified leads: what MQL and SQL mean and how to qualify leads](/en/blog/qualified-lead/).
- **Edits every two days.** Changing the goal, the attribution or the budget sharply restarts learning.
- **Bid adjustments that ignore CPA.** A 200-rouble target with a +50% adjustment for a group means an effective target of 300 roubles, an example from the help centre itself.
- **Forgetting traffic cleaning.** A strategy does not replace negatives. How to control searches is covered in [Yandex Direct autotargeting: categories, negatives and reports](/en/blog/yandex-direct-autotargeting/).

## Questions and answers

### Which strategy should a new account start with?

If Metrica with goals is already installed, you can launch Maximum conversions paid per click with a weekly budget limit right away. If there are no goals, start with Maximum clicks and set up goals in parallel.

### Is pay per conversion always more profitable?

No. It is a way to control lead cost, but with little data or an underpriced target the campaign gets few impressions. Move to it once you have steady leads and a real allowable price.

### Why is the conversion cost above target on some days?

The strategy holds the average over a calendar week, not each day. Daily swings are normal, so judge by weeks.

### How long should I wait after changing strategy?

The help centre suggests 7–14 days. Do not decide on another change earlier than two weeks.

## Conclusion

The right strategy is not one "best" setting but a sequence: clicks to gather data, conversions paid per click for volume, pay per conversion to control price. Take each step once the data is there. If you want to check whether your current strategy fits your economics, book a free audit with Level Marketing.

## More on this topic

- [Yandex Direct in Uzbekistan: when it helps and how to start](/en/blog/yandex-direct-in-uzbekistan/)
- [How to set up Yandex Metrica: counter, goals and Webvisor](/en/blog/how-to-set-up-yandex-metrica/)
- [What is search advertising: search and display ads explained](/en/blog/what-is-search-advertising/)
