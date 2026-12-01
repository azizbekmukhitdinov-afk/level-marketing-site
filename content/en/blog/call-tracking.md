---
title: Call tracking: which ad made the phone ring
description: Static vs dynamic call tracking numbers, how calls are linked to ads, when a business in Uzbekistan needs it and cheaper ways to learn the source of a call.
date: 2026-12-01
slug: call-tracking
type: article
tags: call tracking, analytics, phone calls, crm, advertising
key: qongiroqlar-trekingi
rubric: target
---

In many Uzbek businesses the phone is still the main sales channel: clinics, car services, furniture, real estate, training centres. The problem is that a call arrives without a label. Ads Manager shows clicks, the website shows visits, and the administrator hears "hello, how much is it?" with no idea which ad made that person dial. Call tracking closes this gap, but it is not always worth paying for. Below is how it works, when you need it and what to use instead.

## What call tracking actually does

Call tracking gives each traffic source its own phone number and records every call made to those numbers: date, time, duration, caller's number, whether it was answered, and usually a recording. Because each number belongs to one source, the system knows where the call came from. The calls then land in your CRM as leads with the source already filled in, exactly like form leads with [UTM tags](/en/blog/utm-tags/).

The key idea: **the number itself becomes the label**. For forms the label is in the link; for calls it has to be in the digits the customer dials.

## Static vs dynamic numbers

There are two kinds of call tracking, and they answer different questions.

| | Static numbers | Dynamic numbers |
|---|---|---|
| How it works | One fixed number per channel or placement | A pool of numbers on the website, swapped per visitor |
| What it tells you | Channel: billboard, 2GIS, Instagram profile, flyer | Session: source, campaign, keyword, page visited |
| Where it works | Anywhere a number is printed or shown | Only on your website |
| Numbers needed | One per channel (often 3–10) | Depends on traffic, often 10–50 |
| Cost | Low | Higher: more numbers plus the service fee |
| Typical user | Offline ads, maps, social profiles | Businesses with real website traffic from several paid channels |

**Static** tracking is simple: number A goes on the billboard, number B in the Instagram bio, number C on the Google Business Profile. Every call to B is counted as Instagram.

**Dynamic** tracking needs a script on the website. When a visitor arrives, the script takes a free number from the pool, shows it on the page and remembers that visitor's session: the UTM values, the ad click identifier, the page. If the visitor calls within the holding time, the call is matched to that session. After the holding time the number goes back to the pool for the next visitor.

## How big the dynamic pool must be

If the pool is too small, two visitors see the same number at the same time and calls can be attributed to the wrong session. A working rule of thumb:

**Pool size ≈ peak visitors per hour × (average session minutes + holding minutes) ÷ 60, plus a 20% margin.**

Illustrative example: at the busiest hour 120 people visit the site, a session lasts 5 minutes on average and the number is held for 10 more minutes. 120 × 15 ÷ 60 = 30 numbers, plus 20% = about 36. With 40 visitors per hour you would need about 12. This is why dynamic tracking gets expensive quickly for sites with large but low-quality traffic.

## When a business in Uzbekistan really needs it

Local reality matters. A big share of customers here never visit a website: they tap "Call" on an Instagram profile, write in Telegram, open a 2GIS or Yandex Maps card, or see a sign on the street. Dynamic tracking sees none of this; it only sees website visits. So the honest decision rule looks like this:

| Situation | Recommendation |
|---|---|
| Most leads come from Instagram DMs and Telegram, few site visits | Skip dynamic tracking; use static numbers and a source question |
| Website with Google Ads and Meta ads, calls are the main conversion | Dynamic tracking pays off |
| Offline ads (billboards, radio, flyers) are a big part of the budget | Static numbers per placement |
| Under 100 calls a month | Static numbers or the source question are enough |
| High average deal (real estate, cars, B2B) | Even 2–3 extra attributed deals cover the cost; consider dynamic |

A quick test: write down the share of calls where you do not know the source today. If it is above 30% and you spend on more than two paid channels, you are making budget decisions partly blind, and some form of call tracking is worth it.

## Cheaper alternatives that work

**1. Separate numbers per channel.** Buy a few virtual numbers or SIM cards and route them all to the same administrators. No website script, no service fee for sessions. You learn the channel, not the campaign, but for many small businesses the channel is the decision that matters.

**2. Asking the source.** The administrator asks "Where did you hear about us?" and picks the answer from a fixed list in the CRM: Instagram ad, Instagram profile, Google, 2GIS, recommendation, street sign. The field is mandatory before the lead can move to the next [status](/en/blog/crm-lead-statuses/). People misremember, so treat the answer as a signal, not a fact, but it costs nothing.

