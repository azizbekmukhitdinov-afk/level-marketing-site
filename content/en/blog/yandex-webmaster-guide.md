---
title: Yandex Webmaster guide: adding a site, region and indexing
description: How to use Yandex Webmaster: add and verify your site, set Tashkent as its region, submit a sitemap, read indexing and search query reports, and what to check every month.
date: 2026-12-01
slug: yandex-webmaster-guide
type: article
tags: Yandex Webmaster, SEO, indexing, sitemap, Yandex
key: yandex-vebmaster
rubric: target
---

Yandex Webmaster is a free panel through which a site owner "talks" to Yandex search. It shows which pages of your site are in the index, which queries the site appears for and which errors the crawler has found. In Uzbekistan part of Russian-language search goes through Yandex, so watching only Google means missing some of your customers. Below is the routine, from adding the site to the monthly check.

## What Yandex Webmaster gives you and who needs it

Webmaster is not an advertising tool; it is a measurement and diagnostics panel. Its closest equivalent at Google is [Google Search Console](/en/blog/google-search-console-guide/). Connect both: Yandex and Google index pages differently, and the same site behaves differently in each.

Who needs it most:

- services people search for in Russian: repairs, clinics, training centres, moving companies;
- sites with many pages: online stores, catalogues, blogs;
- businesses that moved to a new platform or changed domain, because errors pile up exactly at such moments.

Even a one-page site needs Webmaster, at least for security and violation alerts.

## Step 1: add the site and verify ownership

