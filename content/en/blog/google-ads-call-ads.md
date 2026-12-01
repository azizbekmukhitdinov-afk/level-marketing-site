---
title: Getting phone calls from Google Ads: call assets and CRM
description: How to get calls from Google Ads now that call ads are retiring: call assets, scheduling by working hours, who answers, and tracking calls in a CRM in Uzbekistan.
date: 2026-12-01
slug: google-ads-call-ads
type: article
tags: Google Ads, phone calls, call assets, CRM, search ads
key: google-ads-qongiroq-reklamasi
rubric: target
---

For many service businesses the best lead is not a form but a phone call: the person wants the problem solved now and is ready to talk to a manager. Google Ads lets them call you with one tap. But in 2026 the rules for call advertising changed, and in Uzbekistan Google's own call reporting does not fully work. Here is what works today, how to set it up, and how to connect calls to revenue.

## Call ads are retiring: call assets are what remains

Google Ads used to offer call-only ads (later renamed call ads): a click did not open the website, it dialled the number straight away. According to [Google's help page](https://support.google.com/google-ads/answer/6341403), the option to create new call ads was removed in February 2026, and existing call ads stop receiving impressions in February 2027. Google recommends adding **call assets** to responsive search ads instead.

What this means in practice:

- if you still run a call ads campaign, replace it with a search ad plus a call asset now rather than waiting for February 2027, so your data does not break during the switch;
- build new campaigns as Search campaigns from the start and add the phone number as an asset;
- the user now chooses between visiting the site and calling. That is not bad: the site builds trust, the call brings speed.

## How call assets work

[According to Google](https://support.google.com/google-ads/answer/2453991), on phones a call button appears under the ad; on computers a "Call us" button reveals the number and a QR code. Key rules:

| What | Rule | Watch out for |
|---|---|---|
| Number format | International E.164, no spaces: +998XXXXXXXXX | Spaces or brackets can cause disapproval |
| Number verification | The same number must appear in your site's code, or the domain must be verified in Search Console | Otherwise "Unverified phone number" |
| Billing | A tap on the button is charged like a normal click (CPC) | You pay even if no call happens |
| Schedule | You can limit the asset to certain days and hours | Only hours when someone picks up |
| Level | Account, campaign, ad group — the lower level wins | Separate numbers per branch at ad group level |

Do not put the phone number in the ad text itself; Google may disapprove it. The number should appear only through the asset. Assets do not show with every impression; Google adds them when it predicts they will help. The simplest way to verify your domain is [Google Search Console](/en/blog/google-search-console-guide/).

## The call reporting problem in Uzbekistan

Google's call reporting runs on Google forwarding numbers: a special number shown instead of yours that records call length, time and conversions. These numbers are [available only in listed countries](https://support.google.com/google-ads/answer/2382961), and when we checked (December 2026) Uzbekistan was not on the list. Per the [call conversion help page](https://support.google.com/google-ads/answer/6100664), tracking calls from ads, calls to a number on your site, and imported calls all require a forwarding number.

The upshot: with a +998 number, Google does not know whether a call happened or how long it lasted. It sees only the tap. The list can change, so check the current status before you set things up.

So how do you measure? In three layers:

- **1. Button taps.** Segment clicks by click type in your reports; call button taps show separately. This is an attempt to call, not a call.
- **2. Taps on the number on your site.** Record clicks on a `tel:` link as a conversion via [Google Tag Manager](/en/blog/google-tag-manager-basics/). Still an attempt, but from someone who reached your site.
- **3. Real calls in the CRM.** Get a separate number for ads (IP telephony or a dedicated SIM) and use it only in the call asset and on the ad landing page. Every call to that number comes from Google Ads and is logged in the CRM with duration and outcome.

The third layer is the most reliable. Telephony usually connects to the CRM, so recordings, missed calls and the responsible manager are linked automatically. On choosing a CRM, see [What a CRM is and which one suits a small business](/en/blog/crm-for-small-business/).

## Scheduling: working hours and who answers

The most common call asset mistake is showing the call button at night or over lunch. Someone calls, nobody picks up, and they go to a competitor. You have already paid for the click.

Rules:

- set the asset schedule to the hours when the phone really gets answered (say 9:00–19:00), with a 15–30 minute buffer at each end;
- outside working hours the campaign can keep running with the site and form only; call night-time leads first thing in the morning;
- decide clearly who answers: the duty manager, a backup person, and a lunch rota;
- the callback standard for missed calls is 30 minutes at most. Why speed matters: [Lead response time: how it affects sales](/en/blog/lead-response-time/).

| Situation | Call asset | What to do |
|---|---|---|
| Working hours, manager in place | On | Answer by script, log in CRM |
| Lunch, single manager | On, with a backup | Forwarding or a second line |
| Evening, Sunday | Off | Form and Telegram, call back in the morning |
| Public holidays | Separate schedule | Shortened hours set in advance |

## When calls pay off: a calculation

Illustrative example. A renovation company spends 6,000,000 soums a month at an average click of 3,000 soums, so 2,000 clicks. Of these, 1,700 go to the website and 300 are call button taps.

| Metric | Website and form | Call button |
|---|---|---|
| Clicks | 1,700 | 300 |
| Spend | 5,100,000 soums | 900,000 soums |
| Leads / real calls (CRM) | 85 forms (5%) | 180 calls (60%) |
| Cost per lead | 60,000 soums | 5,000 soums |
| Sales | 9 (10–11%) | 27 (15%) |
| Cost per sale | ~567,000 soums | ~33,000 soums |

These numbers are illustrative, but the logic repeats in many niches: a caller is warmer. At the same time, only 180 of 300 taps became real calls in the CRM; the rest changed their minds, tapped by accident or hit a busy line. So every week compare taps in Google Ads with calls in the CRM. If the gap is above 50%, check the schedule, busy lines and missed calls.

## Feeding calls back into Google Ads

Automated bidding such as Maximize conversions learns only from the conversions it sees. If it sees only taps, it may bring people who tap but never call. Options:

- **Make forms and on-site number clicks the primary conversions, and button taps secondary.** The safest route for a small budget.
- **Offline conversion import.** If website leads keep the GCLID, you can upload the CRM stage "qualified lead" or "sale" back into Google Ads. This works for form leads, not for calls.
- **Manual review.** Each week compare the number, quality and sales of calls to the ad number in your CRM with campaign spend, and adjust strategy on that basis.

To control call quality, listen to recordings or analyse them automatically: [AI call analysis: how to keep your sales team on track](/en/blog/ai-call-analysis/).

## Common mistakes

- **The number is not on the site.** If the call asset number is not visible on the website, the ad gets disapproved. Put the ad number on the landing page too.
- **One shared office number.** If ads, Instagram and business cards all use one number, you will never know how many calls came from Google.
- **No schedule on the asset.** The button shows at night and calls go unanswered.
- **Button taps as the primary conversion.** Bidding then looks for tappers, not callers.
- **Answering without a script.** Ads bring the call, the manager makes the sale: [Sales script: a structure for calls and Telegram](/en/blog/sales-script/).

## Questions and answers

### Do call ads still work?

You cannot create new ones: Google removed that option in February 2026. Existing call ads keep serving until February 2027, then stop. Move to search ads with call assets now.

### How much do I pay when someone taps the call button?

The normal click price, the same as a headline click. Even if the person then does not call, the click counts.

### Can I listen to call recordings in Google Ads?

That feature depends on forwarding numbers and does not work for Uzbek numbers. Keep recordings in your own IP telephony and CRM.

### Is a call better than a form?

Keep both. Calls are usually warmer, while forms keep working outside office hours. Your CRM will show which gives the cheaper sale.

## Conclusion

Call advertising in Google Ads now runs through call assets. In Uzbekistan Google cannot measure calls itself, so a separate ad number, a CRM and a weekly reconciliation are essential. Schedule the asset to working hours and call back missed calls within 30 minutes. Level Marketing can check your account and call tracking in a free audit.

## More on this topic

- [How to set up Google Ads: a step-by-step search campaign](/en/blog/how-to-set-up-google-ads/)
- [Leads don't answer the phone: 7 reasons for "empty" leads and what to do](/en/blog/leads-dont-answer-the-phone/)
- [Search ads in Tashkent: when you need Google and Yandex](/en/blog/search-ads-tashkent/)
