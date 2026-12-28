---
title: Microsoft Clarity: free heatmaps and session recordings
description: What Microsoft Clarity is, whether it is really free, how to install it on Tilda and WordPress, and how 10 recordings show why ad leads drop off a landing page.
date: 2026-12-12
slug: microsoft-clarity-for-business
type: article
tags: microsoft clarity, heatmap, session recording, conversion, landing page
key: microsoft-clarity-biznes-uchun
rubric: target
---

Microsoft Clarity is Microsoft's service for analysing visitor behaviour on a website: it shows page heatmaps and recordings of a visitor's screen (session recordings). The official page calls it "Free forever", with no limits on traffic. For a media buyer the value is plain: you see exactly where the person your ad brought leaves the landing page.

## What Microsoft Clarity is and whether it is free

Microsoft Clarity is a free service at clarity.microsoft.com. The official FAQ describes the pricing model like this: free forever, no traffic limits and no pressure to upgrade; the number of sites is not limited and data is shown without sampling, meaning all traffic is counted (as of December 2026).

The main features are heatmaps (click map, scroll map, area map), session recordings, filters and segments, GA4 integration and Copilot, an AI assistant. The Clarity script is open source (the code is on GitHub), and the documentation is at learn.microsoft.com/clarity.

## Microsoft Clarity login and sign-up

For Microsoft Clarity login open clarity.microsoft.com and sign in; the accepted accounts are shown on the sign-in page. Then create a project and enter your site address. The project gets its own identifier (the Microsoft Clarity id), which sits in the code you put on the site and ties the data to your site.

## Does Clarity slow a site down

The official FAQ says Clarity does not impede site performance. Still, check speed after installing: compare the metrics from [Website speed: how a slow page wastes your ad leads](/en/blog/website-speed/) before and after. Any extra script makes the page a little heavier.

## Installation: Tilda, WordPress and GTM

The general order: create a project, take the Clarity tracking code, paste it into the site's `<head>`, then verify the installation (Verify).

| Platform | How to install |
|---|---|
| WordPress | An official integration exists (the WordPress section of the Clarity docs) |
| Google Tag Manager | The docs list GTM support: create a Custom HTML tag |
| Tilda | We did not see it in the official list; paste the code in the site settings under the "HTML code" (HEAD) section and check the current name in Tilda's help |
| Shopify, Wix, Squarespace | An official integration exists |

After installing, open your site and wait a couple of minutes for a "live" session to appear in the Clarity panel. Recordings can take a while to show up.

## Heatmap and recording: what each one shows

| Tool | Question it answers |
|---|---|
| Click map | What people press: a button, an image or text |
| Scroll map | How far they read, whether the form is seen |
| Session recording | What one specific person did and where they stopped |
| Dashboard metrics | Clicks on non-existent links, scrolling up and down looking for something, JavaScript errors |

Labels such as "dead clicks" (a click after which nothing happens) and "rage clicks" (angry repeated clicks) help you pick recordings: open sessions with those labels first.

## How to review 10 recordings: finding where a landing page loses leads

The numbers below are an illustrative example.

Situation: ads bring 100 people a day to a landing page and 2 leave a request (2% conversion). To find the cause we watch 10 recordings, mobile only and ad traffic only.

1. In Clarity set a filter: device is mobile, source is ads (by UTM).
2. Select sessions with a dead-click label and a duration of 10 to 60 seconds.
3. Keep the same table for each recording:

| # | Scrolled to | Saw the form | Where they left | Label |
|---|---|---|---|---|
| 1 | 30% | no | on the first screen | could not find the price |
| 2 | 100% | yes | phone field | 3 clicks on the field |
| 3 | 100% | yes | "Submit" button | dead click |
| … | | | | |

Illustrative outcome: of 10 recordings, 4 got stuck on the phone field (the number format is rejected), 3 left the first screen without finding the price, and 3 went through. This is a hypothesis, not proof: 10 recordings are a random sample.

The fix: the phone field accepts a number without the "+998" mask, and the price moves to the first screen. Illustrative result: conversion goes from 2% to 3.5%. For 100 visitors that is 3.5 leads instead of 2: the same budget and 75% more leads. Only your own landing page can confirm or reject that; after the changes, recalculate with the formula in [What is conversion rate? How to calculate and improve it](/en/blog/what-is-conversion-rate/).

## From Level Marketing's experience: if cost per lead will not fall, check the landing page

Level Marketing is a marketing agency in Tashkent, 3 years old, with 25+ specialists (media buying, SMM, video, analytics), more than 200 projects and more than $700,000 of budgets managed in Meta accounts. The numbers below are averages across our ad accounts (lead-form ads), ad figures rather than sales.

| Niche | Average CPL |
|---|---|
| Education | $1.59 |
| Electronics and tool stores | $0.39 |
| B2B and production | $1.89 |
| Furniture and interior | $4.39 |

