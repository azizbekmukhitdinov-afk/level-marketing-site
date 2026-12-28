---
title: What is Cloudflare: DNS, SSL and site protection setup
description: What Cloudflare does for a small business site: free plan, DNS, SSL, CDN and protection. How to move your domain DNS step by step and 5 mistakes that break a site.
date: 2026-12-13
slug: cloudflare-for-business
type: article
tags: Cloudflare, DNS, SSL, website speed, domain
key: cloudflare-biznes-uchun
rubric: biznes
---

Cloudflare is a service that sits between your domain and your website server: it runs your DNS, speeds up delivery through a CDN, issues a free SSL certificate and filters harmful traffic. For a small business site, most of this is available on the free plan. Below: what to set up, what the paid plans cost and which mistakes take a site or its email offline.

## What Cloudflare does

In plain terms: a visitor types an address, and the browser uses DNS to find your server. Once DNS is handed to Cloudflare, requests pass through its network first. Copies of pages are cached there, suspicious requests are filtered and a certificate is attached.

For a business owner, four practical benefits:

- **DNS management** — all records (website, email, verifications) in one panel.
- **CDN** — images and scripts are served from a point near the visitor; [website speed](/en/blog/website-speed/) directly affects leads from ads.
- **SSL** — so the browser does not show a "not secure" warning.
- **Protection** — a filter against mass requests (DDoS) and hostile traffic.

If domain and hosting are still blurry, read [what are domain and hosting](/en/blog/what-are-domain-and-hosting/) first: Cloudflare replaces neither; it is added between them.

## Cloudflare plans: free and paid (as of December 2026)

