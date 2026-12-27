---
title: How to connect a domain to your website: DNS steps
description: How to connect a domain to your website: A and CNAME records, settings by host, HTTPS, keeping email working, checking the result and common errors.
date: 2026-12-27
slug: how-to-connect-a-domain-to-your-website
type: article
tags: domain, DNS, hosting, website
key: saytni-domenga-ulash-bosqichlari
rubric: biznes
cohort: biz3
---

To connect a domain to your website, add the domain in your hosting settings, then enter the DNS records it gives you (usually A and CNAME) in the domain control panel, or change nameservers. Once the records spread, switch on HTTPS. It usually takes from a few minutes to 24 hours.

## What to prepare

Make sure you can access three things: the registrar account where the domain was bought, the hosting or site builder account and the ownership details. The domain should be registered to your company or to you, not to an employee or contractor. On the difference between the two services, see [what a domain and hosting are](/en/blog/what-are-domain-and-hosting/).

## What DNS records do

DNS is the address book that links a name to a server.

| Record | Purpose | Example |
|---|---|---|
| A | Points a name to an IPv4 address | example.uz to server IP |
| CNAME | Points a name to another name | www.example.uz to site.platform.com |
| ALIAS / ANAME | CNAME-like record for the root domain | example.uz to a platform address |
| MX | Where email goes | Mail server |
| TXT | Verification and mail protection | Check code |

A plain CNAME usually cannot be used on the root domain (without www), so use A or ALIAS. CNAME suits subdomains.

## Step by step

1. In the hosting panel open "Add domain" or "Custom domain" and enter your domain.
2. Copy the records it shows.
3. Open DNS management at the registrar.
4. Delete conflicting old A and CNAME records for the same name.
5. Enter the new values exactly.
6. Save and wait.
7. Check the HTTPS status and force HTTPS.
8. Open both the root and www addresses with `https://`.

Take a screenshot of the old records before you change anything.

## Differences between platforms

**GitHub Pages:** the [documentation](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site) lists A records 185.199.108.153, 185.199.109.153, 185.199.110.153 and 185.199.111.153 for the root domain and a CNAME to `name.github.io` for www; changes can take up to 24 hours.

**Netlify:** its [guide](https://docs.netlify.com/manage/domains/configure-domains/configure-external-dns/) uses CNAME for subdomains and ALIAS or ANAME for the root domain.

**Cloudflare Pages:** according to the [documentation](https://developers.cloudflare.com/pages/configuration/custom-domains/), a root domain must be added to Cloudflare with changed nameservers, while a subdomain only needs a CNAME.

Other hosts show their own values; copy those.

## An illustrative example

A learning centre owns `center.uz` while its page sits at `center.platform.app`: add both root and www at the platform, enter the records at the registrar, leave mail records alone, test both on a phone a few hours later and add UTM tags to the ad link. Do it at least a day before the ads start.

## From Level Marketing's experience: test the domain before ads

Level Marketing is a marketing agency in Tashkent, three years old, with more than 30 brands trusting us and over $600,000 of budgets managed in Meta ad accounts. Before switching ads on, open the link on a phone over mobile data, check the address with and without www and send a test enquiry from the form.

Do not start a campaign on the day you connect the domain, because some visitors may still reach the old or unavailable page. If you collect conversions in Meta, plan [domain verification](/en/blog/meta-domain-verification/). We aim to reply to a lead within 30 minutes, so decide who receives the notification.

To review your funnel before buying traffic, [request a free audit](/en/request/).

## Do not break your email

A frequent mistake is changing nameservers without moving MX records, after which company mail stops arriving. Note every MX and TXT record first, copy them exactly and send yourself a test message. If email already works, changing only A and CNAME is usually safer.

## Checks and errors

| Symptom | Likely cause | Fix |
|---|---|---|
| Site does not open | Records not spread yet | Wait and compare values |
| Old site appears | Cache or old A record | Try another device, delete the record |
| www works, root does not | Missing root record | Add A or ALIAS |
| Certificate warning | SSL not issued yet | Wait and check HTTPS settings |
| No email | MX lost | Restore the old MX |

Use `nslookup example.uz` to see the DNS answer and compare it with the hosting panel.

## After connecting

Note the domain expiry date and enable auto-renewal. Turn on two-factor protection at the registrar and host and keep credentials in a company password manager. Keep the old hosting running until the new site fully works, and choose one main address, redirecting the other to it.

## Questions and answers

### How long does DNS take?

Often quickly, though GitHub's documentation says up to 24 hours.

### Do I need to move the domain to another registrar?

Usually not; changing DNS records is enough.

### Is .uz different?

The DNS principle is the same. See [the .UZ registry](/en/blog/cctld-uz-for-business/).

### Do I pay for HTTPS?

Many platforms issue certificates themselves; check your host.

## Bottom line

Add the domain at the host, enter records, switch on HTTPS and test. The biggest risks are losing mail records and leaving the domain under someone else's name.

## More on this topic

- [What are a domain and hosting? Costs and checklist](/en/blog/what-are-domain-and-hosting/)
- [Where to host a static website for free](/en/blog/where-to-host-a-static-website-for-free/)
- [What is Cloudflare: DNS, SSL and site protection setup](/en/blog/cloudflare-for-business/)
