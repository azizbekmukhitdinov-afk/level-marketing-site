---
title: GA4 funnel exploration: steps, breakdowns and drop-off pages
description: How to build a GA4 funnel exploration: defining steps, open vs closed funnels, breakdowns by device and source, and finding the page where users drop off.
date: 2026-12-01
slug: ga4-funnel-exploration
type: article
tags: GA4, Google Analytics, funnel, website analytics
key: ga4-voronka-hisoboti
rubric: target
---

Ad traffic is reaching your website but enquiries are few, so people are dropping off somewhere. The funnel exploration in GA4 shows exactly where: at which step, on which device and from which source the most people leave. This article walks through building a funnel from scratch, choosing the right settings and turning the result into a decision.

## Where the funnel lives and what it is for

GA4 has two kinds of reports: standard reports (Reports) and explorations (Explore). The funnel exploration sits in Explore and shows how users move through a sequence of steps you define. Standard reports answer "how many people visited", the funnel answers "where did they stop".

Check two things before you start:

- **Are events being collected?** The funnel is built only from events that reach GA4. Basic setup is covered in the [Google Analytics 4 basics](/en/blog/google-analytics-4-basics/) guide.
- **Data retention.** According to Google's help center, a standard GA4 property can keep event data for 2 or 14 months, and this setting affects explorations, not standard reports ([source](https://support.google.com/analytics/answer/7667196)). If it is set to 2 months, you cannot compare your funnel with last year's season. Check it in Admin and switch to 14 months.

## Defining the steps

