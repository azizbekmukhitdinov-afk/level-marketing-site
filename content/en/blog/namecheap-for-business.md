---
title: What is Namecheap: buying a domain, DNS and renewal price
description: What Namecheap is, how to buy a domain and point DNS to Tilda or GitHub Pages, the first-year versus renewal price gap, and a list of common mistakes.
date: 2026-12-13
slug: namecheap-for-business
type: article
tags: Namecheap, domain, DNS, hosting, website
key: namecheap-biznes-uchun
rubric: biznes
---

Namecheap is a domain registrar and hosting company: it sells .com, .net, .org, .io and other domains, and offers DNS management and email. The national .uz domain is not sold here: it is obtained through accredited local registrars. The key rule for a company in Uzbekistan is that the account holding the domain must belong to the company itself.

## What Namecheap is and who makes it

Namecheap, Inc. is a US company (namecheap.com). Its official site lists these services: domain search and purchase, domain transfer, shared and WordPress hosting, VPS, Whois lookup, PremiumDNS and free DNS. If the difference between a domain and hosting is unclear, first read [What are a domain and hosting? Costs and checklist](/en/blog/what-are-domain-and-hosting/).

## Namecheap price: first year versus renewal

Promotional and renewal prices at Namecheap change often, so this article gives no specific sums. Check the current price on namecheap.com in the cart after searching for a domain.

A general rule for any registrar: the first-year price may be a promotion, while the renewal price is usually different. Before deciding, write these down side by side in the cart:

| What to note | Why |
|---|---|
| First-year price | may be a promotion |
| Renewal price (from year 2) | you will pay it for years |
| ICANN fee and taxes | may be a separate line |
| Domain privacy | free or paid |

Illustrative example: first year 10 units, later years 20 units each, so five years cost 10 + 4 × 20 = 90 units, an average of 18 a year. A multi-year calculation is more accurate than comparing first-year prices.

## Namecheap domain privacy: is it free

Namecheap's official page on domain privacy says the privacy protection is free for the lifetime of the domain. The service hides the owner's name, address and phone number in WHOIS. Not every domain extension supports privacy, so check the condition for your extension in the cart. Terms can change: look at the line in the cart.

## Namecheap login, DNS and promo code

**Namecheap login** is "Sign in" on namecheap.com. After signing in open "Domain List", pick the domain and click "Manage". DNS settings are in the "Advanced DNS" section.

**Namecheap promo codes and coupons:** promotional codes change often. Do not trust codes from third-party sites; check that the renewal price has not changed, since a code usually applies to the first year only.

## Step by step: buy a domain and point it to your site

1. **Open the account in the company's name.** Use a shared company email (for example domain@company.uz), not a personal one. Turn on two-factor protection.
2. **Search for the domain and check the name.** Selection rules: [Choosing a domain name: .uz or .com, naming and ownership](/en/blog/choosing-a-domain-name/).
3. **Write down the renewal price in the cart** and switch on auto-renew.
4. **Enter contact details in the company's name.** The registrant is your company, not a contractor.
5. **Open "Advanced DNS".** Add records according to where the site lives:
   - **GitHub Pages:** per GitHub's official documentation, an apex domain uses four A records (185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153) and "www" uses a CNAME (your-name.github.io). Double-check the values at docs.github.com.
   - **Tilda and other builders:** they show the DNS values in the site settings; copy them.
6. **Wait from 15 minutes to several hours.** DNS update speed varies.
7. **Check SSL and redirects:** the http and www versions must lead to one address.

If you want to use DNS together with protection, read [What is Cloudflare: DNS, SSL and site protection setup](/en/blog/cloudflare-for-business/).

## Domain transfer and the 60-day rule

To move a domain to another registrar you usually need to unlock it at the current one and obtain an authorization code. According to ICANN's official page, since 1 December 2016 a registrar must block transfer to another registrar for 60 days after a change to the registrant's information; the registrar may allow you to opt out of that lock beforehand. Practical takeaway: if you want to change the owner (say, from a contractor to the company), settle the transfer first or read the registrar's terms in advance.

## Namecheap or a domain inside a site builder: a decision table

| Situation | Recommendation |
|---|---|
| Site on Tilda or a similar builder, you need a domain | buy the domain separately in your own account and connect it through DNS |
| Site on GitHub Pages | registrar + A and CNAME records |
| You need only .uz | a local registrar (list on cctld.uz) |
| You need email on the domain | choose an email service separately and document the MX records |

A "free" domain inside a builder looks convenient, but find out in advance whose account it sits under: ownership must be written in your documents.

## Illustrative example: a 5-year domain budget

