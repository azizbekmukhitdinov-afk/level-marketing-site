---
title: What is Hetzner: cloud server price, account checks and control
description: What Hetzner is, Cloud prices in EUR as of December 2026, account verification, backups versus snapshots, server location and an owner's control checklist.
date: 2026-12-13
slug: hetzner-for-business
type: article
tags: Hetzner, cloud server, VPS, hosting, backup
key: hetzner-biznes-uchun
rubric: biznes
---

Hetzner is a German hosting and cloud provider: Hetzner Cloud (virtual servers), dedicated servers and Storage Box storage. When a developer asks to "open a server on Hetzner", the owner has three main questions: whose name the account is in, whether backups exist, and whether spending is under control. Prices come from the official page as of December 2026.

## What Hetzner is and who makes it

Hetzner Online GmbH is a German company (hetzner.com). On the Hetzner Cloud page servers are split into Regular Performance (shared resources), Cost-Optimized and General Purpose (dedicated vCPUs). Besides the cloud the site offers dedicated servers and Storage Box. If the difference between a domain and hosting is still unclear, read [What are a domain and hosting? Costs and checklist](/en/blog/what-are-domain-and-hosting/) first.

In plain words: a cloud server is a computer on the internet that runs your site, Telegram bot or CRM. The developer sets it up, but the account and the payment should belong to the owner.

## Hetzner Cloud price as of December 2026

The official Hetzner Cloud page lists prices in EUR per month, excluding VAT:

| Plan type | Price from (per month) |
|---|---|
| Regular Performance | from EUR 5.49 |
| Cost-Optimized | from EUR 5.99 (the page marks some plans "currently not available") |
| General Purpose (dedicated vCPUs) | from EUR 36.99 |

Prices and plan availability change, so open hetzner.com/cloud before ordering. The page shows no VAT rate: tax follows the country setting.

According to the official documentation (docs.hetzner.com, Cloud billing FAQ), billing works like this: each server has an hourly price and a monthly cap, and the month's bill never exceeds the cap. A server is billed until it is deleted, even when powered off. Only outgoing traffic is billed. The account currency cannot be changed after the account is created.

## Hetzner server: locations and speed for visitors from Uzbekistan

The official page lists these locations: Germany (Falkenstein, Nuremberg), Finland (Helsinki), Singapore and the USA (Hillsboro, Ashburn). There is no server in Uzbekistan, so site speed depends on distance and routing. Do not guess; measure on a test server.

A simple measurement routine:

1. Ask the developer to spin up test servers in two locations (for example Germany and Finland).
2. Open the page from phones in Tashkent and in a region, and write down the load time.
3. Keep the faster option and delete the other (it costs money too).

Speed directly affects ad results, as covered in [Website speed: how a slow page wastes your ad leads](/en/blog/website-speed/).

## Hetzner account: verification and payment

According to Hetzner's Fraud prevention FAQ, registrations and orders are checked. Incomplete or false information can delay registration or lead to rejection. A copy of a government-issued ID (passport or ID card) may be requested; the alternative named is verification by prepayment with your own credit card. The page says free email addresses and VPNs during registration make verification harder, so they are discouraged.

The official advice on a first order: new customers are better off starting with a smaller server; large orders may not be processed automatically or may be declined. For a custom setup, describing the purpose when ordering speeds up manual review. If there is a problem, contact the address Hetzner gives (cda-review@hetzner.com).

On payment from Uzbekistan: the official pages give no guarantee that cards issued in Uzbekistan will work. See the available payment methods during sign-up; workarounds are not recommended here.

## Hetzner backups and snapshots: the difference

Per the official documentation:

| Service | How it is billed |
|---|---|
| Backup | 20% of the server price per month, includes 7 slots |
| Snapshot | by compressed size, per gigabyte per month |
| Primary IP | separate from the server, even if unassigned |

Illustrative example: a server costs 6 units a month. With backups on, 6 × 20% = 1.2 is added, 7.2 in total. That is cheap insurance against losing site or CRM data. Important warning: do not leave switching backups on to the developer. Check it yourself and run one restore drill.

## Hetzner Console: spending alerts

In the "Usage" section of the Hetzner Console you can set email alerts for cost thresholds. The documentation says plainly that this is not a spending limit: if an alert is late or never arrives, usage continues. Traffic notifications at 75% and 100% do not stop usage either. So review the bill by hand once a month.

Invoices cover full calendar months and may arrive up to 28 days after month end; accounting should expect that.

## Personal data and server location

If the server stores a customer base, phone numbers and requests, that is personal data. Uzbek law has requirements on where personal data is stored; take the current text from lex.uz or ask a lawyer. This article cites no specific article of the law because the rules may change. Practical rule: where the server stands and where data copies go should be written into the contract.

## Illustrative example: monthly cost of one server

The figures are illustrative, only to show the order of the calculation. A company keeps a site and a lead-intake bot on one Cloud server.

| Line | Calculation | Amount (illustrative) |
|---|---|---|
| Server | monthly price | 6.00 |
| Backup | 20% of the server price | 1.20 |
| Snapshot | gigabyte per month | 0.30 |
| Extra IP | if needed, separate | 0.50 |
| Total | | 8.00 |