**3. A channel-specific offer.** "Mention code WINTER for a free consultation" in one channel only. This works like [promo codes](/en/blog/promo-codes-marketing/) and catches calls that a number cannot, such as a customer who saved the number from an ad and called a week later.

**4. Google Ads call reporting.** Google can show its own forwarding numbers in call assets and count calls as conversions, but forwarding numbers are available only in some countries. Check the current rules in [Google Ads help](https://support.google.com/google-ads/answer/2453991) and our article on [call ads in Google Ads](/en/blog/google-ads-call-ads/).

The best setup for most small businesses combines 1 and 2: static numbers give you clean channel data, and the source question catches what the numbers miss.

## A worked example

Illustrative example. A clinic in Tashkent spends 30 million soums a month on three channels: Instagram ads, Google search and a 2GIS promoted card. Before tracking, 60% of calls had "unknown" source, and the owner wanted to cut Google because Ads Manager showed most leads from Instagram.

After a month with three static numbers:

| Channel | Spend, soums | Calls | Bookings | Cost per booking, soums |
|---|---|---|---|---|
| Instagram ads | 15,000,000 | 140 | 35 | 428,600 |
| Google search | 10,000,000 | 60 | 27 | 370,400 |
| 2GIS card | 5,000,000 | 45 | 18 | 277,800 |
| Total | 30,000,000 | 245 | 80 | 375,000 |

Instagram brings the most calls, but Google and 2GIS bring calls that convert better into bookings. The decision changes from "cut Google" to "shift part of the Instagram budget to 2GIS and test whether the cost per booking holds". Without numbers per channel this conversation would be based on feelings.

## Setting it up step by step

1. List every place a phone number appears: ads, website, profiles, maps, print, vehicles.
2. Decide which of those deserve their own number. Group small sources into "other".
3. Get the numbers from a telephony provider and route all of them to the same team, so the customer experience does not change.
4. Connect telephony to the CRM so each call creates or updates a lead with the source field filled in automatically. Repeat callers should update the existing lead, not create [duplicates](/en/blog/duplicate-leads-in-crm/).
5. Set a rule for missed calls: a callback within a fixed time. Speed matters as much as the source; see our piece on [lead response time](/en/blog/lead-response-time/).
6. If you record calls, inform customers and follow the rules in our article on [call recording consent](/en/blog/call-recording-consent/).
7. Once a week, compare calls per number with bookings or sales in the CRM.

## Common mistakes

- **Counting every call as a lead.** A 6-second call or a wrong number is not a lead. Set a minimum duration and a "target call" flag.
- **Total calls instead of unique callers.** One nervous customer calling five times is one lead.
- **Number leakage.** The Instagram ads number gets copied into organic posts, and "ads" suddenly look better than they are.
- **Holding time too short.** In dynamic tracking a number returned to the pool too early gives the call to the wrong visitor.
- **Ignoring missed calls.** Unanswered calls from paid traffic are paid leads thrown away. Count them separately.
- **Data with no decision.** Call tracking is only useful if someone changes the budget based on it each month.

## Questions and answers

### Does call tracking work for Instagram?

Static tracking does: put a dedicated number on the profile's call button or in ads that use a call action, and every call to it is Instagram. Dynamic tracking does not, because it only works on your website.

### Do I have to change my main number?

No. Keep the main number for existing clients, signage and documents. Tracking numbers are added on top of it and forward to the same phones.

### How many numbers do I need to start?

For static tracking, one per major channel, usually 3 to 6. For dynamic tracking, use the pool formula above with your peak hourly traffic.

### Can I listen to calls to check lead quality?

Yes, if your telephony records them and customers are informed. Recordings are also useful for [AI call analysis](/en/blog/ai-call-analysis/) of how managers handle objections.

## Conclusion

Call tracking is not about technology, it is about knowing which money brings customers. For many businesses in Uzbekistan the right first step is a few static numbers plus a mandatory source field in the CRM; dynamic numbers make sense once the website carries real paid traffic. If you want to know how much of your budget currently goes to "unknown" calls, Level Marketing's free audit will show where the chain from ad to sale breaks.

## More on this topic

- [Getting phone calls from Google Ads: call assets and CRM](/en/blog/google-ads-call-ads/)
- [Call recording consent: what Uzbek law expects from sales](/en/blog/call-recording-consent/)
- [End-to-end analytics: linking ad, lead, deal and payment](/en/blog/end-to-end-analytics/)
