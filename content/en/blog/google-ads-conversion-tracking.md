---
title: Google Ads conversion tracking: actions, counting and checks
description: How to set up Google Ads conversions: forms, calls, Telegram and WhatsApp clicks, GA4 import, primary vs secondary, one vs every, values and double counting.
date: 2026-12-01
slug: google-ads-conversion-tracking
type: article
tags: Google Ads, conversions, analytics, tracking
key: google-ads-konversiya-sozlash
rubric: target
---

Google Ads optimises toward whatever you tell it is a conversion. If the account counts a page view as a lead, or counts one form twice, the system will happily buy more of the wrong thing and your reports will look better than your sales. This guide covers which conversion actions a service or retail business in Uzbekistan actually needs, how to set counting and values, and how to catch the double counting that often inflates small accounts. If you are building a campaign from zero, start with [how to set up Google Ads](/en/blog/how-to-set-up-google-ads/) and come back here.

## What a conversion action is and why the settings matter

A conversion action is one tracked event with its own settings: the source (website, calls, app, import), the category, whether it is primary or secondary, how it is counted, its value and the conversion window. Three of these settings decide what the bidding algorithm sees:

- **Primary or secondary.** According to [Google Ads Help](https://support.google.com/google-ads/answer/11461796), primary actions are reported in the Conversions column and used for bidding (when their goal is used for bidding); secondary actions appear only in All conversions and are not used for bidding. The exception is a custom goal, where both kinds are used.
- **Count: one or every.** Google's [counting options page](https://support.google.com/google-ads/answer/3438531) recommends "one" for leads (one unique lead per ad click is what has value) and "every" for sales. By default, website actions are set to "every", while calls from ads are set to "one".
- **Conversion window.** The default click-through window is 30 days and can be set from 1 up to 30, 60 or 90 days depending on the source ([Google Ads Help](https://support.google.com/google-ads/answer/3123169)). For a business where people decide within a week, a long window rarely changes much; for expensive services (furniture, education, real estate) keep the default.

If your account uses automated bidding, these settings are not reporting cosmetics. They are the instructions the algorithm follows.

## Which actions a typical business in Uzbekistan needs

Most local businesses get leads through four doors: a site form, a phone call, a click to Telegram, and a click to WhatsApp. Each door needs its own action, so you can see which one converts into sales.

| Action | How it is tracked | Primary? | Count | Note |
|---|---|---|---|---|
| Form submitted | Google tag event on successful submit, or thank-you page | Yes | One | Fire only after the server accepts the form |
| Call from ad (call asset) | Google forwarding number, call length threshold | Yes, if available | One | Check availability for your country in the account |
| Click on phone number on site | Click on a tel: link | Usually secondary | One | A click is not a call; many people do not dial |
| Click to Telegram / WhatsApp | Click on t.me or wa.me link | Secondary at first | One | Promote to primary only if chats turn into leads |
| Lead confirmed in CRM | Offline import from CRM | Yes, once volume allows | One | Best signal, needs a click ID stored with the lead |
| Scroll, time on site, page views | GA4 events | Secondary or not imported | — | Never primary |

Messenger clicks are the tricky row. In Tashkent many customers prefer to write in Telegram, so the click matters, but a click is intent, not a lead. A practical rule: keep messenger clicks secondary for the first month, compare them with real chats in Telegram, and make them primary only if at least half of the clicks produce a real conversation. Otherwise the algorithm learns to find people who tap buttons. For softer signals that help when sales are few, see [micro-conversions](/en/blog/micro-conversions/).

## Google tag, Tag Manager or GA4 import

There are three ways to get a website conversion into Google Ads:

- **Google tag directly** with an event snippet. Simple for a static site with one form.
- **Google Tag Manager**, where you fire the conversion tag on a trigger (form success, link click). Best when you have several forms and messenger buttons — the setup is covered in [Google Tag Manager basics](/en/blog/google-tag-manager-basics/).
- **Import from GA4**: you mark an event as a key event in GA4, link the properties and import it into Google Ads. Convenient if GA4 is already clean ([GA4 setup guide](/en/blog/google-analytics-4-basics/)).

Pick **one** source per event. A very common mistake is the same form tracked by a Google Ads tag and also imported from GA4, both set as primary. Every lead then counts twice, and cost per lead looks half of what it is.

## Values: give the algorithm a sense of money

Even if you do not run value-based bidding, set a value. It lets you compare actions and later switch to value strategies. A simple way to calculate a lead value:

value of a lead = average first order × share of leads that buy

Illustrative example: a furniture workshop with an average order of 12,000,000 so‘m and a 10% close rate gets a lead value of 1,200,000 so‘m. A Telegram click that becomes a real chat half the time and then closes at 6% is worth about 12,000,000 × 0.5 × 0.06 = 360,000 so‘m. Even rough numbers stop the account from treating a click and a confirmed lead as equal.

## Worked example: finding double counting

Illustrative example. A clinic spends 6,000,000 so‘m a month on search. Google Ads shows 120 conversions, so cost per conversion is 50,000 so‘m. The CRM shows 70 leads from Google for the same month (sources marked with [UTM tags](/en/blog/utm-tags/)). The gap is too large to be timing.

The check found three causes:

| Cause | Extra conversions | Fix |
|---|---|---|
| Form tracked by Ads tag and by GA4 import, both primary | 34 | GA4 import set to secondary |
| Thank-you page counted on every reload, count = every | 9 | Count changed to one |
| Clicks on phone number set as primary | 9 | Moved to secondary |

After the fixes, Google Ads reported 68 conversions against 70 leads in the CRM. The real cost per lead was 6,000,000 / 68 ≈ 88,000 so‘m, not 50,000. That changes decisions: which keywords are profitable, whether to raise the budget, what target CPA to set. Note that changes to count settings apply only to future reporting, so compare clean weeks, not the whole month.

A small gap (5–15%) between the ad account and the CRM is normal: different attribution, people who submit twice, and leads that arrive by phone after a click. The full list of reasons is in [Ads Manager leads don't match your CRM](/en/blog/ad-leads-vs-crm-mismatch/).

## Setup checklist

- Write down every way a customer can contact you from the site.
- Create one action per door; name them clearly: "Lead — form", "Lead — call ad", "Click — Telegram".
- Decide primary vs secondary: only actions that are real leads are primary.
- Set count = one for all lead actions; every only for purchases.
- Choose one source per event (tag, GTM or GA4 import), never two primary copies.
- Set values, even approximate ones.
- Test: submit the form yourself, use Tag Assistant or GTM preview, check the action status after a day.
- Compare with the CRM weekly for the first month.
- When there are enough leads, add offline import of qualified leads or sales from the CRM.

## Mistakes that break bidding

- **Page view as primary.** Visiting a contacts page is not a lead. The algorithm will find visitors, not customers.
- **Firing on button click instead of success.** Empty or invalid forms become conversions.
- **Changing primary actions every week.** Smart Bidding needs a stable signal; every change restarts learning.
- **Leaving default "every" on a lead form.** One person sending the form three times becomes three leads.
- **No attribution review.** Data-driven attribution distributes credit across clicks; understand it before comparing campaigns — see [data-driven attribution](/en/blog/data-driven-attribution/).

## Questions and answers

### How many primary conversion actions should a small account have?

Usually two to four: form, call from ad, and possibly messenger chats or a CRM-confirmed lead. Everything else stays secondary for observation.

### Should I import conversions from GA4 or use the Google Ads tag?

Either works; what matters is not doing both as primary. The Ads tag is a bit more direct for bidding; GA4 import is convenient if your events are already defined there.

### Can a WhatsApp or Telegram click be a conversion?

Yes, as a link-click event. Start it as secondary and promote it only when you have checked that clicks turn into real chats and leads.

### What if Google Ads shows more conversions than the CRM?

First look for duplicate sources, "every" counting on lead forms and clicks set as primary. Then check whether leads are being recorded in the CRM at all.

## Conclusion

Conversion tracking is the steering wheel of a Google Ads account. A few clean primary actions, counted once, with rough values and a weekly check against the CRM, matter more than any keyword trick. Level Marketing's free audit includes a review of your conversion actions and how they match real leads.

## More on this topic

- [Google Tag Manager basics: tags, triggers and clean setup](/en/blog/google-tag-manager-basics/)
- [Google Analytics 4 basics: setup for a small business website](/en/blog/google-analytics-4-basics/)
- [Ads Manager leads don't match your CRM: 7 causes and a check](/en/blog/ad-leads-vs-crm-mismatch/)
