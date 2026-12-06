---
title: Turning off holiday ads on time: end dates and automated rules
description: How to turn off holiday ads on time: ad set end dates, automated rules in Meta Ads Manager, a date table and a 10-point post-holiday checklist.
date: 2026-12-06
slug: turning-off-holiday-ads
type: article
tags: paid social, meta ads, holidays, automated rules
key: bayram-reklamasini-ochirish
rubric: target
---

On 5 January a customer sees an ad saying "discount until 31 December" and sends a message. The manager replies that the offer is over. The money is spent and the customer leaves annoyed. Turning off holiday ads on time matters as much as launching them, yet it is usually nobody's job. This article covers three ways to set the switch-off in advance, a date table and a checklist for after the holidays.

![Why turning off holiday ads is a separate task](/img/blog/illus/bayram-reklamasini-ochirish-1.jpg 1200x675)

## Why turning off holiday ads is a separate task

A normal ad gets switched off when it stops performing: the cost per lead climbs, so you pause it. A holiday ad is different. Its numbers may look fine while **the promise inside it has expired**. The algorithm cannot tell: clicks and leads keep coming, and that is all it sees.

An expired holiday ad costs you three things:

- **Trust.** The customer asks for the price in the ad and is quoted another one. To them it feels like a trick.
- **Budget.** You pay for people who came for the offer and will not buy without it.
- **Manager time.** Every conversation starts with "sorry, that offer has ended".

On top of that, the team is off during the holidays. Nobody will remember to pause an ad by hand on the night of 1 January. So the switch-off date should be set on the day the ad goes live. Rules for pausing an ad because of poor results are a different topic, covered in [When to turn off an ad: 6 decision rules for your campaigns](/en/blog/when-to-turn-off-an-ad/).

## What goes stale: 6 places

Checking Ads Manager alone is not enough. Holiday wording lives in at least six places.

| Where | What goes stale | Who turns it off |
|---|---|---|
| Ads in Ads Manager | Offer deadline, greeting, holiday price | Media buyer |
| Posts boosted from the Instagram app | A holiday post keeps running as an ad | SMM manager |
| Lead form and welcome message | A headline like "Request the New Year price" | Media buyer |
| Saved replies and auto-reply | The "offer until 31 December" template | Sales team |
| Profile: bio, pinned post, Story highlights | Offer deadline and holiday opening hours | SMM manager |
| Telegram channel and bot | Pinned message, the offer button in the bot | Channel admin |

Special hours on maps and auto-replies are covered separately in [Holiday opening hours: maps, posts and auto-reply templates](/en/blog/holiday-opening-hours-posts/).

## Method 1: a separate ad set with an end date

In Meta, the schedule is set at ad set level: a start and an end date and time. When the end time arrives the ad set stops by itself, with no button to press.

The steps:

1. Separate holiday creatives from always-on ads by giving them their own ad set.
2. Set an end date and time on that ad set.
3. Leave the always-on ad set alone so it keeps running after the holidays.

Two things to watch.

**Leave a buffer.** If the offer ends on 31 December at 20:00, stop the ad at 14:00–15:00 that day. Someone who submits a form still needs a reply, and time to come in. With delivery the buffer is larger: count back from the last day you accept orders.

**Splitting ad sets is costly on a small budget.** The budget is halved, each ad set gets fewer results and delivery may become unstable. Which edits restart learning is explained in [Meta learning phase reset: which edits restart it, how to edit](/en/blog/meta-learning-phase-reset/). With a few dollars a day it is easier to add the holiday creative to an existing ad set and switch it off with method 3.

## Method 2: an end time on the ad itself

