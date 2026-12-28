---
title: What is cPanel: hosting panel, login and 8 sections you need
description: What cPanel is, how to log in (port 2083) and which 8 sections an owner needs: email, SSL, backup, PHP. Steps for an info@ mailbox and a backup, 2FA, Plesk table.
date: 2026-12-13
slug: cpanel-for-business
type: article
tags: cPanel, hosting, domain email, website backup, site security
key: cpanel-biznes-uchun
rubric: biznes
---

cPanel is a web hosting control panel: a browser-based program where you manage the site, email, files and databases your hosting provider gave you. The licence is arranged by the hoster, not the site owner; you only receive access. Three things matter for an owner: who knows the password, whether a fresh backup exists and whether the info@ mailbox works.

## What cPanel is and who makes it

cPanel is software for managing websites and servers; on cpanel.net it is addressed to hosting providers, agencies and businesses. It belongs to the WebPros International L.L.C. family (cPanel and WHM are trademarks of that company).

A simple analogy: hosting is the server where your site "lives", and cPanel is the control window of your own account on that server. The pricing page says cPanel itself does not provide web hosting; hosting providers create cPanel accounts through WHM ([cpanel.net/pricing](https://www.cpanel.net/pricing/)).

If the difference between a domain and hosting is still unclear: [What are a domain and hosting? Costs and checklist](/en/blog/what-are-domain-and-hosting/).

## Who buys the cPanel licence

Per the pricing page the licence is tied to a server: plans differ by how many cPanel accounts the server can host. As of December 2026 it lists (excl. VAT, monthly):

| Plan | Accounts | Monthly price | Aimed at (per the page) |
|---|---|---|---|
| Solo | 1 | $29.99 | freelancers and small agencies with one server |
| Admin | up to 5 | $35.99 | application developers |
| Pro | up to 30 | $53.99 | large agencies and growing hosting businesses |
| Premier | up to 100 | $69.99 | data centres and enterprise hosting |

The page also says Solo, Admin and Pro run on cloud servers and VPS, Premier also on dedicated machines, and licence prices change for new orders and renewals from 16 December 2026. This is not a site owner's bill: on ordinary hosting you do not pay for cPanel separately, it comes within the hosting plan. Ask your hoster whether cPanel is in your plan and what you pay for it.

The official page also mentions AI: a built-in AI assistant and connecting AI agents to the server through MCP. That concerns the people who administer the server; for an owner the main thing is who has access.

## cPanel login: how to get in

The login address per the official documentation is `https://your-domain:2083` or the server IP with port 2083. For webmail it is port 2096 ([docs.cpanel.net](https://docs.cpanel.net/knowledge-base/accounts/how-to-log-in-to-your-server-or-account/)). Many hosters also set up a short address like `domain.uz/cpanel`, but the official documentation does not confirm it, so take the exact address from the hoster's email.

Login details (username, password, address) usually arrive by email when the hosting is opened. Searches such as "cpanel ahost" or "cpanel hoster" mean logging in to a particular hoster's panel: each has its own address and support, so follow their official instruction.

Do not send the password in a chat or group. More on that in the security section below.

## 8 cPanel sections an owner needs

The panel has dozens of sections, but a business owner needs eight. Names can differ slightly by version and hoster.

| № | What | Why the owner needs it |
|---|---|---|
| 1 | Email Accounts (domain email) | info@yourdomain.uz that people trust |
| 2 | SSL/TLS | The padlock on the site, https |
| 3 | File Manager | Site files, a quick look when something breaks |
| 4 | Backup | A copy before the developer's changes |
| 5 | Databases (MySQL) | The site's data; do not delete |
| 6 | Domains / Subdomains | Subdomains such as blog.yourdomain.uz |
| 7 | Redirects | Sending an old page to a new one |
| 8 | PHP version (MultiPHP Manager) | An old PHP version can slow or break a site |

The owner rarely changes them, but knowing what lives where makes talking to a developer or hoster easier. On how a site is built at all: [How to build a business website: site builder, AI or developer](/en/blog/how-to-build-a-business-website/).

## Steps: create an info@ mailbox (cpanel webmail)

You need a domain email, for example info@yourdomain.uz. It inspires more trust than a personal Gmail.

1. Log in to cPanel (port 2083 or the address from your hoster).
2. Open "Email Accounts".
3. Click "Create", enter the address (info), set a strong password or use the generator.
4. Set the mailbox size (depends on the hosting plan).
5. To read mail use "Check Email" (cpanel webmail) or port 2096 ([docs.cpanel.net](https://docs.cpanel.net/knowledge-base/accounts/how-to-log-in-to-your-server-or-account/)).
6. To connect the mailbox to Gmail or a phone, get the IMAP and SMTP settings from your hoster; the general order with Gmail: [Gmail for business: own-domain email and a 5-person team setup](/en/blog/gmail-for-business/).

Domain choice rules: [Choosing a domain name: .uz or .com, naming and ownership](/en/blog/choosing-a-domain-name/).

## Steps: a backup before the developer changes the site

Before a developer or freelancer touches the site, take a backup. Otherwise, if something breaks, there is nothing to return to.

1. In cPanel open "Backup" or "Backup Wizard" (the name depends on the version).
2. Choose a full backup or only files and the database. The hoster may restrict full backups; files and database can be downloaded separately.
3. Download the copy to your computer and name it with the date: `site-2026-12-13.zip`.
4. Keep the copy not on the site itself but elsewhere (a cloud folder or another computer).
5. Ask the developer for a short note of what changed when the work is done.
6. Test a restore once together with the hoster: without that there is no certainty the copy works.

The routine is the same for your own site and a client's. On speed and hosting: [Website speed: how a slow page wastes your ad leads](/en/blog/website-speed/).

## From Level Marketing's experience: site access and ads

Level Marketing is a marketing agency in Tashkent, 3 years old, that has run ads in more than 200 projects. Ads often lead to the client's site or enquiry page, so control of hosting and the panel should stay with the owner: if the site does not open or the form is broken while the ad budget is being spent, money is lost every hour.

Practical advice: keep cPanel login details in a password manager, not in a file, and give whoever does a specific job a separate access (a separate user if the hoster allows it). Close the access when the work ends. It is the cheapest security measure and works in a team of 25 as well as in a small business with one owner.

Replying to an enquiry within 30 minutes is our standard. If enquiries arrive at info@, check that the mailbox works: a dead mailbox is a lost lead. Test the form with a test enquiry before ads start.

Our work follows 6 steps: brief and point A, strategy, content, launch, optimisation, report and point B. At the brief stage it helps to find out who holds the site and hosting: the domain, hosting account and mailbox should all be in the owner's name. We present the report to the client in person at their office once a month.

| Question | Answer that the owner should hold |
|---|---|
| Whose name is the domain in? | The owner's |
| Who holds the hosting account? | The owner (or a written agreement) |
| Where is the cPanel password? | In a password manager |
| When was the last backup? | A file with a date |

Want the site, hosting and ads checked together? [Leave a request for a free audit](/en/request/).

## cPanel security: 2FA and passwords

Per the official documentation cPanel supports two-factor authentication (2FA): a time-based one-time code supplied by a phone app. The hoster must first enable 2FA in WHM, then the user sets it up in cPanel's security section ([docs.cpanel.net](https://docs.cpanel.net/cpanel/security/two-factor-authentication-for-cpanel/)). Ask your hoster whether it is enabled.

Rules:

- keep the password only in a password manager;
- separate access for each person, not a shared password;
- never send a password in chat, and change it if you did;
- close a leaving person's access the same day;
- keep the hosting account and domain in your own name as owner.

## cPanel, Plesk, ISPmanager and a hoster's own panel: a neutral table

The table has no ratings, only questions to check. Plesk and ISPmanager are other control panels; read their terms on their official sites.

| Question | cPanel | Plesk | ISPmanager | Hoster's own panel |
|---|---|---|---|---|
| Who provides it | Hosting company | Hosting company | Hosting company | Hosting company |
| Licence | Tied to a server, paid by the hoster (cpanel.net) | Check the official site | Check the official site | In the hoster's terms |
| Login address | Usually :2083 | Ask the hoster | Ask the hoster | Ask the hoster |
| Backup | Backup section | Ask the hoster | Ask the hoster | Ask the hoster |

On DNS and site protection: [What is Cloudflare: DNS, SSL and site protection setup](/en/blog/cloudflare-for-business/); for WordPress sites see also [WordPress AI explained](/en/blog/wordpress-ai-for-business/).

## Questions and answers

### What is cPanel in simple words?

A control panel for a hosting account: email, files, SSL, backups and databases in one window. The hosting company provides it.

### How do I log in to cPanel?

Usually at `https://your-domain:2083`; take the exact address and password from the hoster's email.

### Do I need to buy cPanel myself?

As a rule, no: the licence is tied to the server and paid by the hoster. It comes within the hosting plan; confirm with the hoster.

### How often should I back up?

Before any developer work and regularly if the site's data changes. Agree the exact schedule with the developer according to the site type.

## Conclusion

For an owner cPanel is not a complicated program: the essentials are the info@ mailbox, SSL, a backup and password control. To see how your site and hosting work with your ads, use Level Marketing's free audit.

## More on this topic

- [What are a domain and hosting? Costs and checklist](/en/blog/what-are-domain-and-hosting/)
- [What is Cloudflare: DNS, SSL and site protection setup](/en/blog/cloudflare-for-business/)
- [Gmail for business: own-domain email and a 5-person team setup](/en/blog/gmail-for-business/)
