---
title: What are a domain and hosting? Costs and checklist
description: Domain and hosting in plain words: how a site opens, how to register a .uz domain, a yearly cost table, an error guide and a message to send your contractor.
date: 2026-12-06
slug: what-are-domain-and-hosting
type: article
tags: domain, hosting, .uz domain, business website
key: domen-va-hosting-nima
rubric: biznes
---

A domain is a website's address on the internet, such as `levelm.uz`. Hosting is the space on an always-on server where the site's files are kept. Think of the domain as a street address and hosting as the house itself. A site needs both: without an address nobody finds you, without a house there is nowhere to go.

## Domain vs hosting: the house comparison

| Term | In the house | What it really is | What happens if you stop paying |
|---|---|---|---|
| Domain | Street and house number | The right to use a name, for at least a year | The name is released and someone else can take it |
| Hosting | The house itself | Space, memory and traffic on a server | The site goes down, files may be deleted |
| DNS | The address book | Records that link the domain to the server's number (IP) | The address exists, but no road leads to it |
| SSL certificate | The lock on the door | A secure connection (https) | The browser warns that the site is not secure |
| Website | The furniture | Text, photos, forms, basket | There is a house, but it is empty |

What this means for an owner: these are five separate things, paid for separately and broken separately. "The site is down" does not tell you which one failed.

## What a domain name is made of

A domain name is the word people type instead of a numeric IP address. `shop.levelm.uz` has three parts: `.uz` is the zone, `levelm` is the name you chose and `shop` is a subdomain. The owner can create subdomains in the DNS panel at no extra cost.

You cannot buy a domain forever. You get the right to use it for a period and then renew it. How to pick the name and zone is covered in [choosing a domain name](/en/blog/choosing-a-domain-name/).

## Types of hosting and who needs which

Hosting is a rented server for your site. The types differ in how many neighbours share its power.

| Type | In the house | Suits | Limit |
|---|---|---|---|
| Shared (web hosting) | A dormitory | Business card site, landing page, small catalogue | A busy neighbour slows you down too |
| VPS / VDS | A flat | Online store, site connected to a CRM | Someone must know how to configure it |
| Cloud | A house you can extend | Projects with traffic spikes | The bill changes every month |
| Dedicated server | Your own yard | Large portal, special security needs | Expensive, needs an administrator |
| Hosting inside a site builder | A furnished rental | A simple site in one evening | Hard to move out |

A rule of thumb: a simple site for ads runs fine on shared hosting. If you have a basket, payments and stock levels, start with a VPS. Compare backups, support speed and [website speed](/en/blog/website-speed/) rather than gigabytes.

## How a website opens, and why it sometimes does not

About one second passes between typing an address and seeing the page. In that time:

