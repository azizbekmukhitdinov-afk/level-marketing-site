---
title: What is the Conversions API? How it differs from the Pixel
description: What is the Conversions API: a way to send events to Meta from your server or CRM. Differences from the Pixel, deduplication, setup options and an event map.
date: 2026-12-25
slug: what-is-the-conversions-api
type: article
tags: Conversions API, Meta Pixel, conversions, Meta ads, analytics
key: konversiya-api-nima
rubric: target
cohort: biz
---

The Conversions API is a way to send customer actions to Meta directly from your server, website platform, app or CRM. It delivers leads and purchases that the browser Pixel may miss, so the ad system learns from fuller data and your reports sit closer to what really happened in the business.

## How the Conversions API works

An event happens in your system, your server sends it to Meta, and Meta tries to match it to a person who saw or clicked an ad. Each event carries a name such as Lead or Purchase, a time, a source and matching data such as a hashed phone number or email. The technical details are in [Meta's developer documentation](https://developers.facebook.com/documentation/ads-commerce/conversions-api).

The limit is worth knowing: the API does not create ads or bring sales on its own. It strengthens the feedback channel to the ad system.

## Conversions API vs Meta Pixel

The Pixel runs in the visitor's browser, while the Conversions API sends data from your side. Used together they give the fullest picture.

| Feature | Meta Pixel | Conversions API |
|---|---|---|
| Who sends the event | The visitor's browser | Server, site platform or CRM |
| Ad blockers | Events can be lost | Little effect |
| Phone orders and in-store payments | Not visible | Visible if sent from the CRM |
| Setup | Code on the pages | An integration or ready connector |

For installation steps and the 2026 changes, see our [Meta Pixel and Conversions API guide](/en/blog/meta-pixel-and-conversions-api/).

## Example: event map for a learning centre

Write down which event travels by which route before anyone touches code. This is an illustrative example.

| Customer action | Event name | Source |
|---|---|---|
| Opens a course page | ViewContent | Pixel + API |
| Leaves a request on the site | Lead | Pixel + API |
| Attends a trial lesson | CRM stage (custom event) | API only |
| Pays for the course | Purchase with the amount in so‘m | API only, from CRM |

The website never sees the trial lesson or a cash payment. Sending them back from the CRM shows which ad brings students rather than just cheap requests. The process is described in [Meta offline conversions](/en/blog/meta-offline-conversions/).

## From Level Marketing's experience: from lead to payment

We are a marketing agency in Tashkent, three years old, and have managed more than $600,000 of ad budgets in Meta ad accounts. Across our ad accounts, a lead-form lead in education costs $1.59 on average: $1.27 in Tashkent and $2.13 in the regions. These are ad numbers, not sales.

That gap is exactly why the Conversions API matters. An ad account cannot tell on its own whether the ad with the cheapest leads also brings people who pay. Our advice is to tidy the CRM stages first, store phone numbers in one format, and only then send "qualified lead" and "payment" events back to Meta. Our own CRM has an AI assistant that reminds the team about leads with no call, because no integration turns an uncalled lead into a sale. If you would like a second pair of eyes on your tracking, [request a free audit](/en/request/).

## How to set up the Conversions API

There are three routes, depending on your website and whether you have a developer.

1. A ready integration in your website platform or CRM, connected from its settings.
2. Code-free options in Events Manager, such as the API Gateway or one-click setup, which also send Pixel events from a server.
3. A direct integration, where a developer sends server requests and can include CRM stages.

Check which options your account offers in Events Manager and the [Meta Business Help Center](https://www.facebook.com/business/help/2041148702652965).

## How to avoid duplicate events

When both the Pixel and the API send the same action, the two copies need the same event name and the same event_id. As of December 2026, [Meta's documentation](https://developers.facebook.com/documentation/ads-commerce/conversions-api/deduplicate-pixel-and-server-events) says that events sharing an identifier and arriving within 48 hours are counted once, with the later ones discarded.

After connecting, check that:

- Events Manager shows the event coming from both sources;
- the number of purchases is close to the CRM count;
- the value and currency are correct;
- your privacy policy tells customers what data you collect.

## Which businesses need the Conversions API

It depends on where the sale is completed: the more money arrives outside the website, the more the API helps. Use this decision table.

| Situation | What we suggest |
|---|---|
| Online store, payment on the site | API alongside the Pixel so purchases are not lost |
| Request on the site, sale by phone | Send "qualified lead" and "sale" stages from the CRM |
| Meta lead forms only | Collect leads in a CRM first, then send stages back |
| Few visitors, ads still being tested | The Pixel may be enough for now |

## A short brief for your developer

A clear brief speeds up the work and avoids arguments. Copy and adapt it:

- Events: Lead, Purchase and a "trial lesson" stage.
- Sources: the website form and stage changes in the CRM.
- Matching data: phone in +998 format and email where available, hashed.
- Purchase events include the value and currency UZS.
- Every event has a unique event_id, identical to the Pixel's.
- Failed requests are retried and logged.
- The access token stays on the server and never appears in website code.

## Common mistakes

The trouble usually lies in the data rather than the API: phone numbers typed in several formats, one purchase sent under two different names and counted twice, or CRM stages updated a week late. After setup, check each event by hand with the testing tool in Events Manager.

## Questions and answers

### Does the Conversions API cost money?
Meta does not charge a separate fee for the API, but a server, a connector service or developer time may cost money.

### Can I use the API without the Pixel?
Technically yes, especially for CRM events. Websites normally use both.

### Do I need it with lead form ads?
The lead is collected inside Meta, but the API is useful for sending back lead quality and sales from your CRM.

## Conclusion

The Conversions API complements the Pixel rather than replacing it. Decide which events matter to the business, pick a setup route, then verify deduplication.

## More on this topic
- [Meta Pixel and Conversions API: 2026 setup guide and changes](/en/blog/meta-pixel-and-conversions-api/)
- [Meta offline conversions: sending CRM sales back to your ads](/en/blog/meta-offline-conversions/)
- [Meta attribution window: how to read results in your report](/en/blog/meta-attribution-window/)