Log in to webmaster.yandex.ru with a Yandex account and enter the full site address: with https, and with or without www exactly as your site opens. Yandex then asks you to prove you own it. The [Yandex help centre](https://yandex.ru/support/webmaster/ru/service/rights) lists these methods:

| Method | What to do | Best for |
|---|---|---|
| HTML file | Put the issued file in the site root (the method Yandex recommends) | A developer with hosting access |
| Meta tag | Add a tag to the head of the home page | Sites on website builders |
| DNS TXT record | Add a TXT record in domain settings | If you control the domain panel |
| Tag manager | Install via Yandex Metrica tag manager or Google Tag Manager | If a tag manager already runs |

According to the help centre, verification can take up to 24 hours. Tip: never delete the verification code. If a site rebuild drops the meta tag or file, you may lose access.

Use a company account, not an employee's personal email. Give your developer or agency separate access, so the site is not left "ownerless" when someone leaves.

## Step 2: set the site region

Region is the setting Tashkent businesses forget most often. For location-dependent queries ("air conditioner repair", "dentist near me") Yandex prefers sites tied to the user's region. [According to Yandex help](https://yandex.ru/support/webmaster/ru/site-geography/site-region), you can set the region in Webmaster or via your Yandex Business listing, and a moderator then reviews it.

Which region to choose:

- you serve Tashkent: Tashkent;
- you deliver nationwide: Uzbekistan;
- each city has its own subdomain: give each one its own region.

To pass moderation, your address and phone number should be visible on the site, usually on a Contacts page. A region does not remove the site from results in other regions; Yandex states this explicitly. It simply helps in location-dependent search in your own city. How this links to your map listing is covered in [Ranking higher on Yandex Maps](/en/blog/yandex-maps-promotion/).

## Step 3: sitemap and robots.txt

A sitemap is the list that tells the crawler "here are my pages". Add it on the sitemap files page in the Indexing section, or point to it with the Sitemap directive in robots.txt. [Yandex says](https://yandex.ru/support/webmaster/ru/indexing-options/sitemap) an added file enters a queue and the crawler loads it within two weeks. File statuses:

| Status | Meaning | Action |
|---|---|---|
| OK | File is valid and loaded | Nothing, watch the date |
| Redirect | The URL redirects elsewhere | Submit the direct URL |
| Error | File format is broken | Open the error details and pass them to the developer |
| Not indexed | Server returns a code other than 200, or robots.txt blocks it | Open the file in a browser and check robots.txt |

If you change the sitemap, there is no need to delete and re-add it: the crawler checks the file regularly. What to include is covered in [XML sitemap](/en/blog/xml-sitemap/).

## Step 4: indexing and recrawl

The "pages in search" report shows how many pages are in the index, which were added, which were excluded and why. Common reasons: duplicate, 404, redirect, blocked in robots.txt, or judged low-value.

Added a page for a new service? Send its URL to the recrawl (reindex) tool. [Per Yandex help](https://yandex.ru/support/webmaster/ru/robot-workings/site-reindex), the crawler visits queued pages within three days at most, and submissions are capped by a daily limit. Spend that limit on important pages, not on every small edit. Do not send robots.txt or sitemap files there.

Why a page may not appear in search at all is explained in [Website indexing](/en/blog/website-indexing/).

## Step 5: the search queries report

This is the most useful part of Webmaster. It lists the queries your site appeared for, with impressions, clicks, CTR and average position. Two caveats from [Yandex help](https://yandex.ru/support/webmaster/ru/service/queries-analytic): Webmaster counts impressions and clicks only down to position 50, and its data can differ from Wordstat and Metrica. So this is not total demand; it is your site's shop window in search.

### Worked example (illustrative example)

An air conditioner repair service, one month of data:

| Query | Impressions | Clicks | CTR | Avg. position |
|---|---|---|---|---|
| air conditioner repair tashkent (Russian) | 2,400 | 36 | 1.5% | 8.2 |
| air conditioner refill (Russian) | 1,100 | 66 | 6.0% | 3.1 |
| konditsioner ta’mirlash | 300 | 15 | 5.0% | 4.0 |

The first query has lots of impressions but low CTR and a position around 8, the bottom of page one. If you strengthen the page (exact service and city in the title, "from" price, warranty, Q&A) and move it to position 3–4 with a 5% CTR: 2,400 × 5% = 120 clicks, that is 84 extra visits. If 8% of visitors send a request, that is about 7 extra leads a month. This way you choose which page to improve first by numbers, not by gut feeling.

Rule: start with queries that have many impressions, position 5–15 and low CTR; they are the cheapest growth. Uzbek queries in Latin and Cyrillic show up separately; see [Uzbek search](/en/blog/uzbek-search-latin-cyrillic/).

## Step 6: diagnostics and notifications

Yandex checks your site daily and lists problems in the site diagnostics section, split into errors and recommendations. The most dangerous are security and violation notices: [Yandex notes](https://yandex.ru/support/webmaster/ru/service/site-diagnostics) they can affect the ranking of the whole site. Subscribe to notifications so alerts reach your inbox even if you do not open the panel for weeks.

Typical diagnostics messages: home page unavailable, sitemap error, pages missing title or description, many duplicates, slow server response.

## The monthly check: a 20-minute routine

| What to check | Where | When to act |
|---|---|---|
| Diagnostics errors | Site diagnostics | Any new critical error: fix this week |
| Security and violations | Inside diagnostics | Any message: immediately |
| Pages in search | Indexing | Drop of more than 10% in a month: find the cause |
| Exclusion reasons | Indexing | If an important service page dropped out |
| Sitemap status | Sitemap files | If not OK |
| Top 10–20 queries | Search queries | Position fell 3+ places or CTR halved |
| Site region | Region settings | After a move or a new branch |

Log the numbers in one table: month, pages in search, clicks, number of queries in the top 10. After three months a trend appears, and you answer "is SEO working?" with numbers, not feelings. What people do after they land on the site is shown by [Yandex Metrica](/en/blog/how-to-set-up-yandex-metrica/); read the two together.

## Common mistakes

- **Two versions of the site**: http and https, or www and non-www, both open with no redirect. The crawler sees duplicates.
- **No region set**: a Tashkent clinic's site competes as a "general" site.
- **robots.txt still blocking from development** after launch, so the whole site drops out of search.
- **Judging by SQI (IKS)**: what this score really means is in [Domain authority myths](/en/blog/domain-authority-myths/). The metrics that matter are clicks and leads.
- **Connecting once and forgetting**: errors pile up for months and you only notice when rankings fall.

## Questions and answers

### My site is only in Uzbek. Do I need Yandex Webmaster?

Yes, though with lower priority. Yandex indexes Uzbek pages too, and Webmaster shows errors for free. Setup takes 15 minutes, so there is no reason to put it off.

### How soon after verification will I see data?

The sitemap is loaded within two weeks, and query statistics accumulate from the moment the site starts appearing in results. Draw first conclusions after a month and judge trends after three.

### If I set Tashkent as my region, will customers in Samarkand still find me?

Yandex help says the region does not exclude the site from other regions' results. If you work in several cities, create a separate page for each city with its address and phone number.

### What is the difference between Webmaster and Metrica?

Webmaster shows how your site looks in search (queries, positions, clicks); Metrica shows what people do once inside (pages, goals, leads). One is the shop window, the other is the shop floor.

## Conclusion

Yandex Webmaster is free but needs discipline: set up verification, region and sitemap correctly once, then spend 20 minutes a month on errors and queries. The biggest gains come from queries with many impressions and low CTR. If you want to know how your site looks in Yandex and Google, ask Level Marketing for a free audit and we will show you where to start.

## More on this topic

- [Google Search Console guide for business owners](/en/blog/google-search-console-guide/)
- [XML sitemap: what to include and how to submit it](/en/blog/xml-sitemap/)
- [What is SEO? How to rank a website in Google and Yandex](/en/blog/what-is-seo/)
