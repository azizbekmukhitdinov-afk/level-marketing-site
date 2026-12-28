---
title: AWS for business: Free Tier, EC2, S3, Lightsail, budgets
description: Amazon Web Services for a small business: the cloud in plain words, EC2, S3 and Lightsail, the current Free Tier plans, Bedrock AI, budget alerts and when hosting is enough.
date: 2026-12-13
slug: aws-for-business
type: article
tags: AWS, Amazon Web Services, cloud, Free Tier, hosting
key: aws-biznes-uchun
rubric: biznes
---

AWS (Amazon Web Services) is Amazon's cloud platform: you rent computing power, file storage, databases and AI models by the hour or by the gigabyte instead of buying a server. It is aimed at developers and companies with growing technical needs. A small business with an ordinary site rarely needs it, and the main risk for a newcomer is an unexpected bill.

## What a cloud is, in plain words

"Cloud" means someone else's servers that you use over the internet and pay for by usage. With ordinary hosting you rent a fixed package: one price per month for a site. With a cloud platform you assemble the pieces yourself (a virtual machine, a storage, a database) and the bill depends on how much you consumed.

The upside is flexibility: a shop can add power for a sale and remove it a day later. The downside is that nobody stops the meter if a developer leaves a test machine switched on. If hosting itself is new to you, read [Domain and hosting: what they are, costs and checklist](/en/blog/what-are-domain-and-hosting/) first.

## The main AWS services an owner hears about

| Service | In plain words | Typical business use |
|---|---|---|
| EC2 | a virtual server you configure yourself | a web application, a bot, a backend |
| S3 | storage for files, priced by volume | photos, videos, site backups |
| Lightsail | simplified servers with a fixed monthly price | a small site or application |
| RDS | a managed database (for example MySQL) | a shop or CRM database |
| Bedrock | access to AI models through AWS | an assistant inside your own product |

