---
title: How to add the Meta Pixel to a Tilda site
description: How to add the Meta Pixel to a Tilda site: setup by Pixel ID, the code method, Conversions API, automatic events and a verification checklist.
date: 2026-12-27
slug: how-to-add-meta-pixel-to-a-tilda-site
type: article
tags: tilda, meta pixel, conversions api, website, tracking
key: tilda-saytiga-meta-pikselini-ornatish-tartibi
rubric: sotuv
cohort: biz3
---

How to add the Meta Pixel to a Tilda site: in the site settings, enter your Pixel ID in the Facebook Pixel field under analytics, save and republish all pages. A Lead event is then sent on form submission automatically. Alternatively, paste the pixel code into the head.

## Before you start

You need a pixel created in Meta and its ID, access to the Tilda project settings and a domain. The ID appears on the pixel's overview in Events Manager. Create the pixel in the company's account or portfolio, not a staff member's personal one. New to pixels: [What is a tracking pixel: how it works](/en/blog/what-is-a-tracking-pixel/).

## Method 1: Pixel ID

As described in the [Tilda help article](https://help.tilda.cc/facebook-pixel):

1. Open the site settings.
2. Find the Facebook Pixel field in the analytics section.
3. Enter the Pixel ID and save.
4. Republish all pages.

Without republishing, the change does not reach the live site.

## Method 2: code

Copy the pixel code from Meta and paste it in Tilda under Site Settings → More → HTML code for the head section, then save and republish. **Do not use both methods**: two copies can count events twice; see [Why Meta Pixel events are counted twice](/en/blog/why-meta-pixel-events-are-counted-twice/).

## Events Tilda sends itself

According to the [Russian help page](https://help-ru.tilda.cc/facebook-pixel):

| Event | When |
|---|---|
| PageView | Page viewed |
| Lead | Form submitted successfully |
| InitiateCheckout | Cart submitted with currency and price |
| ViewContent | Popup or button with the box ticked |
| AddToCart | Box ticked in the ST100 cart block |

Other actions, such as a tap on a phone number, need extra code. If you do not want the automatic Lead, the help page gives a script that switches it off.

## From Level Marketing's experience: form or call

Level Marketing is a marketing agency in Tashkent. In our Meta lead-form accounts the average cost per lead for B2B and production is $1.89: $1.33 in the regions and $2.18 in Tashkent. Those figures concern Meta lead forms, not website forms, so measure your own site.

A practical nuance in B2B: a call button often works better than a form. If your Tilda page has a phone button, plan to count taps on it, or the ad account will show only forms and miss some enquiries. A [free audit](/en/request/) can review site and tracking together.

Keep calls and form entries in one sheet with the outcome of each, so you compare results and not only the number of enquiries.

## Connecting the Conversions API

The Conversions API sends events from the server. Per the help page: in Events Manager add a web data source, choose the Conversions API and create an access token in the pixel settings. In Tilda go to Site Settings → Forms → Facebook Conversion API, enter the Pixel ID and token and save. Then tick the Facebook Conversion API receiver in the form's content settings. On connection one test Lead event is sent from tilda.cc.

Treat the token like a password. With both pixel and server active, check that one lead is not counted twice. More: [Meta Pixel and Conversions API: 2026 setup guide and changes](/en/blog/meta-pixel-and-conversions-api/).

## Verification checklist

- Pages republished.
- [What is Meta Pixel Helper and how to use it](/en/blog/what-is-meta-pixel-helper-and-how-to-use-it/) shows one pixel.
- A test submission appears as one Lead in Events Manager.
- Code is present on all pages, including the thank-you page.
- Domain connected and HTTPS working.
- Privacy policy mentions data collection.

## Illustrative example

A furniture order page: the ID is entered and published but no Lead arrives. The form turns out to have no receiver and does not submit. Once it is set up, a test entry produces the event.

## Telling leads apart

With several forms, events look alike. Add UTM tags to ad links ([UTM tags: how to know where every customer came from](/en/blog/utm-tags/)) and keep a source column in your lead sheet with date, form, source, contact result and sale, so Meta's Lead count sits beside your own.

## Common mistakes

Entering the ad account number instead of the Pixel ID; saving without republishing; placing code on one page only; adding both ID and code; testing with an ad blocker; a form with no data receiver, so submission never succeeds.

## After installation

Watch events for a few days, then align the campaign goal with the event and consider audiences from site visitors: [Retargeting: how to bring back people who didn't buy](/en/blog/how-retargeting-works/). Update the privacy policy, ask only for needed data and resend a test entry after any template or form change.

Record the Pixel ID, the installation method, whether the Conversions API is on, which forms have the receiver ticked, and who did it when. A new contractor then will not add a second copy. Keep the token out of that file.

## Questions and answers

### Does it work on the free plan?

The help page states no plan limit; check the sections in your plan and Tilda's pricing page.

### Do events show instantly?

There can be a delay in Events Manager; refresh and check again.

### What if you change domains?

The ID stays in settings, but republish and test events again.

## Conclusion

Enter the ID in one place, republish, test with a submission and add the Conversions API if needed. A [free audit](/en/request/) can help.

## More on this topic

- [Meta Pixel and Conversions API: 2026 setup guide and changes](/en/blog/meta-pixel-and-conversions-api/)
- [Why Meta Pixel events are counted twice](/en/blog/why-meta-pixel-events-are-counted-twice/)
- [What is Meta Pixel Helper and how to use it](/en/blog/what-is-meta-pixel-helper-and-how-to-use-it/)
