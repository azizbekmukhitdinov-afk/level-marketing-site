---
title: What is Let’s Encrypt and how to use it: free SSL
description: Let’s Encrypt issues free SSL certificates: enable it through your host or Certbot, how lifetimes are shrinking, common errors and a launch check for a site.
date: 2026-12-26
slug: what-is-lets-encrypt-and-how-to-use-it
type: article
tags: Let’s Encrypt, SSL, HTTPS, hosting
key: lets-encrypt-nima-va-qanday-ishlatiladi
rubric: biznes
cohort: biz2
---

Let’s Encrypt is a nonprofit certificate authority that issues free SSL/TLS certificates for websites. A certificate encrypts traffic between browser and server, so the address starts with https://. Hosting panels often install it automatically; on your own server you obtain and renew it with a tool such as Certbot.

## What Let’s Encrypt gives and does not give

According to the [official FAQ](https://letsencrypt.org/docs/faq/), certificates are free and domain-validated (DV); it does not issue organisation-validated (OV) or extended (EV) certificates.

| Item | Let’s Encrypt |
|---|---|
| Price | Free |
| Validation | Domain only |
| Company name in certificate | No |
| Automatic renewal | Yes, via ACME |
| Protection from attacks | Not its job |

A padlock does not mean a site is honest; it only shows the connection is encrypted.

## Lifetimes: from 90 days to 45

Lifetimes are shrinking, so automation is essential. In an [October 2026 announcement](https://letsencrypt.org/2026/10/07/64-day-certs) the authority set out that from 10 February 2027 the default becomes 64 days, and 45 days in 2028. Today the default is 90 days, and six-day certificates exist too.

In practice, stop renewing by calendar reminder. Use automation that renews around two-thirds of the way through the lifetime, and remove hard-coded numbers such as "60 days" from scripts.

## SSL, TLS and HTTPS: the difference

They are links in one chain. TLS is the protocol that encrypts a connection; SSL is its retired predecessor, though people still say "SSL certificate". HTTPS is a website address running over TLS. A certificate is a file showing the server may represent the domain, with the domain name, validity dates and issuer. The browser checks it, keys are agreed and data travels encrypted. Encryption protects against reading in transit, not against weaknesses on the server itself.

## From Level Marketing's experience: HTTPS on an ad landing page

Level Marketing is a marketing agency in Tashkent with more than 25 specialists and over 200 projects. If someone clicks your ad and sees "not secure" in the browser, they will not fill in the form and the budget is wasted.

Before launching, check five things: HTTPS opens, http redirects, the expiry date, the page on a phone and form submission. Then make sure leads are answered within 30 minutes. Education lead-form leads averaged about $1.59 across our ad accounts, so each lost form costs money. To review your site and ads together, [request a free audit](/en/request/).

A simple rule: one person sends a test enquiry from a phone and another confirms it arrived. It checks the whole chain from form to manager.

## Enabling it through your host

This is enough for most. The [getting started guide](https://letsencrypt.org/getting-started/) also suggests first finding out whether your provider manages certificates for you.

1. Find the SSL section in the hosting panel.
2. Make sure the domain points to this server.
3. Enable the Let’s Encrypt certificate.
4. Redirect http to https.
5. Replace old http images and scripts on the page.

If you use [cPanel](/en/blog/cpanel-for-business/) or [Cloudflare](/en/blog/cloudflare-for-business/), check their SSL settings too.

## On your own server with Certbot

With command line access, Certbot is the recommended client, with instructions per web server. An Nginx example with illustrative domains:

```
sudo certbot --nginx -d example.uz -d www.example.uz
```

Then test renewal:

```
sudo certbot renew --dry-run
```

A wildcard certificate needs DNS validation. Experiment in the staging environment, because attempts are limited.

## Common errors

| Symptom | Cause | Fix |
|---|---|---|
| Validation fails | DNS points elsewhere | Check the A record |
| Mixed content | http links on the page | Switch to https |
| Expired | Renewal did not run | Check the cron job or timer |
| Name mismatch | Domain not included | Add www and the bare domain |

Set up monitoring that checks the expiry date weekly.

## When a paid certificate makes sense

If you need the organisation's name in the certificate, for instance because a partner requires it, Let’s Encrypt will not do. For a landing page or shop, free DV is usually enough. See also [choosing a domain name](/en/blog/choosing-a-domain-name/).

## A monthly check for a small shop site

Once a month make sure a phone browser shows no warning, at least 20 days remain on the certificate, form and payment pages work over https, both the www and bare addresses reach the same page, and a backup exists that you have tried restoring. Illustrative example: on a 90-day certificate renewal should happen around day 60; if it has not by day 75, automation is broken.

Ask your host whether it installs and renews the certificate, warns you on failure and where DNS is managed. The site owner should hold the domain and hosting logins. After switching, update links in the sitemap and ads to https to avoid extra redirects.

## Questions and answers

### Is it really free?

Yes, the authority says it charges nothing for certificates. Hosting is paid separately.

### How long does a certificate last?

90 days by default now, 64 in 2027 and 45 in 2028.

### Does it work for .uz domains?

Yes, once domain control is proven.

### Are there certificates for IP addresses?

Short-lived IP certificates have been available since January 2026.

## Conclusion

Let’s Encrypt makes HTTPS free and automatic for a small business site. The real task is not installing a certificate once but keeping renewal running and watching the expiry date.

## More on this topic

- [What is Cloudflare: DNS, SSL and site protection setup](/en/blog/cloudflare-for-business/)
- [What is cPanel: hosting panel, login and 8 sections you need](/en/blog/cpanel-for-business/)
- [Choosing a domain name: .uz or .com, naming and ownership](/en/blog/choosing-a-domain-name/)
