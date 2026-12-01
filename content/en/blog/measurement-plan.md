---
title: Measurement plan: one page before you launch ads
description: Goals, KPIs, events, where data lives and who checks it. A one-page template for a website, Telegram and lead forms, plus a pre-launch test checklist.
date: 2026-12-01
slug: measurement-plan
type: article
tags: analytics, GA4, UTM, Telegram, lead forms
key: olchov-rejasi
rubric: target
---

Many campaigns start with "launch first, look later". A month on, it turns out the website form was never recorded as a GA4 event, leads from Telegram have no source, and half the leads in the CRM have an empty channel field. A measurement plan is a one-page document written before launch: what we measure, where, under which name, and who checks it. It takes an hour or two to write and saves a month of data.

## What a measurement plan is and why it comes before launch

A measurement plan has five layers:

1. **Goal** — what the business wants to achieve (for example, 60 course enrolments).
2. **KPIs** — the numbers that show how close we are to the goal (number of sales, cost per sale, CPL, lead-to-sale rate).
3. **Events** — which actions are recorded for each KPI (form submitted, /start pressed in the bot, call made).
4. **Where data lives** — which system stores each event (GA4, the ad account, the CRM, a spreadsheet).
5. **Who checks** — an owner for each layer and how often they check.

Why in advance? Because data that wasn't measured can't be recovered later. If UTM tags were missing on launch day, the source of the first two weeks of leads is lost for good. If the "source" field in the CRM isn't mandatory, managers won't fill it in. Fixing analytics after the fact always costs more, and it never fixes everything.

## The one-page template

Fill in this table for every campaign or line of business. The key idea is that each row runs without a break from the goal to a named person.

| Goal | KPI | Event (name) | Where it lives | Owner | Check |
|---|---|---|---|---|---|
| 60 enrolments | Sales, cost per sale | "Paid" status in the CRM | CRM | Head of sales | Weekly |
| 600 leads | CPL, lead volume | `generate_lead` (site), /start in the bot, lead form | GA4, Meta ad account, CRM | Media buyer | Daily |
| Lead quality | Lead → meeting % | "Qualified conversation" status | CRM | Head of sales | Weekly |
| Fast response | First response time | Lead created time and first call time | CRM | Admin | Daily |
| Source accuracy | % of leads with no source | `utm_source`, `utm_campaign` fields | CRM | Media buyer | Weekly |

Below the template add three more lines: naming rules (UTM values and event names), how a test lead is marked, and when the plan gets reviewed.

## For the website: GA4 events and key events

