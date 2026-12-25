---
title: What is bounce rate: formula and how to lower it
description: What is bounce rate: how GA4 calculates it, how it differs from engagement rate, why visitors leave, a table by page type and practical fixes for your site.
date: 2026-12-25
slug: what-is-bounce-rate
type: article
tags: bounce rate, website, GA4, analytics
key: bounce-rate-nima
rubric: target
cohort: biz
---

**Bounce rate** is the share of sessions in which someone arrives on a site and leaves without doing much. In Google Analytics 4 it is the percentage of sessions that were not engaged. A high value suggests the page did not match expectations, loaded slowly or did not show a clear next step.

## How bounce rate is calculated

According to [Google Analytics Help](https://support.google.com/analytics/answer/12195621) (as of December 2026), an engaged session in GA4 meets one of three conditions: it lasts longer than 10 seconds, has a key event, or has at least 2 page views. Bounce rate is the opposite of engagement rate:

**Bounce rate = 100% − engagement rate**

Illustrative example: if 620 of 1,000 sessions were engaged, engagement rate is 62% and bounce rate 38%.

The older Universal Analytics used a different definition (single-page sessions), so do not compare old and new figures.

## What is a normal value

There is no single norm; page type and traffic source decide.

| Page | A high figure may mean |
|---|---|
| Blog article | the reader got the answer and left |
| Product page | price, photos or delivery details are missing |
| Ad landing page | the promise does not match the page |
| Contact page | the phone call is not tracked as an event |

Compare a page with its own past period, not with other websites.

## Why visitors leave

- the page is slow on a phone;
- the first screen does not say what is offered;
- the ad says one thing and the page another;
- price and terms are hidden;
- small text and awkward buttons;
- pop-ups cover the content.

## Mobile speed and local conditions

In Uzbekistan many visits come from phones, often on mobile data. A page heavy with images and video loses people who will not wait. Compress images, remove autoplaying video and do not hide text inside pictures. Check the language too: if the ad is in Uzbek and the site only in Russian, some visitors leave at once. With both versions, send people to the one that matches the ad.

## From Level Marketing's experience: ads and pages must match

Our Tashkent team runs projects in six steps: brief and starting point, strategy, content, launch, optimisation and report. Before launch we advise opening the landing page on your own phone and walking the customer path.

Lead-form results in our Meta accounts are a reminder that not every ad needs a website. An average lead-form enquiry costs $0.49 for clinics and $1.89 in B2B and production, and in B2B a call button often beats a form. If many leave your page, send part of the traffic to a form or call for a while and compare. We can look at your page from the ad's point of view in a [free audit](/en/request/).

The test is simple: show the same audience two paths in parallel, one to the site and one to a lead form, and compare both the lead price and the share that buys.

## How to lower bounce rate

1. Find the worst page and source combinations in GA4.
2. Open the page on an ordinary phone and a slow connection.
3. Make the headline match the ad's promise.
4. Put a price range, the benefit and one button on the first screen.
5. Change one element at a time and watch for two weeks.

A [heatmap tool such as Microsoft Clarity](/en/blog/microsoft-clarity-for-business/) shows where people stop. If you have no analytics yet, start by [setting up Google Analytics 4](/en/blog/google-analytics-4-basics/).

## Measuring engagement properly

Without events the metric can mislead. Mark phone clicks, Telegram visits and form submissions as key events, so someone who called is not counted as a bounce. Filter out staff visits and bots, or the figures will be distorted.

## Example: a plan to fix one page

Illustrative case: a course page gets 2,000 sessions a month, a 68% bounce rate and 30 enquiries. First find the weak source: if Instagram ads show 75% and search 45%, the problem is probably the match between ad and page. Then rebuild the first screen with the offer from the ad, a price range, the start date and a sign-up button.

| Week | Change | What to measure |
|---|---|---|
| 1 | headline and first screen | bounce rate, button clicks |
| 2 | form cut to 3 fields | submitted enquiries |
| 3 | compressed images | load time and exits |
| 4 | reviews block | enquiry-to-sale rate |

Changing everything at once hides what helped. Judge the result together with enquiries and sales: a lower bounce rate without more enquiries has not reached the goal.

## Questions and answers

### Is a 70% bounce rate bad?
It depends on the page. It may be normal for an article and a reason to investigate on a sales page.

### Does it lower Google rankings?
There is no basis for treating it as a direct factor. What matters is that the page answers the question fully.

### Where can I see it?
You can customise GA4 reports and add the metric.

## Conclusion

Bounce rate is a signal, not a diagnosis. Set up events first, then fix pages one by one, starting with the busiest.

## More on this topic

- [Google Analytics 4 basics: setup for a small business website](/en/blog/google-analytics-4-basics/)
- [Microsoft Clarity: free heatmaps and session recordings](/en/blog/microsoft-clarity-for-business/)
- [How to grow sales with internet marketing: a map for businesses in Uzbekistan](/en/blog/internet-marketing-increase-sales/)
