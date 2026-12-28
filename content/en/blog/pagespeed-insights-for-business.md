---
title: PageSpeed Insights explained: read the report, fix 5 things
description: What PageSpeed Insights is, lab vs field data, the official LCP, INP and CLS thresholds, five fixes that matter and a before-and-after landing page example.
date: 2026-12-13
slug: pagespeed-insights-for-business
type: article
tags: pagespeed insights, website speed, core web vitals, landing page, lighthouse
key: pagespeed-insights-biznes-uchun
rubric: target
---

PageSpeed Insights (PSI) is Google's free tool: you enter a page address, it tests the page for phones and desktops and returns a list of what to fix. For a landing page that ads send traffic to, it matters, because a slow page does not turn a paid click into a lead. Below: how to read the report in 10 minutes, the official thresholds and the five fixes that pay off most.

## What PageSpeed Insights is and where to open it

Google runs the tool, and it opens in a browser at pagespeed.web.dev. According to the official documentation ([developers.google.com/speed/docs/insights/v5/about](https://developers.google.com/speed/docs/insights/v5/about)), PSI analyses how a page performs on mobile and desktop devices and gives recommendations for improving it. There is nothing to install: paste the address and press "Analyze".

People who search "PageSpeed Insights Google" or "PageSpeed Insights checker" are looking for this same page. "PageSpeed Insights API" is for developers: it lets you pull results automatically and test many pages in a row, with documentation on developers.google.com. A business owner does not need the API; the browser is enough.

### PageSpeed Insights vs Lighthouse: what is the difference

Many people search "PageSpeed Insights Lighthouse". In short: Lighthouse measures, and PSI runs it in Google's environment and adds data from real users. Numbers from your own computer will depend on your own connection, so do not compare them with PSI.

There are no AI features in PSI per the official documentation; if you want plain-language explanations, paste the recommendations (never passwords or private code) into ChatGPT, Claude or Gemini.

## Lab data vs field data: where most people go wrong

A PSI report contains two kinds of data, and they often seem to contradict each other.

| | Lab data | Field data (CrUX) |
|---|---|---|
| Source | Lighthouse: the page is loaded in a simulated environment | Chrome User Experience Report: real users |
| Period | a single test | the last 28 days |
| What it is for | finding what is broken | knowing how it really is |
| Mobile test | a mid-tier Moto G4 device and a mobile network emulation | real devices |

Per the documentation, if there is not enough data for the page, PSI falls back to data for the whole site (the origin); if that is also too thin, no real-user data is shown at all. That is why a new or small site has an empty "Field" block. It is not an error, just low traffic. In that case you rely on the lab numbers and also check speed yourself on a phone.

The lab test runs from Google's infrastructure, so it is not identical to a real phone in Tashkent. Open the page the way a customer would, on mobile internet.

## Mobile vs desktop: which one to look at

In the mobile test Lighthouse emulates a mid-tier Moto G4 phone on a mobile network; in the desktop test it emulates a computer on a wired connection. That is why the mobile score is almost always lower. Most people who arrive from ads use a phone, so make decisions on the mobile numbers. If desktop looks fine and mobile looks bad, you have a problem.

## The score and the Core Web Vitals thresholds

According to the documentation, a performance score of 90–100 is good, 50–89 needs improvement and 0–49 is poor. But the decision comes from three metrics, not from the score. Official thresholds on web.dev ([LCP](https://web.dev/articles/lcp), [INP](https://web.dev/articles/inp), [CLS](https://web.dev/articles/cls)):

| Metric | What it measures | Good | Needs improvement | Poor |
|---|---|---|---|---|
| LCP (Largest Contentful Paint) | loading of the largest element (usually the hero image or heading) | ≤ 2.5 s | 2.5–4 s | > 4 s |
| INP (Interaction to Next Paint) | response after a tap or click | ≤ 200 ms | 200–500 ms | > 500 ms |
| CLS (Cumulative Layout Shift) | how much page elements jump around | ≤ 0.1 | 0.1–0.25 | > 0.25 |

For a page to count as passing, all three metrics must be good at the 75th percentile of page views ([web.dev/articles/vitals](https://web.dev/articles/vitals)). Mobile and desktop are assessed separately. More detail: [Core Web Vitals: LCP, INP and CLS in plain language](/en/blog/core-web-vitals/).

## How to read a PageSpeed Insights report in 10 minutes

1. **0–1 minute.** Enter the landing page address and choose the "Mobile" tab.
2. **1–3.** Look at the "Discover what your real users are experiencing" block. If data is there, write down the 75th-percentile values of LCP, INP and CLS.
3. **3–5.** Write down the lab metrics: LCP, CLS, Total Blocking Time. These numbers, not the score.
4. **5–8.** Open "Opportunities" and "Diagnostics". Take the top 2–3 recommendations and leave the rest for now.
5. **8–10.** After each fix, run the test again. A single result can fluctuate, so measure 2–3 times and record the average.

## The 5 fixes that give the most

| # | Fix | What it gives | How it is done |
|---|---|---|---|
| 1 | Images | lower LCP | resize to the displayed size, WebP, compression |
| 2 | Fonts | less loading and shifting | 1–2 fonts, only the weights you need, a system font |
| 3 | Third-party scripts and pixels | lower INP and blocking | remove unneeded chatbots, widgets, old analytics |
| 4 | Hosting | faster server response | decent hosting, caching, CDN |
| 5 | Lazy load | lower images load later | enable only for images below the first screen |

**Images.** The most common reason for a slow landing page: a 3–5 MB phone photo placed on the first screen. Resize it to the size it is shown at and convert it to WebP. A practical route: [TinyPNG for business: free limits, WebP and a 18 MB to 2 MB page](/en/blog/tinypng-for-business/).

**Fonts.** Every font weight (regular, bold, italic) is a separate file. Five or six files from a designer slow the site down. Two weights are usually enough. On choosing fonts: [Google Fonts explained: licence, Uzbek letters and a font pair](/en/blog/google-fonts-for-business/).

**Third-party scripts.** Each chat widget, old counter or unused analytics tag keeps the browser busy and slows the response to a tap (INP). Do not remove the pixel: your ads rely on its data. Remove the extras. Setup order: [Meta Pixel and Conversions API: 2026 setup guide and changes](/en/blog/meta-pixel-and-conversions-api/).

**Hosting.** If "server response time" is at the top of the recommendations, fixing images and fonts will help little. Then talk to your developer about changing hosting or enabling caching.

**Lazy load.** Useful for images below the first screen. But "lazy loading" the main image on the first screen can make LCP worse, because LCP is not counted until the image has loaded. Check the current recommendation on web.dev. General context: [Website speed: how a slow page wastes your ad leads](/en/blog/website-speed/).

## From Level Marketing's experience: why a speed check protects your ad budget

Level Marketing is a marketing agency in Tashkent, 3 years old: 25+ specialists, more than 200 projects and over $700,000 of ad budgets managed in Meta ad accounts. From an advertiser's seat the rule is simple: an ad buys the click, and the page produces the lead. So before raising a budget, checking the page is the cheapest step you can take.

Across our ad accounts, the average cost per lead (Meta lead-form ads, up to November 2026) depends on the niche:

| Niche | Average cost per lead |
|---|---|
| Electronics and tools stores | $0.39 |
| Education | $1.59 |
| B2B and production | $1.89 |
| Real estate and construction | $2.02 |

These are ad numbers, not sales. One conclusion follows: a Tashkent-only audience costs more than the whole country in most niches, for example $0.68 against $0.45 for tools stores. Where the audience is expensive, every lost click is expensive too, so a slow landing page hurts hardest those who advertise to Tashkent specifically.

A practical tip: before launching a new landing page, open it on your own phone over mobile internet and run the mobile test in PSI 2–3 times. If the page is not visible within 2–3 seconds, hold the ads. Check the form as well: a large share of lost leads is lost after the visitor has already arrived. Replying to a lead within 30 minutes is the same logic continued: a fast page and a fast answer work together.

Our public case for an electronics store: [iComfort case: Instagram and paid ads for an electronics store](/en/blog/case-icomfort/). If your landing page speed or your ad results are unclear, [leave a request for a free audit](/en/request/).

## Example: a landing page before and after (illustrative)

This is an illustrative example, not a real client. A landing page used for ads, mobile lab test:

| Metric | Before | After |
|---|---|---|
| Hero image size | 4.2 MB | 180 KB |
| LCP | 5.8 s | 2.3 s |
| CLS | 0.24 | 0.04 |
| Third-party scripts | 9 | 4 |
| Score | 38 | 81 |

What changed: the hero image was converted to WebP and resized; fonts went from 4 to 2; an unused chat widget and an old counter were removed; images were given an exact height (for CLS). Per the documentation, images and videos without set dimensions are a common cause of layout shifts, because the browser cannot reserve space for them in advance.

Now the ad maths. Say the budget is $500 and 1,000 clicks reach the page. If 25% of visitors leave a slow page before it loads, 250 clicks are wasted: roughly $125 spent on a page nobody saw. After the speed-up that share drops to 10%, losses fall to 100, and 150 more people reach the form. Even if the form conversion stays the same, the number of leads rises from 750 to 900. The numbers are illustrative, but the logic is clear: speed changes the cost of a lead, not the cost of a click.

## Why a score of 100 is not the goal

100 is not the goal because the score is one lab test, while a real customer is on another device and network. The target for an ad landing page: on a real phone the page is visible in 2–3 seconds and the form works. If you remove the pixel, the form or an important block to reach 100, the leads disappear with them.

Decision table:

| Situation | Decision |
|---|---|
| Score 90+ and LCP ≤ 2.5 s | do not spend time on speed, improve the copy and the offer |
| Score 50–89, LCP 2.5–4 s | make 2–3 fixes (images, scripts) |
| Score < 50 or LCP > 4 s | pause the ads and fix the page |
| Field is empty | lab test + your own test on a phone |

Copy, offer and form matter as much as speed: a fast but unclear page does not produce leads either. On structure: [A landing page that converts: the structure, block by block](/en/blog/landing-page-that-converts/). Page experience data is also visible in Google Search Console: [Google Search Console guide for business owners](/en/blog/google-search-console-guide/).

## Questions and answers

### Is PageSpeed Insights free?

The official documentation lists no fee for using PSI, and it opens in a browser at pagespeed.web.dev. Check the current terms on the site itself.

### Why is there no "Field data"?

A small or new page does not collect enough real-user data. PSI first falls back to data for the whole site (the origin), and if that is missing too, no real data is shown. Use the lab numbers.

### Why do mobile and desktop scores differ?

The mobile test emulates a mid-tier phone on a mobile network, the desktop test a wired connection. People from ads are mostly on phones, so look at the mobile numbers.

### What if the score is different every time?

Lab results can fluctuate. Measure 2–3 times, take the average and watch LCP and CLS instead of the score.

## Conclusion

PageSpeed Insights is free and simple: enter the address, open the mobile test, read LCP, INP and CLS, make 2–3 fixes and measure again. What matters is not 100 points but speed on a phone and a working form. If you are not sure your landing page is eating your ad budget, leave a request for Level Marketing's free audit.

## More on this topic

- [Website speed: how a slow page wastes your ad leads](/en/blog/website-speed/)
- [TinyPNG for business: free limits, WebP and a 18 MB to 2 MB page](/en/blog/tinypng-for-business/)
- [Google Search Console guide for business owners](/en/blog/google-search-console-guide/)
