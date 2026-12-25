---
title: What is a CDN? How it works and speeds up a website
description: What is a CDN: a network that serves website files from servers close to visitors. How caching works, when you need it, setup steps and what to check.
date: 2026-12-25
slug: what-is-a-cdn
type: article
tags: CDN, website speed, caching, hosting
key: cdn-nima
rubric: biznes
cohort: biz
---

A CDN, or content delivery network, is a set of servers in many places that store a site's images, video, CSS and JavaScript and deliver them from a convenient point near the visitor. Files arrive from nearby instead of a distant main server, so pages load faster and the main server carries less load.

## How a CDN works

Your site lives on the main server, called the origin. CDN points, called edges, keep copies of files. When the first visitor asks, the edge fetches the file from the origin and saves it, then serves later visitors from the copy. Cache-control headers set how long the copy is kept.

After you update a file, an old copy may linger. That is why you purge the cache or add a version to the file name.

## What to cache and what not

| Content | Cache on CDN | Reason |
|---|---|---|
| Images, fonts, CSS, JS | yes | the same for everyone |
| Video | yes | large size |
| Home page HTML | conditionally | short time if it changes often |
| Account pages, basket | no | different for each user |
| Payment page | no | security |

Wrong caching can show one person's data to another, so exclude private pages.

## What a CDN speeds up and what it does not

A CDN cuts delay caused by distance and speeds file delivery. If a page is slow because of heavy images, extra scripts or a slow database, it will not fully help. Measure the cause first; our article on [website speed](/en/blog/website-speed/) covers it.

## When you need one

When your audience spans several countries, you have many images and videos, traffic jumps during promotions or you want extra protection against attacks. A small site serving only Tashkent may be fine with good local hosting. See [domains and hosting](/en/blog/what-are-domain-and-hosting/).

## How to choose a CDN service

Do not look only at price. Ask whether there is a location near your customers, whether an SSL certificate is included, whether you can purge the cache by hand, how clear the statistics are and which language support uses. Decide whether you need attack protection or just speed. With a trial, test on one small section and compare measurements, not impressions, and check how excess traffic is billed.

## From Level Marketing's experience: slow pages eat ad money

Level Marketing is a Tashkent marketing agency with three years of work, more than 25 specialists and over $600,000 of ad budgets managed. In real estate and construction our average lead costs $2.02, $1.29 across the whole country and $2.75 in the regions. With a wide audience, a page must open quickly on a phone in a remote district too.

Our tip is to test the page on mobile internet before launching ads, compress images and only then consider a CDN. Set up replying to enquiries within 30 minutes as well. We can check your landing page and ad path in a [free audit](/en/request/).

Repeat the check before every promotion, because a slow page on a busy day wastes the ad budget.

Speed does not guarantee results, but it removes losses that are easy to prevent.

## Setup steps

1. Measure and record current speed.
2. Compress images and remove unneeded scripts.
3. Choose a service by price, locations, SSL and attack protection.
4. Change DNS records as instructed.
5. Set cache rules and exclude private pages.
6. Measure again and test your forms.

Plans change, so read current terms on the service's official page.

## Risks and limits

A DNS mistake can take the site offline, so keep a copy of old records. An outage at the provider affects your site. The countries your data passes through may matter under personal data rules.

## How to measure the result

Before and after, measure the same page several times in the same conditions: load time, when the main image appears and when the form is ready. Test from different cities and on mobile data and check what share of requests is served from cache. If numbers do not improve, the cause is probably elsewhere.

## Common mistakes

Setting a very long cache time so customers see a new price late; caching account pages; leaving SSL half configured and triggering browser warnings; and adding a CDN without compressing heavy images. Watch error logs for a few days after switching on, and temporarily disable caching to find the cause of a fault.

## A simple routine for small businesses

Without an IT specialist, ask your hosting provider whether a CDN is built in, often switched on with one button. Then check the home page, a product page and the enquiry form, note where to turn it off and keep access to settings within your company.

Getting pages into search: [Website indexing: why a page is not in Google](/en/blog/website-indexing/). Checking a page before launch: [Website design checklist: 30 points to tick before launch](/en/blog/website-design-checklist/).

## Questions and answers

### Does a CDN replace hosting?

No, you still need the main server; the CDN helps it.

### Is it free?

Some services offer a free plan with limits.

### Does it affect SEO?

Better speed helps but guarantees no rankings.

### Why purge the cache?

So the updated file shows immediately.

## Conclusion

A CDN brings files closer to visitors. It does not solve every speed problem, so measure first. To check that your ads and site work together, use the free audit.

## More on this topic

- [What are a domain and hosting? Costs and checklist](/en/blog/what-are-domain-and-hosting/)
- [Website speed: how a slow page wastes your ad leads](/en/blog/website-speed/)
- [How to build a business website: site builder, AI or developer](/en/blog/how-to-build-a-business-website/)