In illustrative units that is 8 a month, 96 a year. What matters is the structure, not the total: backup is a surcharge on the server price, while snapshot and IP are separate lines. Ask the developer why each line is needed. An unused server that is not deleted appears on the bill every month, so review the list once a year.

## Who should set up a Hetzner server

Opening a server at Hetzner takes minutes, but setting it up safely (access keys, updates, backups) is a developer's or DevOps specialist's job. The owner's task is not setup but dividing responsibility: the account holder is the company, technical access belongs to the developer, payment to accounting. Write into the contract who checks the backup and how fast they respond.

## AI and Hetzner

The Hetzner Cloud pages list no confirmed AI features: it is an infrastructure service. An outside AI (ChatGPT, Claude, Gemini) is useful next to it:

- **Technical brief.** Prompt: "Write a brief for a developer: a small Hetzner Cloud server, account in the company's name, backups on, a spending alert, SSH key held only by the developer."
- **Checklist.** "What should the owner check when the server is handed over? Give 10 points."
- **Privacy.** Do not paste passwords, SSH keys or API tokens into an AI chat.

## From Level Marketing's experience: server speed and the reply to a lead

Level Marketing is a marketing agency in Tashkent: 3 years in business, 25+ specialists, more than 200 projects, over $700,000 of ad budgets in Meta accounts.

A server is often the last link of the ad funnel: a person clicks an ad, a page opens, a form is sent. Average lead cost across our ad accounts (ad numbers, not sales): electronics and tools stores $0.39, B2B and production $1.89, education $1.59. Every lead was bought for that money, so a slow or crashed server burns exactly that sum.

In B2B a call button often works better than a form for producers and wholesalers; a wholesale power-tools example is covered in [TEH case: a power tools wholesaler goes online — 18,661 enquiries at $0.51 each](/en/blog/case-teh-power-tools/). So both the form and the call button must work fast on the server. B2B leads cost us $1.33 in the regions against $2.18 in Tashkent: when you change the ad geography you also change the load on the site, so estimate it in advance.

The second practical rule is replying to a lead within 30 minutes. On a day when the form is broken that rule is broken too, so before launching ads send a test request and make sure the notification reaches email or Telegram.

| Check | Who answers |
|---|---|
| Account is in the company's name | director |
| Backup is on, restore tested | developer and director |
| Spending alert is set | director |
| Form and call button work | marketer |

Leave a request for a free audit: [request](/en/request/).

## Owner's checklist: the developer asks for "a Hetzner server"

1. **Whose account?** The company's, with a shared mailbox; give the developer a separate access if the console allows.
2. **What is the server for?** One phrase: site, bot, CRM.
3. **Are backups on?** They must be, with a restore tested once.
4. **Is there a spending alert?** Set a monthly threshold.
5. **Who holds the passwords?** At least two people, in a password manager.
6. **Where is the location and why?** The answer should rest on a measurement.

For comparison with other providers: [DigitalOcean for business: droplet prices and owner controls](/en/blog/digitalocean-for-business/), [AWS for business: Free Tier, EC2, S3, Lightsail, budgets](/en/blog/aws-for-business/), [Google Cloud for business: console, free trial, BigQuery, TTS](/en/blog/google-cloud-for-business/) and [Yandex Cloud explained: services, trial grant and budget alerts](/en/blog/yandex-cloud-for-business/).

## Common mistakes

1. **The account is in the developer's name.** They leave, and the server with its data is locked.
2. **No backup.** One wrong command wipes the whole site.
3. **Old servers not deleted.** Until a server is deleted, even a powered-off one is billed.
4. **An alert mistaken for a limit.** It does not stop spending.
5. **Speed not measured.** The location was picked at random.

## Questions and answers

### What is Hetzner?

Hetzner is a German provider: cloud servers, dedicated servers and Storage Box. Current plans are on hetzner.com.

### How much does Hetzner Cloud cost?

On the official page Regular Performance starts at EUR 5.49 and General Purpose at EUR 36.99 per month excluding VAT (December 2026). Check the exact price before ordering.

### Can I open a Hetzner account from Uzbekistan?

The official pages give no guarantee for Uzbekistan. An account goes through registration and order checks, and an ID or a prepayment may be requested. See the terms at sign-up.

### What is the Hetzner Console?

The Console is Hetzner's web control panel: servers, spending and alerts are managed there.

## Conclusion

Hetzner offers low starting prices, but what matters to an owner is not the plan but control: the account in the company's name, backups on, spending alerts set, speed measured. If you want to review your site and its request path together, ask for Level Marketing's free audit.

## More on this topic

- [DigitalOcean for business: droplet prices and owner controls](/en/blog/digitalocean-for-business/)
- [AWS for business: Free Tier, EC2, S3, Lightsail, budgets](/en/blog/aws-for-business/)
- [Yandex Cloud explained: services, trial grant and budget alerts](/en/blog/yandex-cloud-for-business/)