The minimum set for a website: form submission, click on the phone number, click on the Telegram or WhatsApp button. For forms it is convenient to use `generate_lead`, which Google lists among the [GA4 recommended events](https://support.google.com/analytics/answer/9267735) for lead generation. Events are easiest to set up through Google Tag Manager: [Google Tag Manager basics](/en/blog/google-tag-manager-basics/).

In GA4 an important event is marked as a [key event](https://support.google.com/analytics/answer/13965727), and a Google Ads conversion is created from it separately afterwards. Write down in the plan which events are key events; otherwise every click carries the same weight in your reports.

One more setting is often forgotten: data retention. Standard GA4 properties can choose [2 or 14 months](https://support.google.com/analytics/answer/7667196), and this setting affects explorations and funnel reports. Choose 14 months before launch, or you won't be able to compare with last year. More on setup: [Google Analytics 4 basics](/en/blog/google-analytics-4-basics/).

If you advertise on Meta, the Pixel and the Conversions API belong in the plan too: which event is sent, and how it maps to the GA4 event — see [Meta Pixel and Conversions API](/en/blog/meta-pixel-and-conversions-api/).

## For Telegram: bot and channel

Telegram has no automatic analytics like a website does, so the source has to be tagged by hand. Two main methods:

- **A start parameter for the bot.** Each ad source gets its own link, for example `t.me/your_bot?start=ig_course_december`. When a user opens the link, the bot receives the message `/start ig_course_december`. [According to Telegram's documentation](https://core.telegram.org/bots/features#deep-linking), the parameter can be up to 64 characters and may contain only Latin letters, digits, `_` and `-`. The bot writes the parameter into the CRM as the source.
- **Separate invite links for the channel.** Telegram lets admins create additional invite links besides the main one and see who joined through each ([Telegram blog](https://telegram.org/blog/autodelete-inv2)). Give each ad source its own link.

The steps inside the bot (start → share phone number → request) also go into the plan, so you can see where people drop off. More in [Telegram bot analytics](/en/blog/telegram-bot-analytics/).

## For lead forms: form → CRM

Meta lead forms are stored in the ad account, but sales happen in the CRM. Fix three things in the plan:

- **The integration method**, and within how many minutes a lead must reach the CRM. Options: [connect a Meta lead form to your CRM](/en/blog/connect-meta-lead-form-to-crm/).
- **Which fields are passed:** name, phone, form name, campaign and ad name. Without the campaign name you can't count sales by channel in the CRM.
- **Statuses:** which status a lead moves to and from, and when it counts as a sale. Definitions: [CRM lead statuses](/en/blog/crm-lead-statuses/).

UTM values for all channels come from one dictionary. Shared rules for the team: [UTM naming convention](/en/blog/utm-naming-convention/).

## Illustrative example: launching a course at a training centre

Illustrative example. A training centre is launching a new course; the goal is 60 payments in one month. The course costs 1,200,000 soums and the ad budget is 18 million soums.

Planned figures:

| Stage | Plan | Formula |
|---|---|---|
| Payments | 60 | goal |
| Lead-to-payment rate | 10% | history of the previous intake |
| Leads needed | 600 | 60 / 10% |
| Allowed CPL | 30,000 soums | 18,000,000 / 600 |
| Cost per payment | 300,000 soums | 18,000,000 / 60 |

Channels: the website (form), a Telegram bot and a Meta lead form. The plan lists an event and a source for each. In week two the CRM shows 290 leads, 70 of them with no source. Because there was a plan, the cause was found quickly: one of the bot links had no start parameter. After the fix, the share of leads without a source fell from 24% to 3%, and by the end of the month the channels could be compared by sales. Without a plan, this error would only have surfaced in the monthly report, too late.

## Pre-launch test checklist

A measurement plan only works once it has been tested. The day before launch:

- send one test lead from every channel (website, bot, lead form) and mark them "TEST";
- check that each test lead reached the CRM within the planned time and that the source fields were filled;
- check that the event appeared in the GA4 real-time report;
- confirm that the ad links carry UTM tags and the values match the dictionary;
- exclude the test leads from reports or delete them.

This takes 30–40 minutes. At Level Marketing the strategy is built as plan vs actual, and to compare actuals with the plan you have to collect them correctly from day one.

## Common mistakes

- **Measuring everything.** 40 events make a report nobody reads. One to three events per goal is enough.
- **Messy names.** `Lead`, `lead_form`, `request` — one action under three names. Names are fixed in the plan once.
- **A plan without the CRM.** You have website and ad account numbers, but no sales. The main KPI always comes from the CRM.
- **Columns with no owner.** If "who checks" is empty, a break goes unnoticed for weeks.
- **Waiting only for sales when volumes are low.** With fewer than 10 sales a month, add intermediate signals to the plan: [micro-conversions](/en/blog/micro-conversions/).

## Questions and answers

### Who should write the measurement plan?

The media buyer or marketer writes it, but the goal and KPIs are agreed with the owner, and the statuses and fields with the head of sales. One person writes it, three approve it.

### Does a small business need one?

Yes, just a shorter one. Even with one website form and one Telegram bot, the plan is 5–6 rows. In a small business every lead is expensive, and losing its source hurts more.

### When should the plan be updated?

When a new channel, a new form or a CRM change appears, and once a quarter. If an event from the old plan no longer exists, the report goes quiet and nobody notices.

### How is a measurement plan different from end-to-end analytics?

The plan is the document where you agree how to measure. End-to-end analytics is the system built on that agreement: ad → lead → deal → payment. More in [end-to-end analytics](/en/blog/end-to-end-analytics/).

## Conclusion

A measurement plan is the cheapest insurance before launching ads: goal, KPIs, events, where data lives and who owns it, on one page. Test it with test leads, and you can compare channels by sales from day one. If you want to find out where your data is getting lost today, book Level Marketing's free audit.

## More on this topic

- [Google Analytics 4 basics: setup for a small business website](/en/blog/google-analytics-4-basics/)
- [UTM tags: how to know where every customer came from](/en/blog/utm-tags/)
- [Connect a Meta lead form to your CRM: 4 ways and a checklist](/en/blog/connect-meta-lead-form-to-crm/)
