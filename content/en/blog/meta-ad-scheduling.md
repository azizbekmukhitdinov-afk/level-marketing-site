---
title: Meta ad scheduling: should you switch your ads off at night?
description: Running Meta ads by the hour: the lifetime budget rule, how to set a schedule, and when to switch ads off at night based on your sales team's hours, and when to keep them on.
date: 2026-12-01
slug: meta-ad-scheduling
type: article
tags: meta ads, paid social, ad budget, leads
key: meta-reklama-jadvali
rubric: target
---

Business owners often ask the same question: "Our sales reps work from 9:00 to 19:00, so why pay for ads at night?" Meta lets you show ads only during chosen hours, but it doesn't always pay off. Here is how scheduling works, what its limits are, and when switching ads off at night really makes sense, with numbers.

## What ad scheduling is

Ad scheduling (dayparting) is a setting that shows an ad set only on certain days and at certain hours. For example, Monday to Saturday, from 08:00 to 22:00. Outside those hours the ads don't run and no money is spent.

Meta's technical documentation sets out three important rules ([Meta for Developers: pacing and scheduling](https://developers.facebook.com/documentation/ads-commerce/marketing-api/bidding/overview/pacing-and-scheduling)):

- scheduling works **only with a lifetime budget**, not a daily budget;
- time blocks are whole hours, at least one hour long;
- the schedule follows the **audience's time zone**, not the ad account's.

Uzbekistan uses a single time zone, so for a domestic audience the last rule causes no trouble. But if you advertise to Uzbeks living in Russia or Korea, "09:00" starts in each country's local time and may not match your reps' working hours.

## How to set it up

1. At ad set level choose a lifetime budget and set start and end dates.
2. In the scheduling section switch on the option to run ads on a schedule.
3. Mark the days and hours in the grid.
4. Check the time zone choice: the viewer's time or the account's time.

Interface labels change often, so check the exact path in Ads Manager itself. The key point: an ad set with a daily budget does not show this option at all.

## Why switching off at night isn't always right

Turning ads off at night seems logical: "nobody will answer, so the money is wasted." But it ignores three things.

**The evening is the busiest time.** Many people scroll their phones after work and family duties, between 21:00 and 00:00. If your ads stop at 19:00, you lose exactly those hours.

**A lead form can wait.** Someone who fills in a form doesn't expect an instant reply; a call the next morning is usually fine. Someone who sends a message expects a live conversation, so the two formats need different decisions.

**Fewer hours means less data.** A schedule cuts delivery time, and the algorithm learns from the number of results. On a small budget this can push the ad set into the state described in [Learning limited in Meta ads: why results are unstable](/en/blog/meta-learning-limited/). Competition in the auction can also be tighter in narrow time windows, which can raise the cost of impressions.

## Decision table: format versus your team's hours

| Ad format | Reps work days only | Reps work until 22:00–23:00 | Replies around the clock (bot + on-call rep) |
|---|---|---|---|
| Lead form | Test switching off 01:00–07:00, keep the rest | Keep 24/7 | 24/7 |
| Direct / WhatsApp messages | Switch off 23:00–08:00 or keep with an auto-reply | Switch off 00:00–08:00 | 24/7 |
| Call button | Working hours only | Working hours only | Working hours only |
| Website order | 24/7 | 24/7 | 24/7 |

The call button is the one case where a schedule is almost always needed: an unanswered call is wasted money and an annoyed customer. With online orders through a website, a night-time purchase is still a purchase, so there is no reason to switch it off.

## Deciding with data

