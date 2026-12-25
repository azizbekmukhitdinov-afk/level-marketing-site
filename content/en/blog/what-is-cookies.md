---
title: What are cookies: types, risks and how to delete them
description: What are cookies: small notes a website keeps in your browser. Types, their role in advertising, how to delete them and a checklist for site owners.
date: 2026-12-25
slug: what-is-cookies
type: article
tags: cookies, browser, privacy, web analytics
key: cookie-fayllar-nima
rubric: biznes
cohort: biz
---

Cookies are small text records that a website stores in your browser. They let the site recognise you on the next page or your next visit, so your basket, chosen language and sign-in stay in place. A cookie is neither a program nor a virus, but it can be used to gather information about how you behave online.

## How cookies work

When you first open a site, the server sends a small record along with the page: a name, a value, a domain and an expiry date. The browser saves it and sends it back with the next request to the same site, which is why you do not retype your password on every page. The mechanism is defined in the internet standard [RFC 6265](https://datatracker.ietf.org/doc/html/rfc6265).

The record is tiny and only its own domain can read it. One site cannot see another's cookies, and a cookie cannot read files on your computer.

## Types of cookies

They differ by who sets them and how long they last.

| Type | What it does | Example |
|---|---|---|
| Session | lasts until the browser closes | being signed in |
| Persistent | lasts until a set date | language choice |
| First-party | set by the site you opened | shopping basket |
| Third-party | set by another domain | ad tracking |
| Necessary | the site needs it to work | security check |
| Analytics and marketing | measure visits and ads | statistics, retargeting |

## Third-party cookies and ads

Third-party cookies recognise a person across different sites and are used in advertising. Browsers treat them differently. [Safari blocks them by default](https://webkit.org/blog/10218/full-third-party-cookie-blocking-and-more/), while Google announced in 2025 that [Chrome keeps the existing user choice](https://privacysandbox.com/news/privacy-sandbox-next-steps/), so you switch them off in settings yourself (as of December 2026). Chrome blocks them in Incognito mode.

For advertisers the lesson is that measurement based only on browser cookies is incomplete, so events are also sent from the server: see [Meta Pixel and Conversions API](/en/blog/meta-pixel-and-conversions-api/).

## From Level Marketing's experience: statistics and real leads

Level Marketing is a marketing agency in Tashkent that has managed over $600,000 of ad budgets in Meta ad accounts. Conversions in the ad account and enquiries at the sales desk may not match, because of browser limits, people switching devices and phone calls the pixel never sees.

Browser limits can keep some conversions out of the ad account, so do not switch an ad off on one figure. With a lead form the request is recorded inside Meta and does not depend on your site’s cookies; allow for that when comparing it with a website campaign. Show the two sources on separate lines in the monthly report.

Our advice: make decisions from leads and sales in your CRM, not only from site statistics. Tag the source of every lead and compare the ad account with the CRM once a month. A wide gap is a reason to check the setup. We can walk through your measurement chain in a [free audit](/en/request/).

## How to delete cookies

In Chrome open Settings, then Privacy and security, then Delete browsing data, and tick cookies. In Safari you manage website data in the privacy section. Afterwards you will need to sign in again and site preferences reset.

You can also clear a single site's cookies from the icon in the address bar. On a shared computer, sign out when you finish.

## Are cookies dangerous

Not on their own. The risk appears when they are stolen: whoever holds your session cookie may get into the account without a password. Avoid unknown extensions, treat links with care (see [phishing](/en/blog/what-is-phishing/)) and switch on [two-factor authentication](/en/blog/what-is-two-factor-authentication/).

## A checklist for site owners

- List the cookies your site uses.
- Remove scripts and pixels you no longer need.
- Explain in plain words on the privacy page what you collect and why.
- If you serve visitors from Europe, check consent requirements with a lawyer.
- Protect what comes through forms: see [customer data rules](/en/blog/customer-database-personal-data-uzbekistan/).

Refusing in a cookie banner should be as easy as accepting. Trick buttons damage trust.

## Related terms

Cache is a local copy of page files. LocalStorage is another browser store that can hold more data and is not sent to the server with every request. A pixel is a small piece of code that passes user actions to an ad system. A UTM tag is the tail of a link showing which ad brought a visit.

## A sample cookie register

A site owner first needs to know what the site really stores. The browser’s developer tools (the Application or Storage tab) show cookie names, domains and lifetimes. Copy them into a table like this.

| Name | Set by | Purpose | Lifetime | Type |
|---|---|---|---|---|
| session_id | our site | keeps you signed in | until the browser closes | necessary |
| lang | our site | chosen language | 1 year | convenience |
| _ga | Google Analytics | measures visits | per service settings | analytics |
| _fbp | Meta Pixel | measures ads | per service settings | marketing |

The first two rows are illustrative; _ga and _fbp are common names. An entry nobody can explain usually comes from an old script or a plugin that was never removed. Delete it: the page gets lighter and unnecessary data stops being collected. Update the table and your privacy page whenever you add an ad pixel or chat widget, and test in a clean browser profile so your extensions do not interfere.

## Questions and answers

### Will deleting cookies remove my passwords?

Saved passwords are stored separately, but you will be signed out.

### How do cookies differ from cache?

Cache keeps page files so they load faster; cookies remember you and your settings.

### What happens if I block them?

Sign-in and baskets may stop working on some sites.

### Why do ads follow me?

Often it is [retargeting](/en/blog/how-retargeting-works/) built on cookies, pixels and account data.

## Conclusion

A cookie is a simple record that makes websites convenient. Users control it in settings, and site owners should know exactly what they collect and say so honestly.

## More on this topic

- [Meta Pixel and Conversions API: 2026 setup guide and changes](/en/blog/meta-pixel-and-conversions-api/)
- [Retargeting: how to bring back people who didn't buy](/en/blog/how-retargeting-works/)
- [Google Analytics 4 basics: setup for a small business website](/en/blog/google-analytics-4-basics/)