In some campaigns a schedule can be set for a single ad. Meta's technical documentation lists a start and end time at ad level, with a condition: the parameter is available only for sales and app promotion campaigns, and without an end time the ad runs on the campaign's schedule ([Meta for Developers: Ad](https://developers.facebook.com/docs/marketing-api/reference/adgroup)).

In practice:

- an online shop selling through its website can give a holiday ad its own end time inside a sales campaign;
- in lead form or Direct message campaigns the option may be missing, so use method 1 or 3.

The Ads Manager interface changes often. If you see no schedule block in the ad settings, it is not available for your campaign type.

![Method 3: an automated rule](/img/blog/illus/bayram-reklamasini-ochirish-2.jpg 1200x675)

## Method 3: an automated rule

Automated rules are a built-in Ads Manager tool. A rule checks campaigns, ad sets or ads on a schedule and, when the condition is met, takes the action you chose: turns the item off, turns it on or sends a notification. There are three check schedules: continuous (usually about every 30 minutes), daily, or custom days and hours ([Social Media Examiner](https://www.socialmediaexaminer.com/how-to-use-facebook-automated-rules-to-manage-facebook-ad-costs/)).

A rule for holiday ads is built like this:

1. **Add a tag to the name.** Put the same marker in the name of every holiday ad, for example `NY27`. If you have no naming system yet, apply the approach from [UTM naming convention: one dictionary for the whole team](/en/blog/utm-naming-convention/) to ad names too.
2. **What the rule applies to.** Active ads whose name contains `NY27`.
3. **Action.** Turn off the ad and send you a notification.
4. **Schedule.** Custom: the weekday and hour you need.
5. **Name the rule:** "Turn off NY27, 31 Dec". A month later you will still know why it exists.

The advantage is that one rule finds the ads even when they sit in different campaigns and ad sets.

There are limits as well:

- A custom schedule works by **weekday**, not by date. Once the rule has fired, turn the rule itself off or it will repeat every week.
- The rule only finds ads with the tag in the name. One untagged ad keeps running.
- Posts boosted from the Instagram app may not be covered, so check them separately.

That is why a rule does not replace the manual check after the holidays.

## Which method to choose

| Situation | Method |
|---|---|
| The holiday has its own budget and its own ad set | Method 1: end date |
| Sales campaign, always-on and holiday ads in one ad set | Method 2: ad end time |
| Lead or message campaign, small budget, everything in one ad set | Method 3: tag and automated rule |
| Ads are spread across several campaigns | Method 3 |
| A post boosted from Instagram | Boost duration shorter than the offer |

Whichever method you pick, add a calendar reminder and write down who is responsible. Automation can fail, and a reminder takes a minute.

## Date table: an illustrative example

The table below is an illustrative example. A furniture shop in Tashkent runs an offer: "order by 31 December and installation is free". The measurer makes home visits until 30 December.

| What | When it turns off | How |
|---|---|---|
| Offer ads (lead form) | 29 December, 18:00 | Automated rule, tag `NY27` |
| Greeting video (reach) | 2 January, 23:00 | Ad set end date |
| Boosted offer post | 29 December | Boost runs until 29 December |
| Offer headline in the lead form | 29 December | The offer form is used only in offer ads |
| "Offer" saved reply | Evening of 31 December | Head of sales |
| Bio and pinned post | 3 January | SMM manager, calendar reminder |
| Always-on ads | Stay on | — |

Note that the offer ads stop two days before the offer ends, because the measurer makes no visits after 30 December. A lead that arrives on 30 December cannot be given what the ad promised.

When you set the dates, take official days off into account. In Uzbekistan the additional days off are usually announced by decree at the end of December; according to Daryo, the calendar this time points to four days off in a row, from 31 December to 3 January ([Daryo, 3 December 2026](https://daryo.uz/2026/12/03/ozbekistonda-dekabrda-necha-kun-qoshimcha-dam-olinadi/)). That makes 4 January the day the team is back and runs the check.

## Post-holiday checklist

The morning of the first working day, 20 minutes:

1. Filter by "active" in Ads Manager: are any ads with the holiday tag still on?
2. Do any untagged ads contain holiday text or holiday footage? Open each one in preview.
3. Have the boosted posts in the Instagram app stopped?
4. Lead forms: is an offer deadline left in the headline or description?
5. Are the welcome text and suggested questions in message campaigns updated?
6. Are saved replies and auto-replies in Direct and Telegram back to normal?
7. Is the offer removed from the bio, pinned post and Story highlights?
8. Are the pinned message in the Telegram channel and the offer button in the bot removed?
9. Has the automated rule fired? If so, turn the rule itself off.
10. Are the results of the holiday creatives logged: what worked and what to repeat next year?

The last point makes the next holiday easier to prepare. How to work out whether the offer itself made a profit is covered in [Holiday campaign analysis: revenue grew, but did profit?](/en/blog/holiday-campaign-post-analysis/).

![Common mistakes](/img/blog/illus/bayram-reklamasini-ochirish-3.jpg 1200x675)

## Common mistakes

- **Turning off the whole campaign.** Always-on ads stop together with the holiday ad, and leads drop to zero in the first week of January. Turn off the holiday ads only.
- **Writing holiday text into an always-on ad.** Add "New Year discount" to an ad that performs well and you will have to edit it again afterwards. Create a separate ad for the holiday.
- **Setting the end time equal to the end of the offer.** You will not manage to serve the leads from the final hour.
- **Checking Ads Manager only.** Boosted posts, forms and saved replies get forgotten.
- **Nobody is responsible.** "Someone will turn it off" is not a plan. Every row in the table needs a name next to it.

## Questions and answers

### When should a greeting ad be turned off?

On the holiday itself or the day after. A greeting shown three days later looks careless. For a New Year greeting, the evening of 2 January is a sensible limit.

### Can a holiday ad be reused next year?

The creative can, as long as it shows no year and no old price. That is a good reason to keep the year out of the frame in a holiday video. The ad itself is better created again, with a new name, tag and end date.

### Will turning off a holiday ad hurt the always-on ads?

Not if the holiday ads sit in their own ad set. If they share an ad set, impressions move to the remaining ads and results may fluctuate for a few days. Do not change the budget or the audience during that time.

### What happens if the automated rule does not fire?

Nothing warns you and the ad keeps running. So add a notification to the rule: if no email arrives at the set time, you check the account by hand.

## Conclusion

The switch-off date for a holiday ad is set on the day it launches. Give a separate ad set an end date, use the ad's own end time in a sales campaign, and in other cases tag the ad name and create an automated rule. Then, on the first working day, go through the account by hand with the ten-point list. At Level Marketing we write the switch-off dates for holiday ads into the media plan and review the account against this list after the holidays.

## More on this topic

- [December ad budget: a 5-step plan for the holiday season](/en/blog/december-ad-budget/)
- [When to turn off an ad: 6 decision rules for your campaigns](/en/blog/when-to-turn-off-an-ad/)
- [Meta ad scheduling: should you switch your ads off at night?](/en/blog/meta-ad-scheduling/)
