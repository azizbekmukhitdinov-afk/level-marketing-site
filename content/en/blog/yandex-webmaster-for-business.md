---
title: Yandex Webmaster: add a site, verify it, first-week checklist
description: Yandex Webmaster explained for business owners in Uzbekistan: how to add and verify a site, sitemap, region, IndexNow, the queries report and a first-week checklist.
date: 2026-12-13
slug: yandex-webmaster-for-business
type: article
tags: Yandex Webmaster, Yandex, SEO, indexing, sitemap
key: yandex-webmaster-biznes-uchun
rubric: target
---

Yandex Webmaster is the tool Yandex gives site owners to see how its search engine finds and shows their pages: indexing status, search queries, technical errors and regional settings. If your customers in Uzbekistan use Yandex search or Yandex Maps, the tool shows what Yandex sees on your site and what you should fix.

## What Yandex Webmaster is and who it is for

According to [Yandex's own help](https://yandex.com/support/webmaster/en/service/info), the service lets you track indexing, search ranking and the technical state of a site. Its sections include search queries (positions, impressions, clicks, CTR), site diagnostics, indexing (robot visit frequency, reindexing requests, sitemap notifications), links, search results appearance (sitelinks and site region), notifications, tools (robots.txt, sitemap and markup checks) and an API.

The official page does not state a price, and it does not list a paid plan. Check the current terms inside the service. The tool is about Yandex search only; it tells you nothing about Google.

## Why a business in Uzbekistan needs it

Part of the audience in Uzbekistan searches in Russian and uses Yandex search and Yandex Maps. No market-share number is given here, because no source linked on this page states one; look at your own analytics instead. If visits from Yandex are visible there, or customers find you on Yandex Maps, the tool pays back the half hour it takes to connect.

It also warns you early. If a site update accidentally closes the site to search robots, the diagnostics show it before the phone goes quiet.

## How to add a site to Yandex Webmaster

1. Sign in with a Yandex account and add your site address. Add the exact version you use: `https://example.uz` and `https://www.example.uz` count as different sites, and every subdomain is verified separately.
2. Click "Verify ownership" and choose a method.
3. Wait for the check, then open the dashboard.

Per the [official page on verifying rights](https://yandex.com/support/webmaster/en/service/rights), the methods are:

| Method | What you do | Typical trouble |
|---|---|---|
| HTML file (recommended) | Put the provided file in the site root | The file must contain only the provided code; the CMS must not add anything |
| Meta tag | Add the tag to the `head` of the home page | Tag placed outside `head` or only on an inner page |
| DNS TXT record | Add the TXT record to the domain's DNS | DNS can take long; "www" and non-"www" differ |

The server must answer Yandex robots with "200 OK". A redirect to a page that returns 200 is a common reason for failure. Verification can take up to 24 hours, and rights may be reset if the code is removed, so leave it in place. If someone else owns the site, they can give you access under Settings and then Access rights instead.

## Yandex Webmaster login and access for a team

Yandex Webmaster login uses a Yandex account. For a company site, do not tie ownership to a single employee's personal account. Verify with a company address or give access to a second person under Access rights, so a departure does not lock you out.

## Sitemap and IndexNow: telling Yandex about pages

A sitemap is a file listing your pages. The [official sitemap page](https://yandex.com/support/webmaster/en/indexing-options/sitemap) says to enter the file address on the Sitemap files page. The file enters a queue, and the robot may take up to two weeks to download it. You can also add a `Sitemap:` line to robots.txt, and you should not block the sitemap with Disallow.

IndexNow is a way to notify Yandex about new, changed or deleted pages without waiting for the crawler. Per [Yandex's IndexNow page](https://yandex.com/support/webmaster/en/indexing-options/index-now), you generate a key, place a key file on the site and send URLs by GET (one) or POST (many), or use a CMS plugin. The page states that this does not guarantee indexing. For a small site, "Page reindexing" in Webmaster is the simpler alternative.

## Site region: why it matters for a local business

[Yandex's page on site region](https://www.yandex.com/support/webmaster/en/site-geography/site-region) explains that you set it under Display in the search, then Site region: choose a city or region, add a link to a page with contact details, and save. Moderation takes from several days to several weeks. A region does not remove the site from results in other regions, and in general only one region can be assigned.

The same page gives practical rules: a single-region business chooses that region; a business with offices in several regions uses one region covering all of them, or sets a region per domain or subdomain; delivery businesses list the delivery cities on the site. Whether Uzbekistan or Tashkent appears in the region list is something to check in the interface; the help page does not list it. Also keep a phone and a physical address on the site, because the region is determined from them.

## The search queries report

The report shows impressions, clicks, CTR, average position and average click position. The [help page](https://yandex.com/support/webmaster/en/service/queries-analytic) notes limits: impressions and clicks are counted only up to the 50th position, and clicks come only from search results, so they will not match Yandex Metrica sessions exactly.

Reading rule: sort by impressions, then look at queries with many impressions and low CTR. Those are pages where you are visible but the snippet does not persuade. Fix the title and description of that page first.

Illustrative example: a dental clinic page shows 12 000 impressions and 360 clicks in a month, so CTR is 3 %. A second page has 3 000 impressions and 240 clicks, CTR 8 %. The first page is the better candidate for a title rewrite: improving CTR from 3 % to 4 % on 12 000 impressions adds 120 clicks without any new position.

## Diagnostics and recommendations

The Recommendations section lists concrete issues. The official list includes: site region not set, missing robots.txt or errors in it, no sitemap, sitemap errors, missing title or description, identical titles and descriptions on different pages, wrong handling of deleted pages (no 404), and a site not optimised for mobile. Each recommendation has fix steps.

## From Level Marketing's experience: a practitioner's view of search tools

Level Marketing is a marketing agency in Tashkent. We are three years old, with 25+ specialists across targeting, SMM, video and analytics, and more than 200 projects behind us.

Our process has six steps: brief and point A, strategy with plan versus actual, content, launch, optimisation, and a report with point B. A tool like Yandex Webmaster is most useful at the first and the last step. At the start it gives a baseline: how many pages are indexed, which queries already bring impressions. At the end it gives a comparison that does not depend on anyone's opinion.

Write the baseline down on day one. Three numbers are enough: pages in the index, impressions per month and clicks per month for your main query group. Without them, "SEO is working" cannot be checked in three months.

Many owners connect the service once and forget it. In practice the value comes from ten minutes a month: did impressions grow, did new errors appear, is the region right. If you also run content or ads, review search on the same rhythm: in every direction we work in (targeting, SMM, video, analytics) the final question is the same: did a person find you and leave a request?

Then separate the tools by question.

| Question | Where to look |
|---|---|
| Does Yandex see and index my pages? | Webmaster, Indexing |
| What do people type before they find me? | Webmaster, search queries |
| What did visitors do after arriving? | Your analytics and CRM |
| Did a request turn into a deal? | Your CRM |

We present results to clients in a monthly report in the client's office, so a clear baseline from week one makes that report honest. If you want us to look at how your site appears in search, [request a free audit](/en/request/).

## Webmaster and Google Search Console: what each shows

| Criterion | Yandex Webmaster | Google Search Console |
|---|---|---|
| Search engine | Yandex | Google |
| Ownership check | HTML file, meta tag, DNS TXT | Similar methods (see the Search Console guide) |
| Search queries report | Impressions, clicks, CTR, positions up to 50th | Queries, clicks, impressions, position for Google |
| Region setting | Yes, site region with moderation | See the Search Console guide |
| Fast notification of new pages | IndexNow, sitemap | Sitemap |

Connect both: they answer for two different search engines. Our [Google Search Console guide](/en/blog/google-search-console-guide/) covers the second.

## First-week checklist

- Day 1: add the site, verify ownership, add a second owner.
- Day 1: add the sitemap and confirm robots.txt does not block it.
- Day 2: set the site region and check that the phone and address are on the site.
- Day 3: read the Recommendations and fix missing titles, descriptions and 404 handling.
- Day 5: connect IndexNow or a plugin if the site adds pages often.
- Day 7: record the baseline: indexed pages, impressions, clicks.
- Next: add your business to maps, as in [Ranking higher on Yandex Maps](/en/blog/yandex-maps-promotion/), and see demand in [Yandex Wordstat](/en/blog/yandex-wordstat-guide/).

## Questions and answers

### Is Yandex Webmaster free?

The official overview page does not list a price or tariffs. Check the current terms in your account.

### How long does verification take?

Up to 24 hours according to the help page. A meta tag may appear within minutes; DNS changes can take longer.

### Does it work with Latin and Cyrillic Uzbek queries?

The report shows the queries that triggered impressions, whatever the spelling. See [Uzbek search: Latin, Cyrillic and Russian-language queries](/en/blog/uzbek-search-latin-cyrillic/).

### Is there an API?

Yes, the overview lists an API for the service's functions without the web interface.

## Conclusion

Yandex Webmaster takes half an hour to set up and gives you a baseline plus early warnings. Verify the site, add a sitemap, set the region, and record three numbers before you change anything on the site. If you want an expert to check how your site is seen in search, ask Level Marketing for a free audit.

## More on this topic

- [Google Search Console guide for business owners](/en/blog/google-search-console-guide/)
- [Yandex Wordstat: estimating demand in Tashkent and Uzbekistan](/en/blog/yandex-wordstat-guide/)
- [Ranking higher on Yandex Maps: listing, reviews and ads](/en/blog/yandex-maps-promotion/)