According to Google, a funnel can have up to 10 steps, and a step condition is set with an event or a dimension value, not with metrics ([source](https://support.google.com/analytics/answer/9327974)). In practice 3–5 steps read best.

Sample funnel for a services website:

| Step | Condition | Note |
|---|---|---|
| 1. View service page | page_view, page path contains /services/ | ads send traffic here |
| 2. Start form | form_start | collected by enhanced measurement |
| 3. Lead | generate_lead or "thank you" page view | only on successful submission |

For an online store the classic chain is view_item → add_to_cart → begin_checkout → purchase. More in the article on [ecommerce analytics](/en/blog/ecommerce-analytics/).

Enhanced measurement collects form_start and form_submit events for form interactions ([source](https://support.google.com/analytics/answer/9216061)). But form_submit can fire even when the form comes back with an error, so a more reliable final step is a generate_lead event sent after the server responds, or the "thank you" page. Why intermediate steps help is covered in [micro-conversions](/en/blog/micro-conversions/).

## Open vs closed funnel

This is the setting people mix up most.

| | Closed funnel | Open funnel |
|---|---|---|
| Entry | only at step 1 | at any step |
| What it shows | people who followed the path from the start | how many people reached each step |
| When to use | checking the path from ad landing page to lead | when people reach the form from other pages too |

As Google describes it, in a closed funnel users can enter only at the first step, in an open funnel at any step ([source](https://support.google.com/analytics/answer/9327974)). To judge an ad landing page you need a closed funnel. Otherwise people who reached the form from the home page get counted, and you cannot tell how well the landing page itself works.

## "Directly" vs "indirectly", and time limits

For each step you choose how the next one follows:

- **Indirectly followed by**: other actions can happen between steps. This is right in most cases.
- **Directly followed by**: the next step must come immediately. It is a very strict condition; a single scroll event in between breaks the chain.
- **Within**: how soon after the previous step the next one must happen. For example, a lead within 30 minutes of starting the form.

One more important rule: per Google's help, only the first sequence of steps a user completes within the date range is counted. So one person will not show up as leaving two leads; the funnel counts users, not sessions.

## Breakdowns by device and source

The real power of the funnel is the breakdown. An overall funnel says "60% abandon the form"; a breakdown shows who abandons it.

The most useful breakdowns:

- **Device category**: mobile vs desktop. Most local ad traffic is mobile, so the mobile funnel is the main one.
- **Session source / medium**: Instagram, Google, Telegram. UTM tags must be set correctly here, otherwise traffic lands in "direct" or unclear sources. How to tag links is in the article on [UTM tags](/en/blog/utm-tags/).
- **Landing page**: which entry page leads to enquiries better.

Per Google's help, in a breakdown a user is attributed only to the first value that applies to them. So someone who visited first on a phone and then on a laptop is counted once. You can also compare up to 4 segments, for example "ad traffic" vs "organic".

## Finding the drop-off page

Once you see where the loss is large, look for the cause. Three tools help:

- **Next action.** You pick a dimension (such as page title) and GA4 shows the 5 most common actions after each step. If people go to the "Prices" page after starting the form, the price question was not answered before the form. Google warns that "(no next action)" does not always mean a drop-off.
- **Show elapsed time.** The average time between steps. Three minutes on a form points to too many fields or a confusing phone format.
- **Trended funnel.** The steps as a line chart over time. This is where you see conversion fall on the day the site was updated.

Once you have a likely cause, confirm it on the page: fill in the form on a phone yourself, check [website speed](/en/blog/website-speed/), look for error messages.

## Worked example (illustrative example)

A renovation services website, one month, closed funnel, broken down by device:

| Step | Mobile | Desktop |
|---|---|---|
| 1. Service page | 4,000 | 1,000 |
| 2. Form start | 600 (15%) | 200 (20%) |
| 3. Lead | 180 (30%) | 120 (60%) |
| Overall conversion | 4.5% | 12% |

At first glance it is easy to say "mobile traffic is poor quality". But the gap at step 1→2 is small (15% vs 20%); the big gap is at 2→3: on mobile only 30% of people who start the form finish it, on desktop 60%. Elapsed time is 3 minutes on mobile and 1 minute on desktop. The problem is not the traffic but the mobile form.

The check: on a phone the form has 7 fields and the phone mask makes people type +998 twice. Fields were cut to 3 and the mask fixed. If mobile form completion reaches 45%, that is 600 × 45% = 270 leads, or 90 more leads a month on the same budget. That is faster and cheaper than reworking the ads.

## Common mistakes

- **Retention set to 2 months.** Old data disappears from explorations.
- **A step that is too broad.** If step one is "any page_view", the funnel tells you nothing.
- **Treating form_submit as a lead.** Use an event fired after server confirmation.
- **No UTM tags.** The source breakdown will be empty or confusing.
- **Conclusions from small numbers.** On a step with 20 people a 10% difference may be chance. Extend the period.
- **Not reconciling GA4 with the CRM.** The funnel shows on-site behaviour, not sales. Compare lead counts with your CRM regularly.

## Questions and answers

### Is there no funnel in standard reports?

Standard reports give overall numbers. A funnel with your own steps, open or closed mode, breakdowns and next action is built with funnel exploration in Explore.

### How many steps should a funnel have?

GA4 allows up to 10, but 3–5 are enough. Every step should serve a specific decision: if removing a step would not change the decision, it is not needed.

### Is the funnel linked to Google Ads conversions?

Not directly. The funnel shows the path through the site; Google Ads conversions are for optimising ads. But using the same event (for example generate_lead) in both makes reconciliation easier; see [Google Ads conversion tracking](/en/blog/google-ads-conversion-tracking/).

### What if the GA4 interface changes?

Google updates menus and names from time to time. Setting names here follow the current help page; before you start, check the latest description in the official help center.

## Conclusion

The GA4 funnel exploration is one of the fastest ways to get more enquiries without raising the budget. Define 3–5 clear steps, use a closed funnel for ad landing pages, break it down by device and source, find the cause with next action and elapsed time, and confirm it on the page. If you want to know where your website is losing ad traffic, sign up for Level Marketing's free audit.

## More on this topic

- [Customer journey friction: where buyers drop off and why](/en/blog/customer-journey-friction/)
- [What a sales funnel is, in plain words](/en/blog/what-is-a-sales-funnel/)
- [What is conversion rate? How to calculate and improve it](/en/blog/what-is-conversion-rate/)
