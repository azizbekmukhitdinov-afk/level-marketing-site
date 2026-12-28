---
title: What is GTmetrix: website speed test, report and 5 fixes
description: What GTmetrix is, free and paid plans (December 2026), how to read LCP, TBT, CLS and the waterfall, how it differs from PageSpeed, and 5 fixes for your developer.
date: 2026-12-13
slug: gtmetrix-for-business
type: article
tags: GTmetrix, website speed, LCP, waterfall, Core Web Vitals
key: gtmetrix-biznes-uchun
rubric: biznes
---

GTmetrix is an online service that opens a web page in a real browser and measures its speed: it gives a grade, the LCP, TBT and CLS figures and a waterfall table showing when each file loaded. Below is how to read the report, the plans and five concrete fixes to hand to a developer.

## What GTmetrix does

You enter an address, GTmetrix opens the page from the server you choose and records what loaded and how long it took. The result is a check-up of one page: an overall grade, key metrics, a list of fixes and the waterfall.

GTmetrix is operated by WP Media SAS (part of group.one). Registration is free and needs no card: the official page says "Try for FREE – No credit card required".

### GTmetrix speed test: what the report shows

The report contains:

- **Performance and Structure scores**, the overall grade; in the Structure tab the audits are ordered by impact;
- **Web Vitals**: LCP, TBT, CLS;
- **Waterfall**: every request on a timeline;
- **Video and graphs**: how the page is drawn.

By the official FAQ, 100% is not a realistic goal: a green score generally means the site is well optimised and you do not have to fix everything. Start with the audits in the Summary tab.

## LCP, TBT and CLS in plain language

| Metric | What it measures | Good threshold |
|---|---|---|
| LCP (Largest Contentful Paint) | when the largest element (usually the hero image or heading) is visible | 2.5 seconds or less |
| TBT (Total Blocking Time) | how long the page is "frozen" by JavaScript | under 200 milliseconds |
| CLS (Cumulative Layout Shift) | how much elements jump during loading | 0.1 or less |

The thresholds come from Google's official articles on web.dev (LCP: web.dev/articles/lcp, CLS: web.dev/articles/cls, TBT: web.dev/articles/tbt). TBT is a lab metric; Google's field metric for real users is called INP. More on the trio: [Core Web Vitals](/en/blog/core-web-vitals/).

A simple reading: a large LCP means a heavy image or slow server; a large TBT means extra scripts (chat, pixels); a large CLS means images and banners without set dimensions.

## GTmetrix vs PageSpeed Insights: lab and field

The GTmetrix FAQ explains the difference: PageSpeed Insights shows real Chrome user data (CrUX), while GTmetrix runs a synthetic (lab) test in a controlled environment. So the scores differ between the two, and that is not an error.

| Question | GTmetrix | PageSpeed Insights |
|---|---|---|
| Data type | lab test | lab + real users (CrUX) |
| Test location | a server of your choice | Google's server |
| Waterfall | detailed | simplified |
| Useful for | finding the cause and verifying a fix | what users actually experience |

A practical rule: take the truth from the PageSpeed field data and find the cause in the GTmetrix waterfall. PageSpeed has its own article: [PageSpeed Insights explained](/en/blog/pagespeed-insights-for-business/).

## GTmetrix plans and free limits (as of December 2026)

The official pricing page (gtmetrix.com/pricing.html) shows four paid PRO plans (prices in USD per month with yearly billing):

| Plan | Price | On-demand tests | Monitoring | Locations |
|---|---|---|---|---|
| Lite | $4.99 | 50 / month | 1 slot | 5 |
| Core | $9.99 | 150 / month | 3 slots | 10 |
| Advanced | $24.99 | unlimited* | 10 slots, hourly | 33 |
| Expert | $49.99 | unlimited* | 50 slots, hourly | 33 |

*"Unlimited" comes with a fair-use policy. The page has a monthly/yearly toggle, with "2 months free" on yearly billing, and a 14-day money-back guarantee. Payment is by cards and PayPal; the page does not say whether payment from Uzbekistan works, so test it first.

On a free (Basic) account, per the FAQ, you can monitor only 1 URL, daily, weekly or monthly. Which test locations the free account can use is marked in the "Standard" and "Premium" location lists, so open the official locations page before choosing.

Extra: GTmetrix has an MCP server that lets AI assistants run tests directly (as described on the official page). The plans list API/MCP credits.

## Where to test from

GTmetrix has 126 test servers in 33 locations, but the list has no Central Asian city. The nearest are Dubai, Tel Aviv, Frankfurt, Warsaw, Pune and Chennai. If your customers are in Uzbekistan, do not rely on one point: test from Dubai or Frankfurt, then from one or two other locations and take the average. The farther the server, the slower the result may look compared with reality, so do not change the location when comparing before and after.

## From Level Marketing's experience: after the ad, the page has to be fast

We are a marketing agency in Tashkent: 3 years in business, 25+ specialists (ads, SMM, video, analytics), more than 200 projects and over $700,000 of ad budgets in Meta accounts.

In advertising every lead costs money. Across our ad accounts the average lead cost (lead-form ads) is $1.59 in education, $0.39 in electronics and tool stores and $1.89 in B2B and production. If an ad sends people to a website, a slow page loses that money directly: the person clicked, the charge went through, and the form never opened.

| Niche | Average lead cost across our ad accounts |
|---|---|
| Education | $1.59 |
| B2B and production | $1.89 |
| Electronics and tool stores | $0.39 |

