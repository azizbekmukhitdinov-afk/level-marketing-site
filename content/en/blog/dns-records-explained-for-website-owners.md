---
title: DNS records explained for website owners: A, CNAME, MX
description: DNS records explained for website owners: A, AAAA, CNAME, MX, TXT and NS, email protection with SPF, DKIM and DMARC, safe changes, TTL and mistakes.
date: 2026-12-27
slug: dns-records-explained-for-website-owners
type: article
tags: DNS, domain, hosting, MX, website setup
key: dns-yozuvlari-nima-va-qanday-sozlanadi
rubric: biznes
cohort: biz3
---

DNS records are rules that connect your domain name to servers and services: an A record points a site at an IP address, CNAME points one name at another, MX names the mail server, and TXT holds verification and protection text. You add them wherever DNS is managed: the registrar, hosting or CDN panel.

If the basics are unclear, start with [domain and hosting](/en/blog/what-are-domain-and-hosting/).

## Table of the main DNS records

The record types are described in the [Cloudflare documentation](https://developers.cloudflare.com/dns/manage-dns-records/reference/dns-record-types/).

| Record | Job | Example value (illustrative) | When you need it |
|---|---|---|---|
| A | maps a name to IPv4 | 203.0.113.10 | connect a site to a server |
| AAAA | maps to IPv6 | 2001:db8::10 | if the server offers IPv6 |
| CNAME | aliases one name to another | shop.example.net | subdomain, outside service |
| MX | server that receives mail | mail.example.net, priority 10 | company email |
| TXT | text data | verification code, SPF | ownership and mail protection |
| NS | where DNS is managed | ns1.example.net | moving DNS |

The "@" sign usually means the root domain; "www" or "shop" means a subdomain.

## Where DNS is configured

First find out where it lives, which the NS records show. A domain can be bought in one place and its DNS hosted in another. That causes a common muddle: someone edits a record in the hosting panel while the domain points at other servers, so nothing happens.

## How to make a change

1. Screenshot or list all current records.
2. Take values from the service's official instructions and copy them, do not retype.
3. Make one change at a time.
4. Note the TTL, which sets how long a record is cached.
5. Save, then check the site and email.
6. If it fails, restore the old value.

The [TTL documentation](https://developers.cloudflare.com/dns/manage-dns-records/reference/ttl/) says a long TTL speeds up lookups but makes changes reach people later. Lowering it before a migration helps. A new value may appear in minutes or in hours.

## Email: SPF, DKIM and DMARC

To keep company mail out of spam and make sender forgery harder, you set up three mechanisms using TXT records. SPF lists which servers may send for your domain. DKIM adds a digital signature. DMARC says what to do with mail that fails the checks. For Google Workspace, the [SPF setup guide](https://support.google.com/a/answer/33786) has an example record and a way to verify it; it notes SPF can take up to 48 hours to start working.

A domain should have only one SPF record, so a new service is added inside the existing one.

## From Level Marketing's experience: advertising needs domain verification too

Level Marketing is a marketing agency that has operated in Tashkent for three years, with over 200 projects and more than $700,000 managed in Meta ad accounts. DNS is not only a programmer's concern: verifying a domain on an ad platform is often done with a TXT record.

We advise registering the domain and DNS access in the company's own name, not a contractor's personal account. Keep logins, renewal dates and the record list in one document; when a contractor changes it saves days of searching. The verification options are in [Meta domain verification](/en/blog/meta-domain-verification/).

One more habit: after any DNS change, test the site, company email and the enquiry path from your ad page. An opening website is not enough, since mail can stop quietly.

To check how your site and advertising are connected, [request a free audit](/en/request/).

## Three common jobs

**Moving to new hosting.** First build and test the site fully on the new server. Then lower the TTL and change the address in the A record. Do not switch the old server off at once, because people with the old address cached still arrive there. Confirm the certificate works on the new server; see [what an SSL certificate is](/en/blog/what-is-an-ssl-certificate/).

**Connecting company email.** Add the MX records from the mail service, remove the old ones, then set SPF, DKIM and DMARC. Test by sending a message to an outside address and getting a reply.

**Opening a subdomain.** If a shop or enquiry page lives in another service, you usually add a CNAME for shop or promo. The same address must be entered in that service's panel, or the page shows an error.

## A record log (template)

| Type | Name | Value | Why | Added by | Date |
|---|---|---|---|---|---|
| A | @ | 203.0.113.10 | main site | developer | ____ |
| CNAME | shop | shop.example.net | shop | marketer | ____ |
| TXT | @ | verification code | ad account | marketer | ____ |

The values are illustrative. With such a table nobody has to guess in six months what a record was for.

## Typical mistakes

- adding a new A record without removing the old one, so visitors split between two servers;
- moving DNS and forgetting MX, so mail stops arriving;
- putting a CNAME on a name that has other records;
- a stray space in a value, or the domain written twice;
- deleting a verification TXT record as "unused".

## A request to send your developer (template)

> Tell us where DNS for [domain] is managed and send the full record list, with one line on why each exists. Open access to the registrar and DNS panels for the company account. Report the state of SPF, DKIM and DMARC separately.

## Questions and answers

### Why is my change not visible yet?

The old value stays cached until the TTL expires. Your phone and computer cache too.

### Must DNS move to Cloudflare?

No. It is convenient for protection and speed; see the [Cloudflare guide](/en/blog/cloudflare-for-business/).

### Does DNS store website files?

No. It only says where to go; files live on the hosting.

### What is the MX priority number?

The lower number is tried first; the rest are backups.

## Conclusion

Save the list, copy official values, change one thing at a time and test. Keep DNS access in your own hands.

## More on this topic

- [What are a domain and hosting? Costs and checklist](/en/blog/what-are-domain-and-hosting/)
- [Meta domain verification: DNS record, meta tag or HTML file](/en/blog/meta-domain-verification/)
- [What is Cloudflare: DNS, SSL and site protection setup](/en/blog/cloudflare-for-business/)
