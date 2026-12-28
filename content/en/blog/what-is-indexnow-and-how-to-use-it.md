---
title: What is IndexNow and how to use it: a practical guide
description: IndexNow tells search engines about page changes right away. Key file, request example, participating engines, limits and how it differs from a sitemap.
date: 2026-12-26
slug: what-is-indexnow-and-how-to-use-it
type: article
tags: seo, indexnow, indexing, website
key: indexnow-nima-va-qanday-ishlatiladi
rubric: target
cohort: biz2
---

IndexNow is an open protocol that lets a website tell search engines at once that a page was added, changed or deleted. Instead of waiting for a crawler, your site sends the address. A notification does not guarantee indexing; it only helps the change get noticed sooner. Google is not on the list of participants.

## Who supports the protocol

The [official IndexNow list](https://www.indexnow.org/searchengines.json) includes Bing, Yandex, Seznam, Naver, Yep, Internet Archive and Amazonbot (as of December 2026). Google is absent, so you still need an [XML sitemap](/en/blog/xml-sitemap/) and [Search Console](/en/blog/google-search-console-guide/) for it.

## IndexNow versus a sitemap

| Criterion | IndexNow | Sitemap |
|---|---|---|
| Who starts | the site sends a signal | the bot reads a file |
| What it says | this address changed now | the list of pages |
| Best for | price, stock, new page | whole site structure |
| Use together | yes | yes |

## How to connect it

WordPress, Shopify, Wix, Bitrix24, OpenCart and other systems may have built-in support or a plugin — see the [IndexNow FAQ](https://www.indexnow.org/faq). Check that first. Manual steps:

1. Create a key of 8–128 characters (Latin letters, digits, hyphen).
2. Make a `.txt` file named after the key with the key inside.
3. Upload it to the site root and confirm it opens in a browser.
4. Submit the changed address.

The single-address request format from the [documentation](https://www.indexnow.org/documentation):

```
https://<searchengine>/indexnow?url=https://example.uz/new-page/&key=YOUR-KEY
```

Several addresses go by POST, up to 10,000 URLs at once:

```json
{"host":"example.uz","key":"YOUR-KEY",
 "urlList":["https://example.uz/a/","https://example.uz/b/"]}
```

A 200 response only means the address was received.

## When to submit and when not to

A new product, a price or stock change, a new article or a removed page are worth submitting. Resending unchanged pages daily is pointless and can trigger rate limiting (a 429 response). The documentation says every submitted URL counts towards the site's crawl quota.

| Event (illustrative shop) | Submit | Note |
|---|---|---|
| New sofa model | yes | after publishing |
| Price updated | yes | once |
| Button colour changed | no | content unchanged |
| Product removed | yes | with a 404 or redirect |

## From Level Marketing's experience: speed along the whole chain

Level Marketing is a marketing agency in Tashkent, working for three years with more than 200 projects behind us. Speed is part of how we work: we produce Reels in 48 hours and reply to a lead within 30 minutes.

We advise applying the same logic to a website: when a promotion or price changes, update the page at once and notify through IndexNow. Otherwise search may keep showing the old terms and the customer finds out on the phone. The protocol creates no sales by itself, though: the page needs a phone number, an enquiry form and a clear offer. We can trace how an enquiry travels through your site — [request a free audit](/en/request/).

In practice, give it an owner: whoever changes a price or promotion also updates the page and sends the notification. Even when a plugin does it automatically, open the log once a month and check that requests are going through.

## If it does not work, check this

- The key file does not open or its content differs from the key.
- The address belongs to another domain.
- The key is not in the root and `keyLocation` is missing.
- The URL is not properly encoded.
- The page has `noindex` or is blocked in robots.txt.

You can follow results in [Bing Webmaster Tools](/en/blog/what-is-bing-webmaster-tools-and-how-to-use-it/).

## A rollout plan for a small shop

The plan is illustrative but fits many sites:

1. **Day 1.** Find out whether your CMS or SEO plugin has an IndexNow setting.
2. **Day 2.** Publish the key file or switch the plugin on.
3. **Day 3.** Submit one updated page as a test and note the response code.
4. **Week 1.** Confirm in the webmaster panel that the address arrived.
5. **Month 1.** Compare submitted pages with indexed pages.

## What response codes mean

| Code | Meaning | Action |
|---|---|---|
| 200 | accepted | just monitor |
| 202 | accepted, key being validated | look again shortly |
| 400 | bad request format | check the parameters |
| 403 | key not valid | compare the file and its content |
| 422 | URL does not match the host or key | correct host and URL |
| 429 | too many requests | send less often |

## Security and housekeeping

The key file is public at its address, but do not spread the key needlessly: anyone who knows it could submit addresses in your name. Create a new key when you change contractors. Do not connect a staging site such as `test.example.uz`, or unfinished pages get offered to search engines. After a site move, check redirects from old to new addresses first and then submit the changed URLs.

## What not to expect from IndexNow

The protocol does not improve a page or raise its position. A page with very thin, duplicated or useless text may stay out of the index even after a notification. The IndexNow documentation also says the search engine decides for itself, after its own checks, whether to crawl and index. So sort out the content first: a clear title, an understandable price or terms and a way to get in touch. Then send the signal. Judge the result over several weeks, not a day or two, comparing indexed pages with submitted ones.

## Questions and answers

### Does IndexNow cost anything?

The protocol is open and there is no usage fee.

### Will it speed up appearance in Google?

Google is not a listed participant, so do not count on it.

### Must I submit to each engine separately?

Participants share notifications, so one submission is normally enough.

## Conclusion

Check for built-in support in your CMS, publish the key file and submit only real changes. If search brings no enquiries, start with a [free audit](/en/request/).

## More on this topic

- [XML sitemap: what to include and how to submit it](/en/blog/xml-sitemap/)
- [What is Bing Webmaster Tools and how to use it: a guide](/en/blog/what-is-bing-webmaster-tools-and-how-to-use-it/)
- [Google Search Console guide for business owners](/en/blog/google-search-console-guide/)