An illustrative example (not real prices): a .com domain costs 10 units in year one and 20 afterwards, privacy is free. A company holds it for 5 years: 10 + 4 × 20 = 90 units. Adding 3 defensive domains (name variants) means another 3 × 90 = 270 units. Rule: extra domains are for a real risk only (for example, when a competitor could occupy a misspelling of your name).

## Namecheap hosting, email and SSL

The official site lists hosting types: shared, WordPress, reseller, VPS, dedicated server. For a small business site shared hosting or a site builder is usually enough. Email: there is a paid email service for a company address (info@company.com), and the domain can also be used with Google Workspace or another mailbox. Check the SSL certificate price on the official site; many builders and hosts issue SSL themselves.

## The honest word on .uz

.uz domains are bought not at Namecheap but from local registrars. The .UZ domain administration site (cctld.uz) shows a list of accredited registrars, a domain check and an auction of domain names. As of 13 December 2026 it lists 187,359 active .uz domains.

Payment: Namecheap may require a foreign payment method. There is no guarantee that payment with cards issued in Uzbekistan will go through: check payment methods in the cart. Workarounds are not recommended in this article.

## AI and Namecheap

The official site lists no confirmed AI features for buying a domain or working with DNS. So an outside AI (ChatGPT, Claude, Gemini) helps next to it:

- **Name ideas.** Prompt: "Suggest 20 domain names for a dental clinic in Tashkent: 6-12 letters, short, easy to pronounce, no hyphens or digits, Latin letters."
- **Checking.** Check availability yourself in the domain search, not from the AI's answer.
- **Privacy.** Do not paste account passwords, DNS keys or contracts into an AI chat.

## 5 common mistakes

1. **The domain sits in a contractor's account.** If a designer or developer registered it under their own name, the domain is stuck once they leave. The registrant is the company.
2. **Auto-renew is off.** A forgotten date stops the site and email.
3. **The renewal price was not read.** Year one is cheap, later years change the budget.
4. **The account email is tied to one employee.** They leave and the recovery code goes to them.
5. **Old DNS records.** When a site moves, an old A record stays and the site sometimes opens from the old server.

## From Level Marketing's experience: the domain account and the request path

Level Marketing is an agency in Tashkent, 3 years in business: 25+ specialists, more than 200 projects, more than $700,000 of ad budgets.

In advertising the website address is the start of the whole chain: the request page, the pixel and the reports are tied to that domain. Practical rule: register the domain account in the client company's name and give the contractor only the permissions needed. Then ads do not stop, and if the contractor changes, the site and data stay in place.

The second rule is the request path. We reply to a lead within 30 minutes, so it matters that the site opens fast and the form works. A site with an expired domain eats the ad budget: a person clicks the ad and sees an error.

Our process has 6 steps: brief and point A, strategy, content, launch, optimisation, report. At the very first step it is worth finding out who holds the domain, which is the cheapest protection there is.

| Check | Who answers |
|---|---|
| Domain owner is the company | director |
| Auto-renew is on | director or accountant |
| Account email is shared | director |
| DNS records are documented | contractor |

How to build a request page: [A landing page that converts: the structure, block by block](/en/blog/landing-page-that-converts/). Leave a request for a free audit: [request](/en/request/).

## Who it suits

Namecheap fits if you need a .com or another international extension, want to manage DNS yourself and have checked international payment. It does not fit if you need only .uz or payment is not possible. For a comparison with another large registrar see [GoDaddy](/en/blog/godaddy-for-business/).

## Questions and answers

### What is Namecheap?
A domain registrar and hosting company (namecheap.com): .com, .net, .org and other domains, DNS, hosting and email.

### Can I buy .uz at Namecheap?
No, .uz is obtained through local registrars; the list is on cctld.uz.

### Is Namecheap domain privacy free?
The official page calls privacy free for the domain's lifetime, but extensions differ: check in the cart.

### Can I pay with a card from Uzbekistan?
There is no guarantee. Check the payment methods in the cart; if payment is not possible, choose a local registrar.

## Conclusion

Namecheap is a straightforward registrar for international domains, but payment and the renewal price must be checked in advance. Register the domain in the company's name, switch on auto-renew, document the DNS. If you want to review your site and request path together, ask for Level Marketing's free audit.

## More on this topic

- [Choosing a domain name: .uz or .com, naming and ownership](/en/blog/choosing-a-domain-name/)
- [What are a domain and hosting? Costs and checklist](/en/blog/what-are-domain-and-hosting/)
- [What is Cloudflare: DNS, SSL and site protection setup](/en/blog/cloudflare-for-business/)