According to [Cloudflare's official plans page](https://www.cloudflare.com/plans/), website (domain) plans are:

| Plan | Per month (billed monthly) | Per month (billed annually) |
|---|---|---|
| Free | $0 | $0 |
| Pro | $25 | $20 |
| Business | $250 | $200 |
| Enterprise (Contract) | custom | custom |

The official page lists unmetered DDoS protection, a Universal SSL certificate, a WAF (web application firewall) and a CDN on all four plans. Paid plans add settings and support; a landing page or brochure site usually works well on the free one. Prices change, so check the page before paying. Whether a card issued in Uzbekistan will work cannot be promised: it has to be tested at the payment step.

Developer products are separate. Per the official page, Workers (running code) includes 100k requests a day free and R2 (file storage) 10 GB a month free, with pay-as-you-go beyond that. These are what people search as "cloudflare workers" and "cloudflare r2". An ordinary site owner does not need them, but it helps to know if a developer mentions them.

## What is Cloudflare Pages

Cloudflare Pages hosts static sites (landing pages, brochure sites, blogs) directly on Cloudflare's network. The code lives on GitHub and the site updates with every change. It does not suit a typical WordPress site with a database. If your site is on Tilda, Wix or WordPress, you can skip Pages.

## Moving your domain to Cloudflare: step by step

"Cloudflare domains" often mixes two things: buying a domain from Cloudflare and connecting the DNS of a domain you already own. The second is simpler and more common: the domain stays with its current registrar, only the nameservers change. Following the official [setup guide](https://developers.cloudflare.com/dns/zone-setups/full-setup/setup/):

1. Create a Cloudflare account, add the domain (for example company.uz) and choose a plan.
2. **Review the DNS records manually** that the automatic scan found. The guide says the scan may miss records: compare the apex domain, www and email records (MX, SPF, DKIM, DMARC) with your old DNS panel.
3. Set the proxy status (below).
4. If DNSSEC is on, turn it off at the registrar before changing nameservers; the guide warns that otherwise the domain can become unreachable.
5. At the registrar, remove the old nameservers and enter the two Cloudflare gave you, spelled exactly as shown.
6. Wait for activation: the official guide says up to 24 hours. You will get an email when the domain is active.
7. If needed, turn DNSSEC back on, now through Cloudflare.

Take a screenshot of the old DNS records before you start. It is the cheapest insurance there is.

## Proxy status: orange and grey cloud

Every record has two modes. According to the [documentation](https://developers.cloudflare.com/dns/proxy-status/), only A, AAAA and CNAME records can be proxied; other types such as MX and TXT are always DNS-only. A proxied record sends HTTP/HTTPS traffic through Cloudflare; a grey one returns your server's address directly.

## 5 mistakes that take a site or email down

| Mistake | What happens | How to avoid it |
|---|---|---|
| Proxying the A/CNAME of a mail server (mail.company.uz) | The connection to the mail server may break | Keep mail-related records grey |
| Not copying old DNS records | Site or email cannot be found (NXDOMAIN) | Compare lists before changing nameservers |
| Changing nameservers with DNSSEC on | The domain stops resolving | Turn it off first, re-enable after |
| Proxying a CNAME used to verify a third-party service | The service cannot verify the domain | Verification records stay DNS-only |
| Keeping access on one person's personal account | Employee leaves, DNS access is lost | Company email plus two-factor protection |

The last row is more serious than it looks: DNS holds the keys to your site and email. How to protect such access is covered in [business account security](/en/blog/business-account-security/).

## Cloudflare speed test and site speed

"Cloudflare speed test" usually means either a test of your own internet speed or your website's speed. Measure the site with [PageSpeed Insights](/en/blog/pagespeed-insights-for-business/): test the same page before and after enabling Cloudflare and compare LCP. The result depends on your hosting; a CDN does not always work miracles, especially if the page is full of heavy images.

## Cloudflare WARP is a different product

WARP is a separate consumer app from Cloudflare for connecting from a personal device. It is unrelated to your site's DNS and does not make a website faster. Check its terms of use and local rules yourself; this article does not give advice on bypassing connection restrictions.

## Illustrative example: moving a domain with 12 records

Illustrative example: company.uz has 12 DNS records — site (A), www (CNAME), two MX, SPF and DKIM (TXT), a search engine verification (TXT), crm.company.uz (CNAME) and a few service records. The Cloudflare scan found 9. You compare with the old panel and add the 3 missing ones by hand (DKIM and two service records). The comparison takes 10 minutes; without it, after the nameserver change your emails may fail DKIM checks and land in spam.

Proxy settings: site and www — orange; MX, SPF, DKIM, verifications — DNS only; crm.company.uz — as the CRM provider instructs (often grey). To verify: open the site from a phone on another network, send an email to yourself and to a Gmail address, and get a reply.

## Checklist before you start

- You have access to the registrar and hosting panels; passwords are kept by a company manager.
- A screenshot of the DNS records exists.
- You know where email lives (Gmail, Yandex, hosting mail).
- The move is planned outside working hours and not on an ad launch day; waiting up to 24 hours is possible.
- Two-factor protection is on in the Cloudflare account and backup codes are stored.
- A before-and-after speed measurement is planned.

## From Level Marketing's experience: site speed and ads

Level Marketing is a marketing agency in Tashkent, three years in business, with more than 200 projects and over $700,000 of ad budgets managed in Meta ad accounts. For a site owner one simple thing follows from those numbers: a person arrives from an ad, the page loads slowly or the form does not work, and the money is wasted.

Average lead cost across our ad accounts differs sharply by niche:

| Niche | Average lead cost |
|---|---|
| Electronics and tools stores | $0.39 |
| Clinics and medicine | $0.49 |
| Education | $1.59 |
| Furniture and interior | $4.39 |

These are Meta lead-form ad numbers, not sales. In a niche where a lead is expensive (furniture, interior design) every lost visit costs more, so page speed and trust signals (SSL, a working form) matter more. A practical rule: before sending traffic, open the ad link on a phone over mobile internet and fill in the form yourself.

The second rule is that access should belong to the company. We present the monthly report to clients in person at their office and reply to a lead within 30 minutes; that response speed only makes sense if the site and email are up. If the domain fails, both the lead form and email stop at once.

To look at your site and ads together, [leave a request for a free audit](/en/request/).

## Who needs Cloudflare and who does not

| Situation | Is Cloudflare needed |
|---|---|
| Landing or brochure site driven by ads | Yes, free plan: DNS + SSL + CDN |
| Email on your own domain | Yes, but mail records stay grey |
| Hosting already provides CDN and SSL and manages DNS | Not necessarily |
| Site on Tilda/Wix, domain managed by the builder | Read the builder's terms first |
| Mass artificial requests hit the site | Yes, the protection layer helps |

## Does Cloudflare have AI?

The platform has its own AI products (for example Workers AI, priced per "neuron" on the official page), but they are for developers. A practical use for a site owner: give ChatGPT or Claude the list of old and new DNS records and ask it to find the differences.

Sample prompt: "Below are my old DNS records and those found by the Cloudflare scan. Which records are missing? Mark email records (MX, SPF, DKIM, DMARC) separately." Never paste passwords or API keys into such prompts.

## Questions and answers

### Is Cloudflare free?

On the official page the Free plan is $0 and includes DDoS protection, SSL and a CDN. Pro starts at $25 ($20 billed annually). As of December 2026; check the page before paying.

### Will Cloudflare make my site faster?

Often static files arrive faster, but the result depends on hosting and page weight. Measure before and after with PageSpeed Insights.

### Can my email stop working?

Yes, if DNS records are not copied or a mail server's A/CNAME record is proxied. MX records are always DNS-only.

### How long does moving a domain take?

The official guide says a nameserver change can take up to 24 hours.

## Conclusion

Cloudflare is a useful layer for a small business: the free plan gives DNS, SSL and a CDN, but one setup mistake can take the site or email offline. Save your records before the move, keep mail records off the proxy and tie access to a company account. How your site performs can be reviewed in Level Marketing's free audit.

## More on this topic

- [What are a domain and hosting? Costs and checklist](/en/blog/what-are-domain-and-hosting/)
- [Website speed: how a slow page wastes your ad leads](/en/blog/website-speed/)
- [PageSpeed Insights explained: read the report, fix 5 things](/en/blog/pagespeed-insights-for-business/)