A rule for a media buyer: between niches the average cost per lead runs from $0.39 to $4.39, so "CPL is expensive" is more often about the path after the click than about the ad itself. In our accounts a free first step (a trial lesson, a master class) makes a lead several times cheaper, so exactly that offer belongs on the first screen. In B2B a call button often beats a form: watch the clicks on it in Clarity.

Second rule: change one thing at a time. If you swap the text, the image and the form together, you will not know what worked. Third: write the problems you find into a list and check each one weekly against a fresh 10 recordings. We have a standard of replying to a lead within 30 minutes: if the form works but the reply is late, recordings will not show it, so track it separately.

Let's review your landing page together: leave a request for a [free audit](/en/request/). More on landing pages: [Landing page that converts](/en/blog/landing-page-that-converts/).

## Your first week: where to start

Do not study every page at once. The order is: (1) the main landing page that receives ad traffic; (2) the form or payment page; (3) the price page. For each ask one question: "what was the person trying to do here and what got in the way?". For the first 3 to 4 days only collect data and change nothing: a heatmap without a few hundred sessions shows random blotches. Then watch 10 recordings, write 2 or 3 hypotheses and test one.

Look at mobile and desktop heatmaps separately: they are usually quite different. Ad traffic often comes from phones (check your own statistics), so start with the mobile filter.

## Copilot and AI summaries

The Clarity documentation has a "Copilot in Clarity" section: chat, session summaries (Session Insights), grouped-session insights and heatmap insights. They cut manual viewing, but check the output on a couple of recordings: an AI summary gives a hypothesis, not a verdict. The "what's new" part of the docs also lists a Clarity MCP Server, which is for developers and not needed for ordinary setup.

## Linking with GA4

The Clarity documentation covers a Google Analytics (GA4) integration: once connected, a separate Google Analytics dashboard appears in Clarity. It helps tie a GA4 segment to recordings. For funnels in GA4 see [GA4 funnel exploration: steps, breakdowns and drop-off pages](/en/blog/ga4-funnel-exploration/). Metrica users may like [How to set up Yandex Metrica: counter, goals and Webvisor](/en/blog/how-to-set-up-yandex-metrica/).

## Privacy: what to hide and what to disclose

For text in recordings Clarity offers masking modes: Strict (everything is masked), Balanced (sensitive content is masked; numbers and email addresses count as sensitive; the default mode) and Relaxed (nothing is masked except input fields). Input fields are masked in every mode. On pages where people type a phone, name or payment details, choose Strict and mask the needed blocks by hand.

Data stays available to you for up to 30 days (per the official FAQ), and a single user's data can only be deleted by deleting the whole project. State in your privacy policy that the site records sessions: Clarity provides sample wording (Sample wording for Site and Privacy policy disclosure). Consent is mandatory for visitors from the EU, the UK and Switzerland. For visitors from Uzbekistan check [Customer database and personal data in Uzbekistan: a guide](/en/blog/customer-database-personal-data-uzbekistan/) and ask a lawyer.

## Clarity, Yandex Metrica Webvisor and Hotjar

| Criterion | Clarity | Yandex Metrica Webvisor | Hotjar |
|---|---|---|---|
| Price | free forever (official FAQ) | part of Metrica; check the terms | check the official page |
| Traffic limit | none (official) | check | check |
| Maps and recordings | both | recordings and maps | check |
| AI | Copilot | check | check |
| Data retention | up to 30 days | check | check |

Which to choose? If the site is already in Yandex Metrica, Webvisor is handy; you can run Clarity next to it for free, and two sets of recordings check each other. Both tools make a page slightly heavier.

## Questions and answers

### What is Microsoft Clarity?

A free tool that shows heatmaps and screen recordings of website visitors.

### Is Clarity free, and are there limits?

Per the official FAQ it is free forever with no traffic limits.

### How is Microsoft Clarity different from Google Analytics?

Google Analytics shows numbers (how many people, from which source), while Clarity shows what people did on the page. They work together, and a GA4 integration exists.

### Do recordings show customers' phone numbers?

Input fields are masked in every mode, but turn on Strict on sensitive pages.

## Conclusion

Clarity is the cheapest way to see why a landing page loses leads: 10 recordings and one table often turn "the ads are bad" into a specific problem. Install it, set masking, add it to your privacy policy and watch fresh recordings every week. To check a landing page together with the ads, request Level Marketing's free audit.

## More on this topic

- [How to set up Yandex Metrica: counter, goals and Webvisor](/en/blog/how-to-set-up-yandex-metrica/)
- [GA4 funnel exploration: steps, breakdowns and drop-off pages](/en/blog/ga4-funnel-exploration/)
- [Website speed: how a slow page wastes your ad leads](/en/blog/website-speed/)
