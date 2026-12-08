---
title: Automated rules in Ads Manager: 5 safe rules to start with
description: Automated rules in Ads Manager for small businesses: 5 safe rules for spend, cost per lead and frequency, plus a weekly review schedule and a rule log.
date: 2026-12-08
slug: ads-manager-automated-rules
type: article
tags: paid social, meta ads, ads manager, automated rules
key: ads-manager-avtomatik-qoidalar
rubric: target
---

Opening the ad account three times a day is not a business owner's job. Not looking at all is risky too: one ad can burn half the budget over a weekend without a single lead. Automated rules in Ads Manager sit between those two extremes: the account checks itself and, when something goes wrong, notifies you or stops the ad. This article gives you five safe rules for a small budget, a review schedule and a rule log.

![What an automated rule is made of](/img/blog/illus/ads-manager-avtomatik-qoidalar-1.jpg 1200x675)

## What an automated rule is made of

An automated rule is an "if this, then do that" instruction. It lives at the ad account level and has four parts:

- **What it applies to:** campaigns, ad sets or ads — all of them or selected ones.
- **Condition:** a metric and a threshold, such as "spend is above $10" or "frequency is above 3". You also choose the period the metric is calculated for: today, last 3 days, last 7 days, lifetime.
- **Action:** turn off, turn on, send a notification only, adjust the budget or the bid.
- **Schedule:** when the rule is checked — continuously, once a day, or on the days and hours you set.

Three technical details are worth knowing up front. They are described in Meta's developer documentation ([Meta for Developers: Ad Rules](https://developers.facebook.com/docs/marketing-api/ad-rules/overview)):

1. **Conditions are joined with "and".** If a rule has three conditions, the action fires only when all three are met. If you need "or", create two separate rules.
2. **A rule also sees new ads.** A rule created for "all active ads" automatically evaluates ads added later.
3. **"Today" starts at midnight in the ad account's time zone.** If the account was opened in another time zone, "today's spend" will not reset at the hour you expect.

You will find rules under All tools → Automated rules, or under the Rules button above the campaign table. Button names may differ depending on the interface language.

## Why start with "safe" rules

A rule is not a person: it has no context. It does not know that the website was down yesterday, that the sales manager is on leave, or that a promotion starts tomorrow. So we split rules into two groups.

| Group | Action | What happens if it is wrong |
|---|---|---|
| Safe | Notification only | You get one extra email |
| Safe | Turn off in a clearly bad situation | One ad is paused for a few hours |
| Needs care | Increase budget automatically | Spend grows unchecked |
| Needs care | Turn paused items back on automatically | An ad you stopped on purpose runs again |
| Needs care | Change the bid | Delivery may drop sharply |

On a small budget, work with the safe group only for the first month. Raising the budget is a human decision: first you check the sales team's workload and lead quality. More on that in [Before you increase your ad budget](/en/blog/before-increasing-ad-budget/). Besides, a large budget change can send an ad set back into learning — we covered that in [Meta learning phase reset](/en/blog/meta-learning-phase-reset/).

## 5 safe rules for a small business

The numbers below are an **illustrative example**: a furniture shop in Tashkent, a daily budget of $20 and a target cost per lead of $3. Put in your own. How to set a target cost per lead is explained in our [cost per lead (CPL)](/en/blog/cost-per-lead-cpl-how-to-lower/) guide.

### 1. Daily spend notification

- **Applies to:** all active campaigns.
- **Condition:** today's spend is above $20.
- **Action:** notification only.
- **Schedule:** continuously.

This rule changes nothing. It simply tells you "today's plan is spent". If the daily budget is $20 and the email arrives before lunch, someone has changed a budget or launched a new campaign.

### 2. Spend ceiling: pause the campaign

- **Applies to:** all active campaigns.
- **Condition:** today's spend is above $30 (1.5 times the plan).
- **Action:** turn off the campaign and send a notification.
- **Schedule:** continuously.

This is insurance. It works on the day someone types an extra zero into the daily budget, or two people launch campaigns at the same time. Keep in mind that a rule fires at the next check, not instantly, so some money is spent in between. If you need a hard limit, also set the account spending limit in payment settings — it does not depend on rules.

### 3. Turn off an ad with no leads

- **Applies to:** all active ads.
- **Condition:** lifetime spend is above $9 (three times the target cost per lead) **and** results are below 1.
- **Action:** turn off the ad and send a notification.
- **Schedule:** once a day.

An ad that has spent the price of three leads and brought none is a clearly bad case. Here a rule does better than a person: it does not sleep on Saturdays. Do not set the threshold lower: switching off after spending the price of one lead is the [early switch-off mistake](/en/blog/when-to-turn-off-an-ad/) — the ad has not had a chance to prove itself.

### 4. Cost per lead threshold notification

- **Applies to:** all active ad sets.
- **Condition:** cost per result over the last 7 days is above $6 (twice the target) **and** spend over the last 7 days is above $15.
- **Action:** notification only.
- **Schedule:** once a day.

