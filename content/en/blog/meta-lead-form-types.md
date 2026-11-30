---
title: Meta lead form types: More volume, Higher intent and more
description: How Meta instant form types differ: More volume, Higher intent, the review screen, SMS verification and conditional answers, and which type suits which niche.
date: 2026-12-01
slug: meta-lead-form-types
type: article
tags: lead forms, Meta Ads, instant forms, lead quality, paid social
key: lid-forma-turlari
rubric: target
---

When you create a lead form in Meta, the first thing it asks is the form type. Most people skip past that screen and keep the default. Yet this one choice changes both your cost per lead and the share of people who pick up when your sales rep calls. This article covers the form types, the extra protection settings, and decision rules for which option fits which business.

## What the form type actually changes

An instant form opens inside Facebook and Instagram, and the name and phone number are prefilled from the person's profile. That convenience cuts both ways: a lead takes two taps, but accidental taps and "just curious" taps also turn into leads.

The form type controls the amount of friction. Low friction means many cheap leads with weak intent. More friction means fewer, pricier leads from people who know what they did. There is no universally better option: the deciding number is the cost of one sale. We go deeper into that idea in [the cheap leads trap](/en/blog/cheap-leads-trap/).

## Form types at a glance

Meta's Help Center describes two main types: More volume, a form that is quick to fill out and submit on a phone, and Higher intent, which adds a step where people confirm their details before submitting ([Meta Business Help: About Instant Form Types](https://www.facebook.com/business/help/252352181957512/)). In many accounts Ads Manager also shows a third option, Rich creative, which lets you put more images and text in the intro. Its availability and name change over time, so check your own account.

| Type | What it adds | Lead volume | Intent | Best for |
|---|---|---|---|---|
| More volume | Nothing: quick to submit | Highest | Low–medium | Low-cost services, promotions, quick decisions |
| Higher intent | Review screen before submitting | Lower | Higher | Expensive purchases, many "empty" leads |
| Rich creative (if shown) | Images and longer text in the intro | Medium | Medium | Services that need explaining |

