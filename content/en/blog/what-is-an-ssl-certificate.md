---
title: What is an SSL certificate: types, validity and setup
description: What is an SSL certificate: it encrypts traffic between browser and site. DV, OV and EV, the free option, new 2026 validity limits and a checklist.
date: 2026-12-25
slug: what-is-an-ssl-certificate
type: article
tags: SSL certificate, HTTPS, website security, hosting
key: ssl-sertifikat-nima
rubric: biznes
cohort: biz
---

An SSL certificate is a digital document that confirms a website address is genuine and encrypts data travelling between the browser and the server. A site with one has an address starting with https://. Technically today's protocol is TLS, but the old name SSL has stuck.

## Why you need SSL

It stops names, phone numbers and passwords sent through forms from being read on the way, and makes impersonating your site harder. Browsers label pages without it as not secure, which costs trust and can lose enquiries. Google has also described HTTPS as a ranking signal.

## Types of certificates

The difference is the depth of checking, not stronger encryption.

| Type | What is verified | Suits |
|---|---|---|
| DV | control of the domain | blogs, landing pages, small firms |
| OV | the organisation too | company websites |
| EV | extended checks | banks, large retailers |
| Wildcard | all subdomains | projects with many subdomains |

## Validity periods have changed

Under a [CA/Browser Forum ballot](https://cabforum.org/2025/04/11/ballot-sc081v3-introduce-schedule-of-reducing-validity-and-data-reuse-periods/), public certificates are limited to 200 days from 15 March 2026, 100 days from 2027 and 47 days from 2029. Switch on automatic renewal rather than renewing by hand (as of December 2026).

## Where to get free SSL

[Let's Encrypt](https://letsencrypt.org/docs/faq/) issues free DV certificates with a default 90-day life and recommends automated renewal. Many hosting panels and [Cloudflare](/en/blog/cloudflare-for-business/) enable protection in a couple of clicks.

## How SSL works

When a browser connects, the server presents its certificate. The browser checks that a trusted authority signed it, that the domain matches and that it has not expired. The two sides then agree a temporary encryption key, and everything travels under it.

The organisation that issues certificates is called a certificate authority (CA). Anyone can sign their own certificate, but browsers will not trust it and will warn visitors. For a public site always use a recognised authority.

## Checks after installation

1. The site opens over https://.
2. The http:// address redirects to https.
3. No images or scripts load over plain http.
4. Both www and non-www versions work.
5. Automatic renewal is on.

Hosting basics are in [domain and hosting](/en/blog/what-are-domain-and-hosting/); the certificate is installed on the [server](/en/blog/what-is-a-server/).

## From Level Marketing's experience: ads and trust

Level Marketing is a Tashkent agency that has managed over $600,000 of ad budgets in Meta ad accounts. Someone arriving from an ad may glance at the address bar before typing a phone number, and a browser warning will stop them.

Even when a lead form opens inside Meta, many people look up the company website afterwards. A browser warning at that moment may stop them answering your call. So we advise checking the main site as well as the ad landing page. Repeat the check on the morning the campaign starts and send the result to the person responsible.

Before launching, we advise opening the site on a phone, checking that the connection is secure and the form sends, and noting the certificate expiry date in a calendar. We can review your site's readiness in a [free audit](/en/request/).

One more tip: the domain, hosting and certificate accounts should belong to the company. If you change contractor, you keep the right to renew and the site will not suddenly open with a warning.

## Common errors

| Message | Likely cause | Fix |
|---|---|---|
| Expired | automatic renewal failed | reissue and enable renewal |
| Name mismatch | certificate for another domain | add www and subdomains |
| Mixed content | images loaded over http | switch links to https |
| Untrusted issuer | incomplete chain | install the intermediate certificate |

## SSL is not all the protection you need

It only covers data in transit. It will not fix a weak password, an old plugin or a stolen admin login, so keep updates, backups and two-step login in place. Teach staff to read the domain in the address bar: a fake site with one letter swapped also shows a secure connection.

## Online shops and payment pages

A site that takes payments needs HTTPS, but that does not mean you may store card data. Accept payments through the provider's page or widget, say why you collect information and set a reminder before the certificate expires.

### A review schedule

Each month open the home page and the form page and look for warnings. Each quarter go through every subdomain, since a test site or an old campaign page is where certificates usually lapse. Once a year check domain, hosting and certificate payments, account ownership and the recovery email. Replace the recovery email at once if it belongs to a former employee, and note the date of each check. Online shops should test the payment page in the same round, including the order confirmation message.

Also make sure renewal warnings do not land in spam and that someone covers the owner during holidays.

## How to check a certificate in your browser

You can inspect your own site’s certificate without a developer. In a desktop browser, click the icon next to the address bar, open the connection security details and then the certificate. Menu names vary a little between versions.

| Field | What it shows | What to check |
|---|---|---|
| Issued to (Subject) | domain name | it really is your domain |
| Issued by (Issuer) | certificate authority | it is the one you expect |
| Validity | start and end dates | how long is left |
| Alternative names (SAN) | domains covered | www and subdomains included |

If the date is close and automatic renewal is on, look again a few days later: an unchanged date means renewal is not working. Typical reasons are a domain moved to another server, a changed DNS record or an unpaid hosting bill. Repeat the check after moving a domain or connecting a CDN, and note the result with the date so you have something to compare.

## Questions and answers

### Is a site with SSL safe?

The connection is encrypted, but that says nothing about the owner's honesty. A scam site can use HTTPS too.

### Do I need a paid certificate?

A DV certificate is usually enough for a small site. OV and EV add organisation verification.

### What happens if it expires?

The browser shows a warning and visitors leave.

## Conclusion

SSL is a basic requirement for every site. Use a free certificate, automate renewal and keep an eye on the date.

## More on this topic

- [What is a server: types, jobs and which one a business needs](/en/blog/what-is-a-server/)
- [What is phishing: types, warning signs and protection](/en/blog/what-is-phishing/)
- [What are a domain and hosting? Costs and checklist](/en/blog/what-are-domain-and-hosting/)