Why not turn it off? Because expensive leads have different causes: a tired creative, a broken form, a change of season or just a bad week. The decision needs a person. The second condition (spend) protects you from noise: a cost calculated on two leads tells you nothing yet.

### 5. Frequency notification

- **Applies to:** all active ad sets.
- **Condition:** frequency over the last 7 days is above 3.
- **Action:** notification only.
- **Schedule:** once a day.

Frequency is how many times, on average, one person has seen your ad. When it climbs, the audience has become too narrow or it is time for a new creative. The threshold depends on your niche; which values are normal is covered in our article on [ad frequency](/en/blog/ad-frequency/).

![4 settings before you create a rule](/img/blog/illus/ads-manager-avtomatik-qoidalar-2.jpg 1200x675)

## 4 settings before you create a rule

**Name.** Not "Rule 1" but "Spend > $30 — turn off campaign". In three months the list will hold ten rules, and without names nobody will understand them.

**Subscribers.** The notification should reach not only the person who created the rule but also a second person responsible for the account. If the media buyer is on holiday, someone still has to read the email.

**Time range.** "Today" is for spend ceilings. For cost per lead and frequency use at least 7 days: a one-day figure swings too much.

**Schedule.** Continuous checks are only needed for urgent rules such as the spend ceiling. Once a day is enough for the rest — otherwise the same notification keeps arriving all day and you stop reading it.

## Review schedule and rule log

Creating a rule is not the end of the job. Rules go stale: the budget changes while the threshold stays at the old number.

| When | What to check |
|---|---|
| Every week, on ad review day | Which rules fired and whether they were right; the list of ads turned off |
| When the budget or target cost changes | Recalculate every threshold |
| Every month | Delete unused and one-off rules |
| Before a promotion or holiday | Whether the spend ceiling will block the promotion budget |

One-off, date-based rules (for example, switching off holiday ads) are a separate topic, covered in [Turning off holiday ads on time](/en/blog/turning-off-holiday-ads/).

The log is a simple table; Google Sheets is enough:

| Rule name | Created | Condition | Action | Owner | Last fired |
|---|---|---|---|---|---|
| Spend > $30 — turn off campaign | 8 Dec | Today's spend > $30 | Turn off + notify | Media buyer | — |
| Ad with no leads — turn off | 8 Dec | Spend > $9 and results < 1 | Turn off + notify | Media buyer | 12 Dec, 2 ads |

Why keep a log? When several people work in one account, this is where the answer to "who turned off my ad?" lives. A new media buyer also sees on day one what automation the account runs.

![Common mistakes](/img/blog/illus/ads-manager-avtomatik-qoidalar-3.jpg 1200x675)

## Common mistakes

- **A turn-off rule with a single condition.** "Cost per result above $6 — turn off" will also kill a new ad that received one expensive lead. Always add a second condition on spend or impressions.
- **Turn-on and turn-off rules together.** One switches off, the other switches on — the ad flickers all day.
- **Too many notifications.** Ten emails a day means none of them is read. Set notifications only for situations that require action.
- **Trusting rules and never opening the account.** A rule does not see a rejected ad, a broken form or an unanswered lead. It also stays silent when the budget is not spending at all — for that case use our [Meta ads not spending](/en/blog/ad-budget-not-spending/) checklist.
- **Not updating thresholds.** The budget grew from $20 to $50, and the rule still turns the campaign off at $30.

## Questions and answers

### Do automated rules cost anything?

No. They are a built-in Ads Manager tool: no separate fee and no third-party software.

### Do I need rules on a $5–10 daily budget?

Yes, but two are enough: the spend ceiling (rule 2) and turning off an ad with no leads (rule 3). On a small budget data accumulates slowly, so for cost-per-lead rules use a 14-day period instead of 7.

### If a rule turns an ad off, can I turn it back on?

Yes, manually — like any paused ad. But first look at why it was turned off: the rule's history shows which condition fired. If you switch it on without fixing the cause, it will be off again tomorrow.

### Do rules conflict with Advantage+ and automatic budgets?

Notification rules do not. Turn-off rules need care: when a campaign budget is distributed across ad sets automatically, turning off one ad set moves its money to the others. In such a campaign, set the rule at the ad or campaign level.

## Conclusion

Automated rules in Ads Manager do not replace a media buyer; they act as a guard. Start with five rules: two watch spend, one turns off an ad with no leads, two notify you about cost per lead and frequency. Leave budget increases and turning ads back on to a person. Once a week, look at what the rules did and write it in the log. At Level Marketing, the first thing we set up in every new account is a spend ceiling and notification rules, with thresholds calculated from the target cost per lead agreed with the client.

## More on this topic

- [When to turn off an ad: 6 decision rules for your campaigns](/en/blog/when-to-turn-off-an-ad/)
- [Turning off holiday ads on time: end dates and automated rules](/en/blog/turning-off-holiday-ads/)
- [Ad frequency: how many times should one person see your ad?](/en/blog/ad-frequency/)
