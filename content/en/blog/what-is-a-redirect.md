---
title: What is a redirect: 301 vs 302, setup and mistakes
description: What is a redirect: sending visitors from an old address to a new one, 301 versus 302, a .htaccess sample, a site migration map and checks.
date: 2026-12-26
slug: what-is-a-redirect
type: article
tags: redirect, 301, SEO, website
key: redirekt-nima
rubric: target
cohort: biz2
---

A redirect automatically sends a browser or search crawler from the address it requested to another one. When a page is moved or deleted, or a domain changes, a redirect takes the person to the right place and shows search engines the new address.

## When you need a redirect

Use one when a page URL changes, you move to a new domain, switch from `http` to `https`, choose between `www` and non-`www`, have a suitable replacement for a removed product, or run a temporary promotion or maintenance.

## Permanent and temporary types

Google treats a permanent redirect as a signal that the new address should be canonical, while a temporary one does not give that signal ([Google guide](https://developers.google.com/search/docs/crawling-indexing/301-redirects)).

| Code | Meaning | When |
|---|---|---|
| 301 | moved permanently | the address has changed for good |
| 308 | permanent, request method kept | developers' choice |
| 302 | found temporarily | a short-term change |
| 307 | temporary, method kept | a temporary technical state |

Google recommends server-side redirects where possible; meta refresh or JavaScript are less reliable.

## A setup sample

A simple line in `.htaccess` on an Apache server:

```
Redirect 301 /old-page/ https://example.uz/new-page/
```

Nginx and other servers use different syntax, so give your developer a table of old and new addresses. A CMS such as WordPress may have plugins for this; back up before changing anything.

## A redirect map for a migration

When the domain or structure changes, do not send everything to the home page. Each important old page should point to the closest new one.

| Old address | New address | Code |
|---|---|---|
| /product/table | /furniture/tables/ | 301 |
| /summer-sale | /offers/ | 302 |
| /contact.php | /contact/ | 301 |

Illustrative example: a shop updates a 200-page catalogue. It first maps the 40 most visited and linked pages individually, sends the rest to category pages and checks every address after launch.

## Common mistakes

- **Chains:** A to B to C. Point A straight to C.
- **Loops:** the page returns to itself and will not open.
- **Everything to the home page:** visitors cannot find what they wanted.
- **A temporary code for a permanent move:** the signal gets confused.
- **Old internal links:** update them.
- **Old ad links:** check the addresses in your adverts.

## How to check

Open the old address and confirm the final page is correct. The Network tab in browser developer tools shows status codes and chains. [Google Search Console](/en/blog/google-search-console-guide/) reports problem pages under indexing. Watch traffic and errors for several weeks after a move and tidy internal links with [internal linking](/en/blog/internal-linking/).

## From Level Marketing's experience: an ad link is a page too

We are a marketing agency in Tashkent; we have taken part in more than 200 projects and worked with over $700,000 of budgets in Meta ad accounts. In that kind of advertising, a link that will not open or jumps somewhere unrelated wastes money, so when site addresses change, ad links need checking as well.

A practical tip: before launch, tap the link on a phone and make sure the redirect keeps your UTM tags, the parameters at the end of the address, on the new URL. With a lead form, site problems do not stop enquiries being collected, but "Learn more" links still have to work. We can check your site and ad path in a [free audit](/en/request/).

If a campaign runs long, reopen the addresses once a month.

Note who checked the changes and when.

## Preparing before a move

Work on redirects before the new site is ready. Collect current addresses from the sitemap, Search Console, ad and social links and printed materials with QR codes. Assign an owner, test on a staging copy, avoid launching in a busy season and keep a rollback plan. On launch day open the 20 most important addresses by hand and test forms and payment. Fix 404 errors that appear afterwards and keep the table for future changes.

## Who does what

The owner or marketer approves the old-page list and each new destination, the developer writes the server settings, the advertiser updates ad URLs and UTMs and a manager tests the form after launch. Put a date and name on each item and include the redirect table in a contractor's deliverables. A redirect does not replace content: if the new page is poorer than the old, results can still fall.

## Questions and answers

### What is the difference between 301 and 302?

301 is a permanent move and 302 a temporary one. Google takes 301 as a signal that the new address is the main one.

### Does a redirect hurt SEO?

A properly set permanent redirect is a normal part of moving. Chains and wrong mapping cause trouble.

### How long should it stay?

As long as possible, at least while the old addresses receive visitors and links.

### What if a deleted page has no replacement?

A 404 or 410 answer is better than sending people to an unrelated page.

## Conclusion

A redirect keeps people and crawlers from getting lost when addresses change. Use 301 for permanent and 302 for temporary changes, avoid chains and test every address. If you want us to review your migration plan, request a free audit.

## More on this topic

- [Google Search Console guide for business owners](/en/blog/google-search-console-guide/)
- [Canonical tag: how to consolidate duplicate pages](/en/blog/canonical-tag/)
- [Internal linking: how to connect the pages of your website](/en/blog/internal-linking/)
