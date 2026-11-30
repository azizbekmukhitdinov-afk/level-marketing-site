---
title: Website speed: how a slow page wastes your ad leads
description: How website speed affects ad results: where paid clicks get lost, how to read PageSpeed Insights, images, hosting and scripts, and a prioritised checklist of fixes.
date: 2026-11-30
slug: website-speed
type: article
tags: website speed, PageSpeed Insights, advertising, conversion, cost per lead
key: sayt-tezligi
rubric: target
---

Website speed is the time from tapping a link to the moment a person can see the page and start using it. For a business owner it isn't a technical topic but a money one: in ads you pay for every click, and someone who leaves before the page loads is simply money lost. In this article we calculate with numbers how a slow site eats leads, learn to read a PageSpeed Insights report and look at the order in which to make fixes.

## Where the money goes: from click to request

The path from an ad to your site has four steps:

- **1.** A person taps the ad, and you pay.
- **2.** The page loads and they see it.
- **3.** They read the offer and find the form.
- **4.** They send a request.

Speed decides the gap between steps one and two. The click is counted, but if the person goes back before the page loads, they never see your offer. In Meta Ads Manager you can see this gap: "link clicks" versus "landing page views". The second counts cases where the page actually loaded. Meta [introduced this metric in 2017](https://about.fb.com/news/2017/06/better-understand-interactions/), and it needs the Meta pixel installed on the site to work.

A large gap between clicks and views is the first sign of a slow page. For more on click costs, see [what is CPC](/en/blog/what-is-cpc/).

## Illustrative example: same budget, two pages

The numbers are an illustrative example. A training centre in Tashkent spends 4,000,000 soums a month on Instagram ads at 1,000 soums per click.

| Metric | Slow page (mobile LCP ~6 s) | Fast page (mobile LCP ~2 s) |
|---|---|---|
| Budget | 4,000,000 soums | 4,000,000 soums |
| Clicks | 4,000 | 4,000 |
| Left before the page loaded | 35% | 10% |
| Saw the page | 2,600 | 3,600 |
| Conversion from view to request | 4% | 4% |
| Requests | 104 | 144 |
| Cost per lead (CPL) | 38,462 soums | 27,778 soums |

Offer, design and ads are identical; only speed differs. The result: 40 more requests for the same money and leads about 28% cheaper. In reality the gap may be bigger, since on a slow site the form is slow too and conversion among those who stay also drops. How lead cost is built up is covered in [cost per lead (CPL)](/en/blog/cost-per-lead-cpl-how-to-lower/).

For your own numbers the formula is simple: **lost requests = clicks × (difference in drop-off share) × conversion rate**. In the example: 4,000 × 0.25 × 0.04 = 40.

## How to read PageSpeed Insights

[PageSpeed Insights](https://pagespeed.web.dev/) is Google's free tool. Enter a page URL and you get a two-part report. The difference between the parts is explained in the [official documentation](https://developers.google.com/speed/docs/insights/v5/about):

| Part | What it shows | What to look at |
|---|---|---|
| Real-user experience (top) | Real Chrome user data from the last 28 days | Whether the Core Web Vitals assessment passed; which zone LCP, INP and CLS are in |
| Diagnose performance (bottom) | One lab test and a 0–100 score | Score, LCP, Total Blocking Time, CLS and the list of suggestions |
| Opportunities and diagnostics | Specific causes: heavy images, render-blocking scripts | Which file costs how much time |

Lab score: 90 and above is good, 50–89 needs improvement, below 50 is poor. But the score is a diagnostic tool, not the goal. The key lines are LCP (when the main content appeared) and Total Blocking Time (how long the browser was busy and couldn't respond to taps). Thresholds and field data are covered in [Core Web Vitals](/en/blog/core-web-vitals/).

Three rules: always open the **Mobile** tab; test **the page your ads point to**, not the home page; run the test 2–3 times, since lab results vary a little each time.

## The three main causes of slowness

### Images

The most common cause on small business sites. A 4–6 MB phone photo goes onto the site as is, while on screen it's 400 pixels wide. The fix: crop to the needed size, convert to WebP or AVIF, and lazy-load images below the first screen. For the main banner, 150–250 KB is usually enough.

### Hosting

Cheap shared hosting or a server located very far away delays the first response. The sign is a server response time warning in PageSpeed. The fix: a faster plan, caching, a CDN. On a website builder you can't choose hosting, but you can lighten the template and content.

### Scripts and widgets

Every chat, analytics tag, pixel, map or Instagram feed widget adds work for the browser. Often one tag is installed twice, or an old ad platform's pixel is still there. The fix: list them all, remove what isn't needed and manage the rest through a single [Google Tag Manager](/en/blog/google-tag-manager-basics/).

## Priority checklist

Ordered by "big effect, low cost":

| # | What to do | How to check | Approx. time |
|---|---|---|---|
| 1 | Measure the mobile LCP of the ad landing page | PageSpeed Insights, Mobile tab | 10 minutes |
| 2 | Compress the first-screen image and convert to WebP | Image under 250 KB | 1 hour |
| 3 | Replace the slider with one static banner | The LCP element changed | 1 hour |
| 4 | Remove duplicate and unneeded scripts | Tag Assistant or the DevTools Network tab | 2 hours |
| 5 | Lazy-load images below the first screen | No image warnings in diagnostics | 1 hour |
| 6 | Set dimensions on images and banners | CLS below 0.1 | 1 hour |
| 7 | Cut fonts to 1–2 | Number of files loaded | 1 hour |
| 8 | Improve hosting or caching | Server response time | 1 day |
| 9 | Test the form and call button on a real phone | Send a request over mobile data | 15 minutes |
| 10 | After a month, compare the click-to-view gap again | Meta Ads Manager | 15 minutes |

Items 2–6 usually take one day and deliver most of the gain. Changing hosting or template is the next stage.

## If the site can't be fixed quickly

If the site can't be fixed quickly, you don't have to stop the ads. Options:

- **An Instagram lead form.** It opens inside the app and doesn't depend on your site's speed. Compare options in [lead form or messages](/en/blog/lead-form-or-messages/).
- **One lightweight landing page.** Making one ad page fast is far cheaper than fixing the whole site. The structure is in [a landing page that converts](/en/blog/landing-page-that-converts/).
- **For Google Ads:** Quality Score includes a "landing page experience" component ([Google Ads Help](https://support.google.com/google-ads/answer/2404197)). A useful, easy-to-use page works in its favour. More in [Google Ads Quality Score](/en/blog/google-ads-quality-score/).

## How to keep track

- **Monthly PageSpeed Insights:** log mobile LCP, Total Blocking Time and CLS for ad pages in Google Sheets.
- **In Meta Ads Manager,** put link clicks and landing page views side by side and watch the ratio. A sudden drop means something changed on the site.
- **Real-phone test.** Not on office Wi-Fi: open the ad link on an older phone over mobile data and send a request.
- **Search Console:** watch the groups of poor URLs in the Core Web Vitals report.

## Decision rules

- **If clicks turn into views poorly, fix speed first, creative second.** A good ad can't save a slow page.
- **Mobile LCP over 4 seconds: don't raise the budget.** Fix the page first, or you just multiply the losses.
- **Before adding any widget, ask "what does it cost in speed?"**
- **If fixing the site will take more than a week, switch temporarily to a lead form or a light landing page.**

## Common mistakes

- **Testing only the home page** while ads point elsewhere.
- **Concluding "it's fast" from an office computer on fast internet.**
- **Spending weeks pushing the score to 100**, when going from 70 to 90 may already be enough.
- **Uploading a new banner without checking its size**: one image can undo all the work.
- **Not measuring conversion.** Speed improved, but if requests aren't counted, you can't show the benefit. See [what is conversion rate](/en/blog/what-is-conversion-rate/).

## Questions and answers

### What speed is "enough"?

Use Google's LCP threshold as a guide: up to 2.5 seconds for real users. Beyond that, work on the offer and form usually pays more than further speed-ups.

### Can a site built on a website builder be fast?

Yes, if the template is light and images are prepared properly. Most problems come not from the builder itself but from heavy images and extra widgets.

### Does speed matter for SEO too?

Yes, but it isn't the main factor. Google recommends a good page experience, but content and relevance come first. In advertising, though, speed affects money directly.

### Why can't I see landing page views in Meta Ads Manager?

The metric is counted only when the Meta pixel is installed and working on the site. Check the pixel and add the column to your report.

## Conclusion

A slow site is an invisible hole in your ad budget: you pay for clicks, but some people leave without ever seeing your offer. Compressing images and dropping the slider and extra scripts is often a single day's work that noticeably lowers cost per lead. To find where your ads are losing money, book a free audit with Level Marketing and we'll review your ad account, site speed and request path together.

## More on this topic

- [Core Web Vitals: LCP, INP and CLS in plain language](/en/blog/core-web-vitals/)
- [A landing page that converts: the structure, block by block](/en/blog/landing-page-that-converts/)
- [What is conversion rate? How to calculate and improve it](/en/blog/what-is-conversion-rate/)
