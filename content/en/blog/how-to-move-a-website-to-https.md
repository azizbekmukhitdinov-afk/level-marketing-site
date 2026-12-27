---
title: How to move a website to HTTPS: a step by step guide
description: How to move a website to HTTPS: get and install a certificate, set 301 redirects, clear mixed content and check the site in Google Search Console.
date: 2026-12-27
slug: how-to-move-a-website-to-https
type: article
tags: https, ssl certificate, technical seo, website
key: saytni-https-ga-otkazish-tartibi
rubric: biznes
cohort: biz3
---

To move a website to HTTPS, take five steps: back up the site, install a TLS (SSL) certificate, change internal links to https, redirect HTTP requests with a 301 and watch the result in Google Search Console. Your domain stays the same; only the start of the address changes.

## Why HTTPS matters

HTTPS encrypts data between browser and server, so a phone number typed into a form cannot be read on the way. Browsers label unprotected pages as not secure, which hurts trust.

Google’s [page experience guidance](https://developers.google.com/search/docs/appearance/page-experience) advises checking that pages are served over HTTPS. It does not guarantee rankings, but it is a basic requirement today. Certificate types are explained in [What is an SSL certificate: types, validity and setup](/en/blog/what-is-an-ssl-certificate/).

## Preparation: backup and inventory

Copy files and database and confirm you can restore them. Then list what the move touches.

| Note down | Why |
|---|---|
| All domains and subdomains | The certificate must cover them |
| Absolute internal links | Leftover http links trigger warnings |
| External scripts and fonts | An https version is needed |
| Payment and integration URLs | An old webhook may stop working |
| Links in ads and social profiles | Update after the move |

Schedule the work for a quiet period.

## Getting and installing the certificate

Many hosts switch on a free certificate with one button. [Let’s Encrypt](https://letsencrypt.org/docs/faq/) issues free certificates; default ones are valid for 90 days and should renew automatically (as of December 2026). The term is getting shorter: under [Let’s Encrypt’s schedule](https://letsencrypt.org/2025/12/02/from-90-to-45), default certificates drop to 64 days on 10 February 2027 and to 45 days in February 2028. More in [What is Let’s Encrypt and how to use it: free SSL](/en/blog/what-is-lets-encrypt-and-how-to-use-it/).

Open the SSL section in the hosting panel, select the main domain and the www variant, open `https://your-domain.uz` once issued and check auto-renewal. If you connect through Cloudflare, mind the encryption mode described in [What is Cloudflare: DNS, SSL and site protection setup](/en/blog/cloudflare-for-business/).

## Redirects and mixed content

Every http URL should reach its https equivalent with a single 301. An Nginx example:

```
server {
    listen 80;
    server_name your-domain.uz www.your-domain.uz;
    return 301 https://your-domain.uz$request_uri;
}
```

Then hunt for mixed content: images, scripts or fonts loaded over http on an https page. The browser console lists them. Update old addresses in the database, canonical tags, sitemap and robots.txt at the same stage.

## From Level Marketing's experience: check the path from your ads

We are a marketing agency in Tashkent, 3 years old, with targeting, SMM, video and analytics specialists. Our work runs in six steps, with a report after launch and optimisation. When the technical base of a site changes, those steps are what suffer: an ad points at an old address and analytics loses data.

So on migration day, tap the links from your ads on a phone, confirm UTM tags survive the redirect and send a test enquiry. If the form still posts to an old http address, a lead may vanish silently. A drop in leads is not always the advertising’s fault.

If enquiries fall after the move, [request a free audit](/en/request/).

For a week after the move, compare daily enquiry numbers with the week before.

## Search Console and monitoring

Verify the https version in [Google Search Console guide for business owners](/en/blog/google-search-console-guide/); a domain property covers all variants. Google’s [site move guide](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes) says you do not need the change of address tool for HTTP to HTTPS moves. Keep redirects as long as possible, generally at least a year. Watch indexing and search traffic for several weeks, as Google reprocesses each URL separately.

## Typical problems during the move

A “too many redirects” error usually means the server and a proxy are redirecting each other, so align the encryption mode with the server rule. A missing padlock points to a leftover http resource; replace the addresses listed in the console. A certificate issued for a different name means a subdomain is not covered. If every page lands on the homepage, the rule drops the path and needs to include it. Also update links in your Google Business Profile, Telegram channel description, Instagram bio and printed QR codes.

## Final checklist

- http and www variants reach one https address in one hop;
- the certificate opens without warnings and renews itself;
- no mixed content in the console;
- form, payments and Telegram integration tested;
- sitemap, canonicals and internal links use https;
- analytics is collecting data.

Once all is done, you can enable HSTS, which tells browsers to use only https. Add it without haste, because mistakes are harder to undo.

## Who does it and how long it takes

Time depends on how the site is built: a builder landing page often needs only a setting switched on, while an old catalogue or custom system can take several days of link cleanup. Give the developer a clear result to deliver: every variant reaches one address, the console shows no warnings, forms and payments are tested and the certificate renews itself. Collect access to the domain panel, hosting, Search Console and analytics in advance, and check that the domain is registered to the company or a trusted person.

## Questions and answers

### Does HTTPS cost money?

Free certificates exist. Costs usually go to hosting or developer work, sometimes to an extended certificate.

### Will I lose rankings?

With correct 301 redirects, Google says they cause no loss of link value. Short fluctuations can occur.

### What if the certificate expires?

Visitors see a warning and many will leave, so keep an eye on renewal.

### Does a small landing page need it?

Yes, especially with a form: phone numbers should travel encrypted.

## Conclusion

Back up, install the certificate, set single-hop redirects, clear mixed content and test the form. To review the enquiries your site brings, ask for a [free audit](/en/request/).

## More on this topic

- [What is an SSL certificate: types, validity and setup](/en/blog/what-is-an-ssl-certificate/)
- [What is Let’s Encrypt and how to use it: free SSL](/en/blog/what-is-lets-encrypt-and-how-to-use-it/)
- [What is a redirect: 301 vs 302, setup and mistakes](/en/blog/what-is-a-redirect/)