If you create forms via the API, Higher intent is switched on with the `is_optimized_for_quality` parameter ([Meta for Developers](https://developers.facebook.com/docs/marketing-api/guides/lead-ads/create/)). That detail only matters if your CRM or a developer builds the forms.

## Extra protection settings

Beyond the type, several settings affect quality. You can switch them on and off independently of the type.

### Review screen

With Higher intent, people see their name and phone number once more before submitting. If the profile holds an old number or a relative's number, this is where it gets fixed. If many of your leads have a "wrong number", this is the cheapest fix.

### Phone verification by SMS

In October 2025 Meta announced that advertisers can require prospective leads to verify their phone number by SMS ([Meta for Business news](https://www.facebook.com/business/news/more-quality-leads-this-q5-with-metas-latest-ai-enabled-updates)). It almost eliminates other people's numbers in your leads, but like any extra step it lowers volume. There is no guarantee it works the same in every country and account: look for it when you build the form, and test that the SMS actually reaches Uzbek numbers.

### Conditional answers

With conditional answers, the options for the next question depend on the previous answer: for example, first the city, then the branches in that city. Everyone sees the same questions in the same order, only the options change; the list is uploaded as a UTF-8 CSV file, and a form can hold up to 15 questions in total ([Meta Business Help: Conditional Answers](https://www.facebook.com/business/help/154286325106161)). For a clinic, car dealer or training centre with several branches this is very handy: each lead goes straight to the right branch's rep.

### Intro and completion screen

The intro is where you state the offer in one sentence. The completion screen is where you say what happens next: who will contact the person, from which number, and how soon. We cover which questions to ask separately in [lead form questions](/en/blog/lead-form-questions/).

## Which type for which business: a decision rule

To choose, you need two numbers rather than gut feeling: your average order value and the current share of good leads. The table below is a starting rule that you then check with a test.

| Situation | Start with | Why |
|---|---|---|
| Low price, quick decision (flowers, food delivery, promotions) | More volume | Volume matters; reps screen quickly |
| Mid price (courses, salons, dentistry) | Higher intent + 2–3 questions | Empty leads are costly |
| High price (real estate, furniture, cars) | Higher intent + questions + SMS (if available) | A rep's hour is expensive |
| Several branches | Any type + conditional answers | The lead lands at the right branch |
| 40%+ of leads have a "wrong number" | Higher intent, then SMS | The problem is the numbers |

If people do not want to fill in a form at all and prefer to ask questions in a chat, you may need messages rather than forms: [lead form or Direct messages](/en/blog/lead-form-or-messages/).

## A worked example

Illustrative example. A dental clinic spends 6,000,000 soums a month on ads and compares the two form types with equal budgets.

| Metric | More volume | Higher intent |
|---|---|---|
| Budget | 3,000,000 soums | 3,000,000 soums |
| Cost per lead | 20,000 soums | 30,000 soums |
| Leads | 150 | 100 |
| Reached and qualified | 45% → 67 | 75% → 75 |
| Booked appointments | 18 | 24 |
| Cost per appointment | 166,667 soums | 125,000 soums |

In Ads Manager, More volume looks better: leads are a third cheaper. But for a clinic the number that matters is the cost per booked appointment, and with Higher intent it is almost 25% lower. On top of that, the rep called 100 numbers instead of 150, which saves roughly a working day. You can only do this maths if leads land in a CRM with a status on each one: [connect a Meta lead form to your CRM](/en/blog/connect-meta-lead-form-to-crm/).

## How to test form types properly

A common mistake is to switch forms for a week and conclude that "the new one is worse". For a fair test:

1. **One variable.** Same creative, audience and budget; only the form type differs.
2. **At the same time.** Both versions run in parallel, not one after the other, or seasonality and weekdays get mixed in.
3. **Enough volume.** Draw no conclusions until each version has at least 50–100 leads.
4. **Judge by sales.** Not by cost per lead, but by cost per qualified lead, appointment or sale.
5. **Brief the sales team.** Reps should set lead statuses by the same criteria, or "quality" becomes subjective.

## Common mistakes

- **Using the form to fix something else.** If leads get a call back after 3 hours, no form type will help. Fix your [lead response time](/en/blog/lead-response-time/) first.
- **Turning on every protection at once.** Higher intent, SMS and 5 questions together and leads nearly stop, leaving the algorithm nothing to learn from. Add one setting at a time.
- **An empty completion screen.** If people don't know who will call, they won't answer an unknown number.
- **Trying to edit an old form.** A published form can't be changed; you usually duplicate it and create a new one. To keep tests readable, name forms with a date and type, such as "Dent_HI_2026-12".

## Questions and answers

### Is Higher intent always better?

No. For a cheap product bought on impulse, the extra step may cut more leads than it should. If 70–80% of your current leads are already qualified, staying with More volume makes sense.

### Does SMS verification work in Uzbekistan?

It can't be guaranteed: availability may differ by country and account. Before switching it on, create a test form and check that the code reaches your Uzbek number.

### Can I change the form type in a running ad?

You can't edit the form itself; you create a new one and attach it to the ad. That counts as a significant edit and may send the ad set back into the learning phase, so do it once and during low-spend hours.

### How many days should a test run?

Lead count matters more than days. On a small budget it can take 2–3 weeks. Once each version has at least 50 leads with statuses in your CRM, you can draw conclusions.

## Conclusion

The form type is the smallest and most overlooked setting in your ads. The default More volume brings cheap leads, while Higher intent, SMS verification and conditional answers save your reps' time and can lower your cost per sale. What suits you is decided by the cost of one sale, not the cost of one lead. If you get plenty of leads but few sales, book a free audit with Level Marketing: we'll review your ad account and forms and show where quality is lost.

## More on this topic

- [Lead form questions: using the form to filter out junk leads](/en/blog/lead-form-questions/)
- [Leads don't answer the phone: 7 reasons for "empty" leads and what to do](/en/blog/leads-dont-answer-the-phone/)
- [Lead form or Direct messages: which brings more sales](/en/blog/lead-form-or-messages/)
