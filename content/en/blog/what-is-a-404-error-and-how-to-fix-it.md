---
title: What is a 404 error and how to fix it on your own site
description: What is a 404 error and how to fix it: causes, the 301 redirect, finding broken links, the effect on Google and wording for a useful 404 page.
date: 2026-12-27
slug: what-is-a-404-error-and-how-to-fix-it
type: article
tags: 404, website, SEO, links
key: 404-xatosi-nima-va-qanday-tuzatiladi
rubric: biznes
cohort: biz3
---

A 404 error is the response code a server returns when there is no page at the requested address: the site itself works, but that page is not found. To fix it, find the cause: a mistyped address, a deleted page or a moved one. A moved page needs a 301 redirect; a removed one can stay a 404.

## Why a 404 error appears

Usually the address changed and the old link remained.

| Cause | Example | Fix |
|---|---|---|
| Page address changed | /narxlar/ became /price/ | 301 from the old address |
| Product or service removed | a discontinued model page | 301 to a similar one, or keep the 404 |
| Typo in a link | an extra letter in an ad | correct the link and add a 301 |
| Site migration | new structure, old links | 301 from an address map |
| Broken configuration | every inner page returns 404 | restore server or CMS settings |

The last case is urgent: if the home page opens and everything else returns 404, a recent update or migration is the usual reason.

## How to fix a 404 error

1. Write down the exact address that fails.
2. Check whether the page exists elsewhere.
3. If it does, set a permanent 301 redirect from old to new.
4. If it does not, update internal links, menus and ad links.
5. Test in a browser and on a phone.

In WordPress, permalink settings or a redirect plugin help; site builders have a redirects section in their settings. Take a backup before changing anything.

## How to find broken links

Three sources are enough. First, [Google Search Console guide for business owners](/en/blog/google-search-console-guide/): the indexing report lists addresses that were not found. Second, [Google Analytics 4 basics: setup for a small business website](/en/blog/google-analytics-4-basics/) or another analytics tool, filtered by the title of your 404 page. Third, a manual pass through menus, footer, the Instagram profile link, QR codes and live ads. A printed QR code pointing to an old address cannot be changed, so a redirect is the only option.

## How to avoid 404s when moving a site

Most broken links appear during a redesign. Before launch, export the old addresses (from the sitemap, analytics and Search Console) and write the new one beside each.

| Old address | New address | Action |
|---|---|---|
| /uslugi/konditsioner/ | /xizmatlar/konditsioner/ | 301 |
| /aksiya-2025/ | none | stays 404 |
| /kontakt.html | /aloqa/ | 301 |

The table is an illustrative example. On the day of the move, open the addresses one by one, and check Search Console again two weeks later. Avoid redirect chains: the old address should go straight to the final page.

## From Level Marketing's experience: one letter in an ad link

Level Marketing is a marketing agency in Tashkent, three years old, with more than 200 projects and over 700,000 dollars of Meta ad budgets managed. In our process optimisation follows launch, and our advice sits exactly there: before you switch an ad on, tap its link on a phone yourself, then do it once more after it goes live.

If an ad link returns 404, a paid visit turns into nothing. When a report shows clicks but no enquiries, check the address before changing the budget or audience. Another useful habit: a developer who changes a page address tells the marketer, because the old link lives on in ads, Telegram posts and business cards. Keep a link list in one sheet: address, where it is used, who owns it. To review your ads and landing pages together, [request a free audit](/en/request/).

## Does a 404 hurt Google rankings

An ordinary 404 is normal. According to [Google's documentation](https://developers.google.com/crawling/docs/troubleshooting/http-status-codes), a URL returning a 4xx code is removed from the index and is crawled less and less often. Damage happens when a valuable page with links or traffic disappears without a redirect.

A special case is the soft 404: the page says "not found" but the server returns 200, meaning success. Search Console reports it as its own error. Redirecting every deleted page to the home page is also poor, because visitors do not find what they wanted.

## What a good 404 page looks like

It keeps the visitor. Sample wording:

**This page does not exist.** The address may have changed or been mistyped. Choose a section: services, prices, home. If you cannot find what you need, message us on (phone).

Include a menu, search and one clear button, and make sure the server still returns a real 404 code. If the whole site will not open, that is a different problem: see [Website is down: what to check first as an owner](/en/blog/website-is-down-what-to-check-first/).

Also open external links in directories and partner materials from time to time. You do not control those pages, so an old address can live there for years, and it is safer to keep the redirect than to remove it. Note the date of each check and who did it.

## Questions and answers

### How is 404 different from 500?

404 means the page was not found. 500 means the server hit an internal error while handling the request.

### Should I use 301 or 302?

301 for a permanent move, 302 for a temporary replacement.

### Do I need to remove every 404?

No. Random addresses nobody needs can stay. Fix those with traffic or links.

### When will Google notice the fix?

There is no fixed time. You can request a recheck of the address in Search Console.

## Conclusion

Find the cause, redirect moved pages with 301, check ad and QR links and build a helpful "not found" page.

## More on this topic

- [Website is down: what to check first as an owner](/en/blog/website-is-down-what-to-check-first/)
- [Google Search Console guide for business owners](/en/blog/google-search-console-guide/)
- [Website speed: how a slow page wastes your ad leads](/en/blog/website-speed/)