A practical rule follows: before launching ads, test the page the ads lead to in GTmetrix (once with a mobile profile, once with a desktop one); if LCP is above 4 seconds, fix the page before raising the budget. If the site is not ready, Meta's built-in lead form also works: it does not depend on site speed. More on how speed affects ads: [website speed](/en/blog/website-speed/).

One more rule: judge lead cost and page speed together. If a lead in your niche costs about $1.5 and the page loses part of its visitors before the form opens, the real cost per lead is higher than the figure on the report. Our process goes in steps: brief and point A, strategy, content, launch, optimisation, report. It makes sense to put the page check before launch, not into optimisation after the money is already spent.

We can look at where your ads lead and how that page performs during a free audit: [request it here](/en/request/).

## Your first test: a 15-minute plan

1. Create an account on gtmetrix.com and enter the address of the page your ads lead to (not the home page).
2. In Analysis Options choose a location (for example Dubai) and a mobile profile; note these settings for repeat tests.
3. Save the result: put the grade, LCP, TBT, CLS and page weight in a table.
4. Mark the 5 heaviest files in the waterfall.
5. Give the task to a developer and re-test with the same settings after the fix.

That keeps the before-and-after comparison honest: if the settings change, the figures cannot be compared.

## Reading the waterfall: 6 steps

The waterfall is a horizontal bar for each file (HTML, CSS, image, script). The longer the bar, the longer the file took. The reading order:

1. **The first row**: the main HTML. A long wait (TTFB) points to the server or hosting.
2. **Sort by size**: the 5 heaviest files are usually images and scripts.
3. **Blocking resources**: CSS and JS loaded before the first paint.
4. **The LCP element**: when the hero image is requested and when it finishes.
5. **Third-party domains**: chat widget, pixels, fonts, maps.
6. **Gaps**: breaks between bars mean something is waiting for something else.

## 5 fixes to give the developer

| No. | Fix | What it improves | How to check |
|---|---|---|---|
| 1 | Shrink the hero image and convert it to WebP/AVIF | LCP | image around 200 KB |
| 2 | Delay or remove third-party scripts | TBT | fewer requests |
| 3 | Turn on caching and compression (Brotli or gzip) | overall load | opens fast on a repeat visit |
| 4 | Speed up the server response (cache, better hosting) | TTFB, LCP | first waterfall row is short |
| 5 | Set dimensions on images and banners, preload fonts | CLS | page does not "jump" |

A sample task for the developer:

> Page: [address]. GTmetrix, Dubai server, mobile profile. Now: LCP 5.8 s, TBT 900 ms, CLS 0.32, size 6.2 MB, 112 requests. Goal: LCP ≤ 2.5 s, CLS ≤ 0.1. To do: 1) hero image from 2.8 MB to 200 KB, WebP; 2) load the chat and two pixel scripts after the page has loaded; 3) cache and compression; 4) width/height on images; 5) a server response (TTFB) report. After the fixes re-test from the same location with the same profile.

If you want ChatGPT, Claude or Gemini to polish the text, copy the names and sizes of the 10 heaviest waterfall rows and ask "write a short task for a developer, ordered by priority". Here AI only prepares the text; the testing and fixing are the work of GTmetrix and the developer.

## Before and after: an illustrative example

The figures below are an illustrative example, not research.

| Metric | Before | After |
|---|---|---|
| LCP | 5.8 s | 2.4 s |
| TBT | 900 ms | 180 ms |
| CLS | 0.32 | 0.04 |
| Page size | 6.2 MB | 1.8 MB |
| Requests | 112 | 48 |

Now the money (illustrative): a click costs $0.50, so 1,000 clicks = $500. At a 2% page conversion that is 20 leads, $25 each. If conversion rises to 3% after the speed-up, that is 30 leads at about $16.70 each. Conversion depends on much besides speed, so the calculation only shows the order of magnitude; check your own numbers in analytics: [Google Analytics 4 basics](/en/blog/google-analytics-4-basics/).

## GTmetrix alternatives

PageSpeed Insights, Lighthouse in Chrome DevTools and WebPageTest are used instead of or next to GTmetrix. Choose by task rather than "better or worse": PageSpeed for real user data, GTmetrix or WebPageTest for a detailed waterfall and a choice of location. If you plan to build or update a site, add speed items to the [website design checklist](/en/blog/website-design-checklist/).

## Questions and answers

### Is GTmetrix free?

Registration and a basic test are free and need no card. PRO plans add monitoring, more locations and test volume (from $4.99 on yearly billing).

### Why does the GTmetrix score differ from PageSpeed?

PageSpeed shows real user data (CrUX) while GTmetrix is a lab test. Test location, device and network speed also affect the result.

### Must I reach a score of 100?

No. By the GTmetrix FAQ, 100% is not realistic; improve LCP, TBT and CLS first.

### Does GTmetrix test mobile?

Yes, mobile testing is listed in the PRO plans and the device is chosen in the analysis options. Check what the free account offers inside the account.

## Conclusion

GTmetrix shows why a page is slow: the LCP, TBT and CLS figures and the waterfall are enough to brief a developer precisely. A free account is enough to start; use it together with PageSpeed and keep the test location fixed. To check the speed of the page your ads lead to, use Level Marketing's free audit.

## More on this topic

- [PageSpeed Insights explained: read the report, fix 5 things](/en/blog/pagespeed-insights-for-business/)
- [Core Web Vitals: LCP, INP and CLS in plain language](/en/blog/core-web-vitals/)
- [Website speed: how a slow page wastes your ad leads](/en/blog/website-speed/)
