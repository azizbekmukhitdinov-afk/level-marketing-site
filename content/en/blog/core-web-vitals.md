---
title: Core Web Vitals: LCP, INP and CLS in plain language
description: What Core Web Vitals are: LCP, INP and CLS thresholds, field vs lab data, checking in PageSpeed Insights and Search Console, and quick fixes for small business sites.
date: 2026-11-30
slug: core-web-vitals
type: article
tags: Core Web Vitals, website speed, SEO, PageSpeed Insights
key: core-web-vitals
rubric: target
---

Core Web Vitals are three metrics Google uses to measure how usable a page feels: LCP (how fast the main content loads), INP (how quickly the page responds to taps, clicks and typing) and CLS (how much things jump around while loading). They are calculated from real-user data, and Google treats them as part of a good page experience. Below we cover what each metric means, the thresholds, where to check them and how to fix the problems most common on small business sites in Uzbekistan.

## The three metrics and their thresholds

Google gives these boundaries on [web.dev](https://web.dev/articles/defining-core-web-vitals-thresholds):

| Metric | What it measures | Good | Needs improvement | Poor |
|---|---|---|---|---|
| LCP, Largest Contentful Paint | When the largest element on screen (banner, heading, image) appeared | up to 2.5 s | 2.5–4 s | over 4 s |
| INP, Interaction to Next Paint | How quickly the page responded to a click, tap or keypress | up to 200 ms | 200–500 ms | over 500 ms |
| CLS, Cumulative Layout Shift | How much content shifted during loading | up to 0.1 | 0.1–0.25 | over 0.25 |

Two important details. First, the assessment uses [the 75th percentile](https://web.dev/articles/vitals): at least 75% of visits must fall in the "good" zone, and mobile and desktop are measured separately. Second, on 12 March 2024 INP [replaced FID](https://web.dev/blog/inp-cwv-march-12) as a Core Web Vital. If an older article talks about FID, that is no longer the current standard.

## What each metric means in practice

**LCP: "has the page opened?"** Someone tapped your ad and is staring at a white screen. The largest element is usually a big banner or slider on the home page. On small sites, LCP is most often hurt by a 3–5 MB banner image, slow hosting or render-blocking scripts.

**INP: "is the button working?"** The user taps "Send request" and nothing happens for a second. The browser is busy: a chat widget, several analytics tags, an animated slider. On phones it is very noticeable.

**CLS: "what I was about to tap just moved."** Someone is reading, a banner slides in from the top, everything shifts down and they tap the wrong thing. Causes: images without set dimensions, late-loading ad blocks and pop-ups, font swaps.

## Field data vs lab data

Mixing these up is the most common confusion.

| | Field data | Lab data |
|---|---|---|
| Source | Real Chrome users (the CrUX report) | Lighthouse, one test load |
| Period | Last 28 days | One moment, right now |
| Where | Top of PageSpeed Insights, Search Console | Bottom of PageSpeed Insights, Chrome DevTools |
| Used for | Judging the real situation | Finding causes and testing fixes |
| Limitation | Low-traffic sites may have no data | Doesn't fully reflect real networks and phones |

According to the [PageSpeed Insights documentation](https://developers.google.com/speed/docs/insights/v5/about), the Core Web Vitals assessment passes when the 75th percentiles of LCP, INP and CLS are all good. The 0–100 "Performance" score is a lab score: 90 and above is good, 50–89 needs improvement, below 50 is poor. So a green 95 and "Core Web Vitals assessment failed" can appear on the same report.

Small sites often see "not enough data". That's not an error: there isn't enough traffic for CrUX statistics. In that case rely on the lab test and your own observations.

## How Core Web Vitals affect rankings

On its [Core Web Vitals page](https://developers.google.com/search/docs/appearance/core-web-vitals), Google says good scores align with what its core ranking systems seek to reward and recommends achieving them. But it is not a guarantee: a fast page that doesn't answer the query won't rise. Content and relevance come first; speed matters among similar pages and in whether a visitor stays. For the bigger picture, see [what is SEO](/en/blog/what-is-seo/).

For a business there is another reason: ads. You pay for every click, and a slow page loses part of those clicks. That calculation is covered in detail in [website speed](/en/blog/website-speed/).

## Illustrative example: a furniture shop website

The numbers are an illustrative example. A Tashkent furniture shop built its site on a website builder. Mobile results in PageSpeed Insights:

| Metric | Before | Main cause | Fix | After |
|---|---|---|---|---|
| LCP | 5.2 s | 4 MB slider, 5 large photos on the home page | One WebP banner (180 KB) instead of the slider, other images lazy-loaded | 2.3 s |
| INP | 380 ms | 3 chat widgets, analytics code installed twice | Kept one chat, removed duplicate code | 170 ms |
| CLS | 0.31 | Images without dimensions, a promo bar sliding in from the top | width/height on images, reserved space for the bar | 0.05 |

The work took about 2 days. Because field data covers 28 days, the change shows up in Search Console over several weeks, not instantly. In the meantime it makes sense to watch the lab test and the site's request conversion.

## Quick fixes for small sites

| Problem | Metric affected | Fix | Effort |
|---|---|---|---|
| Heavy JPG/PNG images | LCP | WebP/AVIF, crop to the needed size, compress | Easy |
| Slider in the first screen | LCP, CLS | One static banner | Easy |
| No dimensions on images and banners | CLS | width/height or aspect-ratio | Easy |
| Many chats and widgets | INP | Keep one, load it with a delay | Medium |
| Duplicate analytics and pixels | INP | Everything through one Tag Manager, remove duplicates | Medium |
| Slow or distant hosting | LCP | Faster plan, CDN, caching | Medium |
| Too many fonts | LCP, CLS | 1–2 fonts, only needed weights, font-display | Medium |
| Heavy builder template | All | Lighter template or rebuild | Hard |

For choosing between a builder and a developer, see [how to build a business website](/en/blog/how-to-build-a-business-website/).

## How to check it in practice

- **PageSpeed Insights.** Enter the page URL and read the "Mobile" tab first. The top is field data; the bottom is lab data and suggestions. Check not just the home page but the page your ads point to.
- **Google Search Console, Core Web Vitals report.** It groups similar URLs and shows which group is in the "poor" zone. Setup is in the [Google Search Console guide](/en/blog/google-search-console-guide/).
- **Chrome DevTools, Lighthouse and Performance panels.** For finding the problem script.
- **A Google Sheets log.** Monthly: date, page, LCP, INP, CLS (mobile), what changed. That way you'll know which change helped.

## Decision rules

- **Mobile first.** Instagram and Telegram ads are viewed mostly on phones, so treat the mobile result as your baseline.
- **LCP over 4 seconds: fix it before scaling ads.**
- **Poor CLS: check image dimensions and pop-ups first.** It's the cheapest fix.
- **Poor INP: count third-party scripts first.** Every widget has to pass the question "does it earn its place?"
- **Reached the good zone? Stop.** Squeezing 2.3 s down to 1.9 s usually pays less than work on content and ads.

## Common mistakes and myths

- **"Performance must be 100."** The score is a lab estimate; the goal is the good zone for real users.
- **Testing only on desktop.** Everything looks fine on fast office internet, not on a customer's phone.
- **Testing once and forgetting.** A new widget or banner goes in and the metrics drop again.
- **A pile of "speed plugins".** Several optimisers can conflict with each other and slow the site down.
- **Thinking speed is everything.** A fast page with an unclear offer still won't get requests.

## Questions and answers

### If Core Web Vitals are poor, will the site drop out of search?

No. Google puts content and relevance first. But good scores are part of the page experience Google recommends, and they affect whether visitors stay.

### Why does PageSpeed Insights say "not enough data"?

Field data comes from Chrome users' statistics over the last 28 days. If the site gets few visits, there isn't enough to report. Use the lab test and your own observations instead.

### Do I still need FID?

No. INP replaced it on 12 March 2024. Look at INP in reports and targets.

### How soon will fixes show up?

In the lab test, immediately. Field data in Search Console and PageSpeed covers 28 days, so a full update takes several weeks.

## Conclusion

Core Web Vitals answer three simple questions: does the page open fast, do buttons respond right away, and does the content stay put. On small sites most problems come from images, sliders and extra widgets, and they can be fixed in a day or two. If you want to know how much ad traffic your site is losing, book a free audit with Level Marketing and we'll review the site and the path from ad to request together.

## More on this topic

- [Website speed: how a slow page wastes your ad leads](/en/blog/website-speed/)
- [Google Search Console guide for business owners](/en/blog/google-search-console-guide/)
- [What is SEO? How to rank a website in Google and Yandex](/en/blog/what-is-seo/)