Look at your own numbers instead of guessing. In Ads Manager the Breakdown menu has a time breakdown (by hour, in the viewer's time zone). But it only shows leads in the ad account. The real question is different: **how well do night leads turn into sales?** To answer it, save the time each lead arrives in your CRM, and at the end of the month split leads into three groups: daytime, evening and night.

### Illustrative example

The figures below are an illustrative example. A training centre spends 6,000,000 soums a month on a lead form campaign; reps work 09:00–19:00.

| Time window | Budget, soums | Leads | Cost per lead, soums | Came to a trial lesson | Sales | Cost per sale, soums |
|---|---|---|---|---|---|---|
| 07:00–19:00 | 3,000,000 | 100 | 30,000 | 30 | 12 | 250,000 |
| 19:00–01:00 | 2,100,000 | 84 | 25,000 | 21 | 8 | 262,500 |
| 01:00–07:00 | 900,000 | 30 | 30,000 | 3 | 1 | 900,000 |

The conclusion: evening leads are cheaper and the cost per sale is almost the same as in the daytime, so switching them off would be a mistake. Night leads between 01:00 and 07:00 make a sale more than three times as expensive. It makes sense to switch off those hours and move the 900,000 soums to daytime and evening. Don't rely on a single month: decide on at least 4–6 weeks of data.

If the overall cost per sale doesn't fall after you switch off the night hours, go back to the previous setting: the algorithm simply moved the same people to other hours and there was no saving. Rolling back like this is a normal part of a test, not a mistake.

One caveat: poor results from night leads are sometimes a reply problem, not an ad problem. If a night lead gets a call at 11:00, the person has already contacted someone else. Move the call to 09:00 first, then measure again. How reply speed affects sales is covered in [Lead response time: how it affects sales](/en/blog/lead-response-time/).

## Downsides of scheduling and the alternatives

The lifetime budget requirement doesn't suit everyone. You can't change the budget daily, the campaign needs an end date, and edits mid-month disrupt pacing. So there are three alternatives.

**1. Keep ads running 24/7 and manage the night flow.** Set up a night-time greeting: "Thank you! Our manager will contact you at 09:00." Dedicate the first hour of the morning to night leads. How to set up automated replies: [Automated responses in Meta Business Suite: a setup guide](/en/blog/meta-business-suite-automated-responses/).

**2. Automated rules.** Rules in Ads Manager can run on their own schedule and pause ad sets; Meta's API documentation describes running rules on a custom schedule with a PAUSE action ([Meta for Developers: schedule based rules](https://developers.facebook.com/documentation/ads-commerce/marketing-api/ad-rules/guides/scheduled-based-rules)). This keeps your daily budget, but switching ads on and off every day can make results unstable, so test it on one ad set first.

**3. Change the format.** Run a messaging campaign during the day and a lead form in the evening and at night. Night-time interest isn't lost, and your reps start the morning with a ready list.

## Common mistakes

- **Switching ads on and off by hand.** Pausing every evening and restarting every morning is easy to forget, and delivery becomes unstable.
- **Cutting the evening as well.** An ad switched off at 19:00 misses the most active audience.
- **Deciding by cost per lead in the ad account.** Night leads may be cheap, but if they don't turn into sales, they are expensive.
- **Making the schedule too narrow.** A small-budget ad set that runs 4–5 hours a day often doesn't spend at all. Check the causes in [Meta ads not spending: 6 reasons your budget isn't delivered](/en/blog/ad-budget-not-spending/).
- **Writing off leads you answered late.** They can be won back: [Winning back a customer you replied to late: 3 templates](/en/blog/win-back-customer-after-late-reply/).

## Questions and answers

### Can I schedule ads with a daily budget?

The standard scheduling feature in Ads Manager only works with a lifetime budget. With a daily budget you can pause an ad set at certain hours using automated rules, but that is a different mechanism.

### Does a schedule reset the learning phase?

Changing the schedule is a change to the ad set's settings, so don't change it often. It's better to set the schedule correctly once at the start of the campaign.

### Should I switch ads off at weekends?

Only if your reps don't work at all and you use messages or calls. For lead forms and website orders weekends often perform well, so check your CRM numbers.

### How long should I test?

At least 4 weeks, and until each time window has collected at least 20–30 leads. A conclusion drawn from less data is just noise.

## Conclusion

Switching ads off at night is a business decision, not an ad account setting. Almost always keep the evening hours, and switch off the small hours only if sales data from your CRM shows poor results. The call button is the only format where a schedule is clearly needed. If you want to know which hours your ads make money and which hours they lose it, book a free audit with Level Marketing.

## More on this topic

- [Lead response time: how it affects sales](/en/blog/lead-response-time/)
- [Learning limited in Meta ads: why results are unstable](/en/blog/meta-learning-limited/)
- [Meta ads not spending: 6 reasons your budget isn't delivered](/en/blog/ad-budget-not-spending/)
