---
title: How to fix 404 errors on a website: a clear order of steps
description: How to fix 404 errors on a website: find broken links, decide when a 301 redirect is needed, build a helpful 404 page and check it in Search Console.
date: 2026-12-27
slug: how-to-fix-404-errors-on-a-website
type: article
tags: 404 errors, technical seo, website, redirects
key: 404-xato-sahifasini-togrilash
rubric: biznes
cohort: biz3
---

How to fix 404 errors depends on the cause: if a page moved, set a 301 redirect from the old address to the new one; if a link is mistyped, correct the link; if the page really was deleted, keep the 404 and offer visitors a useful way forward. You do not need to eliminate every 404.

## What a 404 error means

A 404 is the server saying the page was not found. It does not mean the whole site is broken; a deleted product returning 404 is correct. The problem starts when people or search engines cannot reach a page they need.

[According to Google’s documentation](https://developers.google.com/search/docs/crawling-indexing/http-network-errors), URLs returning 4xx (except 429) are not indexed, and previously indexed ones are removed. A 410 response means the page is gone for good.

## What to do in each case

| Situation | Action |
|---|---|
| Page moved | 301 redirect from old to new |
| Wrong link inside your site | Correct the link |
| Another site or an ad points to the wrong place | Replace the link, or redirect if you cannot |
| Product out of stock with a substitute | Redirect to the closest one or keep the page with a note |
| Product removed with no substitute | Leave 404 or 410 |
| Spam or random addresses | Ignore |

Do not send every old address to the homepage: visitors will not find what they wanted and a search engine may treat it as an error page.

## Finding broken links

The main source is [Google Search Console guide for business owners](/en/blog/google-search-console-guide/). Its page indexing report lists URLs marked as not found (404); open each to see where it came from. Also check server logs for addresses actually requested, analytics for visits to a “not found” title, a link checker for internal breaks and the links in your ads and Instagram bio. Keep a sheet with old address, source, visits, decision, owner and date, and fix pages with traffic or ads first.

## Setting a 301 redirect

A 301 signals a permanent move, and Google treats it as a signal that the new address is canonical ([redirect guide](https://developers.google.com/search/docs/crawling-indexing/301-redirects)). The method depends on the platform; many CMSs have a plugin, and on a server it goes into the configuration. An Nginx example:

```
location = /old-page/ {
    return 301 /new-page/;
}
```

Avoid chains: if A points to B and B to C, send A straight to C. Then open each address in a browser.

## From Level Marketing's experience: check the ad link too

Level Marketing is a marketing agency in Tashkent. We have worked on more than 200 projects, and over $700,000 of Meta ad budget has passed through our accounts. Our process has six steps: brief, strategy, content, launch, optimisation and report. For any ad that sends traffic to a site, launch should begin with the link opening.

Our advice: before turning on an ad, tap its link on your own phone, UTM tags included. If the page returns 404, every paid click is wasted, and you may only notice days later in the numbers.

Where the catalogue changes often, name one person to run this check every week.

To review the path from ad to enquiry together, [request a free audit](/en/request/).

## A helpful 404 page

A good 404 page gives a next step instead of just apologising: a clear heading, a sentence explaining that the address may have changed, links to the catalogue and popular sections, a search box and a phone or Telegram contact. However nice it looks, the server must still return the 404 status. If a “not found” text comes back with 200, Search Console may call it a soft 404.

## Lowering the risk in ads and catalogues

Prevention is cheaper than searching. Before removing a product, check which ads, posts and pages link to it. When you change a URL, add the redirect the same day. Do not delete promotion pages when they end: say the offer is over and link to current ones, because old posts still send visitors. Printed QR codes need care, since paper cannot be reprinted: point them to a short address you control and can redirect at any time.

## After the fix

Update the sitemap so it lists only working addresses. In Search Console, use the validate fix button on the issue page; validation typically takes up to about two weeks and sometimes longer. Revisit the list monthly, especially after catalogue updates. When moving a whole site, prepare a URL map in advance, as described in [How to move a website to HTTPS: a step by step guide](/en/blog/how-to-move-a-website-to-https/).

## A weekly routine for a small site

No complex tools are needed. Spend twenty minutes a week clicking from the homepage through the main sections, testing the form, opening the links in ads and social profiles and checking Search Console for new 404s. Log each finding with an owner and a date. If the site is being rebuilt, export the list of old addresses first, because restoring the previous structure afterwards is much harder.

## Questions and answers

### Do 404 pages hurt rankings?

A 404 for a deleted page is normal. Harm appears when needed pages or well-linked addresses disappear.

### 301 or 302?

Use 301 for a permanent move and 302 for a temporary one.

### How long should a redirect stay?

Google advises keeping it as long as possible, generally at least a year.

### Why a 404 on the phone but not on a computer?

A mobile version may have its own addresses. Check both devices and clear the cache.

## Conclusion

Find the cause, redirect what moved, correct wrong links, leave removed pages as 404 and give people a clear page. If your site brings no enquiries, ask for a [free audit](/en/request/).

## More on this topic

- [Google Search Console guide for business owners](/en/blog/google-search-console-guide/)
- [XML sitemap: what to include and how to submit it](/en/blog/xml-sitemap/)
- [What is a redirect: 301 vs 302, setup and mistakes](/en/blog/what-is-a-redirect/)