Lightsail is the gentlest entry point. The official pricing page lists virtual servers from $5 per month (0.5 GB memory, 2 vCPUs, 20 GB SSD, 1 TB transfer) and says all resources are bundled into one price; data transfer beyond the plan allowance is the one variable cost ([aws.amazon.com/lightsail/pricing](https://aws.amazon.com/lightsail/pricing/)). As of December 2026 these are the published starting prices; check the page before you decide.

## AWS Free Tier: how it works now

The model changed: AWS now describes a **Free plan** and a **Paid plan** at sign-up. According to the official Free Tier page and the billing documentation:

- A new account receives $100 in credits, and up to $100 more can be earned by completing activities, so up to $200 in total.
- The Free plan ends after six months or when the credits are used up, whichever comes first.
- When a Free plan ends, the account closes; AWS keeps the content for 90 days, and within this period you can upgrade to the Paid plan.
- The Free plan gives access to selected services only; the Paid plan gives all services at pay-as-you-go prices.
- More than 30 services are "always free" within monthly usage limits.

Sources: [aws.amazon.com/free](https://aws.amazon.com/free/) and the [billing guide "Choosing a plan"](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/free-tier-plans.html). Offers change, so the page on the day you sign up is the only source to trust.

An important point: the Free plan is designed so that charges do not arise while you learn, but the Paid plan bills everything above the credits. Choose the plan consciously, and do not click "upgrade" because a console banner suggested it.

## AWS Console, login and "aws.amazon.com login"

The AWS Management Console is the web control panel. Two kinds of login exist, and mixing them is a common beginner mistake:

- **Root user** is the email you registered with. It can do everything, including closing the account. Use it only for setup, protect it with two-factor authentication and do not give it to anyone.
- **IAM users or roles** are named accounts with limited rights. Every developer and contractor should get their own and lose it when the work ends.

Never send the root password to a freelancer in a messenger. If a contractor needs access, ask them which exact rights they need and create a limited user.

## Registration and payment from Uzbekistan

Whether an account can be opened and paid for from Uzbekistan depends on AWS's current rules for the country and the payment method, which the official pages quoted here do not list. Nothing in this article promises that registration or payment works. Check the sign-up page, the billing help and the supported payment methods on aws.amazon.com yourself, use only your own genuine details, and do not try to bypass checks. If it does not work, ordinary local or international hosting is the sensible alternative for a small business.

## AI on AWS: Amazon Bedrock

Amazon Bedrock is the AWS service for using AI models through an interface and API, aimed at developers who build an assistant or a document-analysis tool into their own product. The billing documentation also mentions that AWS Budgets can set a spending limit for Bedrock and block new Bedrock requests when the limit is reached ([AWS Budgets guide](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html)). For an owner without a developer this is not a starting point: for answering clients or writing texts, a ready chatbot is simpler. See [Using AI through an API: tokens, integrations and cost control](/en/blog/ai-api-for-business/).

## Billing surprises and budget alerts

Typical causes of a surprise bill: a test server nobody switched off, a storage bucket filled with video, traffic that exceeded the plan, a service started "to look" and forgotten.

AWS Budgets lets you set a monthly cost budget and send alerts to email or Amazon SNS when actual or forecast spending approaches a threshold. The documentation warns that there is a delay between the charge and the notification, and the cost can exceed the threshold before the alert arrives. So an alert is not a brake. Checklist for day one:

1. Turn on two-factor authentication for the root user.
2. Create a budget of a small amount and alerts at 50%, 80% and 100%.
3. Write down every resource you create and its owner.
4. Look at the billing page every week in the first month.
5. Delete test resources the same day.

## Illustrative example: a small shop's server

Illustrative example: a shop wants an application server. Lightsail at $5 per month is $60 per year. A developer proposes an EC2 machine with a managed database and a load balancer "for growth"; the total is several times higher and needs someone to maintain it. At 50 orders a day the shop does not need that. The decision rule: choose the simplest package that survives your busiest day with a margin, and move up only when real traffic shows the need. Numbers here are made up to show the logic; take real prices from the official calculator.

## From Level Marketing's experience: infrastructure should follow leads

Level Marketing is a marketing agency in Tashkent, three years old, with 25+ specialists and 30+ brands. Over more than 200 projects we have managed over $700,000 of ad budgets, and the money in every one of them is made where an ad turns into a conversation, not where the server stands. That is the lens to use for a cloud decision.

- Estimate your lead volume first. A site that receives a few dozen leads a day runs comfortably on ordinary hosting; a cloud makes sense when traffic changes sharply or the application is custom.
- Make the lead path robust before the server grows: form, notification, CRM. A lead deserves an answer within 30 minutes, the standard we keep, and a server that is up but has a broken form saves nothing.
- Measure the page speed before blaming the server; heavy photos are a common culprit.
- Ask the contractor to put cost alerts on every cloud account they create for you, and keep the owner login with yourself.

Our monthly report is presented in person in the client's office, and our 6-step process (brief, strategy, content, launch, optimisation, report) starts from the brief, that is, from what the business needs today. If you want an outside look at your site and ad funnel before you spend on infrastructure, ask for a free audit: [apply here](/en/request/). Related reading: [Cloudflare explained: DNS, SSL and site protection](/en/blog/cloudflare-for-business/).

## When ordinary hosting is enough

| Situation | Reasonable choice |
|---|---|
| Business-card site or blog | shared hosting or a site builder |
| Online shop on a ready platform | hosting or the platform's own plan |
| Custom application with growing load | VPS or a cloud platform |
| Photo and video archive | cloud storage with budget alerts |
| Data for an in-house AI tool | a cloud with a developer in charge |

## Questions and answers

### Is AWS free?

Not entirely. According to the official page new accounts receive credits and a Free plan with a six-month limit, and some services are always free within monthly limits; beyond that you pay. Read the current terms before registering.

### What is AWS Academy?

AWS Academy is a separate educational programme from AWS for schools and learners. Access rules depend on the educational institution, so check its official page; it is not a business account.

### Do I need AWS for a small business site?

Most often no. Ordinary hosting is simpler, cheaper to predict and supported by the hoster. A cloud makes sense when a developer needs custom infrastructure.

### How do I avoid an unexpected bill?

Set a budget with alerts on the first day, keep a list of resources, delete tests and remember that an alert may arrive after the cost has passed the threshold.

## Conclusion

AWS is a powerful toolbox, but a small business should enter it with a developer, a budget and a clear task. Start by writing down what you need the server to do, compare it with ordinary hosting and keep the owner access in your own hands. Level Marketing offers a free audit of your site and ad funnel if you want a second opinion.

## More on this topic

- [Domain and hosting: what they are, costs and checklist](/en/blog/what-are-domain-and-hosting/)
- [Using AI through an API: tokens, integrations and cost control](/en/blog/ai-api-for-business/)
- [What is Cloudflare: DNS, SSL and site protection setup](/en/blog/cloudflare-for-business/)