1. The browser asks DNS which server holds this domain.
2. [DNS](https://www.icann.org/resources/pages/dns-2022-09-13-en) returns the server's number.
3. The browser connects to the server and checks the SSL certificate.
4. The server sends the page and the browser draws it.

Each step has its own error. With this table you can find the culprit without a developer.

| What you see | What broke | Who to contact |
|---|---|---|
| "Server IP address could not be found" (DNS_PROBE…) | The domain expired or a DNS record is missing | Domain registrar |
| "Your connection is not private" | SSL has expired | Hosting company |
| Errors 500, 502, 503 | The server or the application is not responding | Hosting first, then the developer |
| 404 "Page not found" | One page was deleted or moved | Developer or content manager |
| Account suspended | The hosting payment did not go through | Your accountant |
| It opens for you but not for a customer | DNS was changed recently, the customer has an old cache | Wait and check from another network |

## How to register a .uz domain

A .uz domain is registered through an official registrar; the list is on [cctld.uz](https://cctld.uz/reg/). The rules are in [Regulation No. 1830](https://lex.uz/docs/1368177). As of December 2026, the key ones are:

- **Who can register.** Any person or company, whatever their nationality or place of residence.
- **Which characters.** Latin letters, digits and hyphens, at least two characters. A hyphen cannot come first or last.
- **Term.** At least one year; according to the [cctld.uz FAQ](https://new.cctld.uz/faq), up to ten.
- **Reminder.** Two months before expiry the registrar must write to the contacts in your application. If that is a former employee's mailbox, you will never know.
- **Missed renewal.** The domain is switched off, stays yours for seven more days, then is released.
- **Change of owner.** Only after six months from registration and at least 30 days before expiry. Not during a court dispute.

Few people know the last one. If you are selling the business or taking the domain back from a former contractor, do not leave it to the final month: renew first, then transfer.

## What a domain and hosting cost per year

Each registrar and hosting company sets its own prices. The table shows the cost structure; **the figures are an illustrative example**, so put in your own quotes.

| Line | Calculation | Per year, soums |
|---|---|---|
| .uz domain | 1 year | 120,000 |
| Protective .com | 1 year | 200,000 |
| Shared hosting | 60,000 × 12 | 720,000 |
| SSL | Free certificate, such as [Let’s Encrypt](https://letsencrypt.org/) | 0 |
| Backups | 20,000 × 12 | 240,000 |
| Business email, 3 mailboxes | 3 × 40,000 × 12 | 1,440,000 |
| **Total without support** | | **2,720,000** |
| Technical support | 300,000 × 12 | 3,600,000 |
| **Total with support** | | **6,320,000** |

The domain is under 2% of this sum, yet it can do the most damage. An illustrative calculation: ads run at 300,000 soums a day, the domain was not renewed and the site was down for three days. That is 900,000 soums lost, 7.5 times the yearly price of the domain, before counting the [leads](/en/blog/what-is-a-lead/) that never came.

Building the site is not included; see [website cost in Uzbekistan](/en/blog/website-cost/).

## Who should own the domain

The company or the founder, never the developer. The Regulation calls the owner the "administrator of the domain name": whoever is recorded there holds the rights. A contractor only needs technical access.

| Access | Owner | Contractor |
|---|---|---|
| Registrar account | Founder, company email | None |
| DNS panel | Founder | Temporary |
| Hosting panel | Company | Separate login |
| Site admin panel | Company, full rights | Editor or temporary admin |

If you do not know who holds what, send your contractor this message:

> Hello! We are putting our website documents in order. By Friday, please tell us: 1) which registrar holds the domain, in whose name, and until what date it is paid; 2) where the hosting is, the plan and the next payment date; 3) where DNS is managed; 4) when the last backup was made and where it is stored; 5) who has administrator rights. If the domain is not in our name, please also tell us which documents we need to transfer it to our company.

## Setup checklist

1. Register the domain to the company or founder, with an email that survives staff changes.
2. Turn on auto-renewal and add calendar reminders 60 and 30 days before expiry.
3. Choose hosting to match the type of site and pay for one month first.
4. Enter the hosting company's name servers (NS) in the registrar's panel.
5. Install SSL and check that `http` redirects to `https`.
6. Make sure the address opens the same page with and without `www`.
7. Turn on daily backups and restore the site from one once, as a test.
8. Set up email on the domain and ask for SPF and DKIM records so messages avoid spam.
9. If you run ads, complete [Meta domain verification](/en/blog/meta-domain-verification/).
10. Put all logins and payment dates into one table.

## Questions and answers

### Can I buy the domain in one place and hosting in another?

Yes. The domain stays with the registrar, the site sits on another company's hosting, and NS records connect them. It is also safer: in a dispute with the hosting company, the domain is still yours.

### Is there such a thing as a free domain?

There are free third-level addresses: cctld.uz offers them in the `.for.uz` zone. That is enough for study or a test. A business needs its own name, because ads, printed materials and search trust all build up on that address.

### Can I move a domain to another registrar?

Yes. Under the Regulation the old registrar must do what is needed within two working days of your notice. Save all DNS records before the move, or your email may stop.

### I have no website yet. Should I buy the domain now?

If the name is free, do not wait: a domain can exist without a site. Whether you need a site at all is a separate question: [does your business need a website](/en/blog/does-a-business-need-a-website/).

## Conclusion

The domain is the address, hosting is the place and DNS connects them. The domain is the cheapest part and the source of the costliest mistake: register it in your own name, put the expiry date in the calendar and take back all access. If you have a site but few enquiries, Level Marketing offers a free audit: we look at the path from ad to enquiry and show you where customers drop out.

## More on this topic

- [Choosing a domain name: .uz or .com, naming and ownership](/en/blog/choosing-a-domain-name/)
- [Website cost in Uzbekistan: landing page, corporate site, store](/en/blog/website-cost/)
- [How to build a business website: site builder, AI or developer](/en/blog/how-to-build-a-business-website/)
