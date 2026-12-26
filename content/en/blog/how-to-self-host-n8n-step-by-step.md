---
title: How to self host n8n step by step with Docker Compose
description: How to self host n8n: a free Oracle Always Free server, a domain, Docker Compose with HTTPS, backups and updates, with commands, limits and safety rules.
date: 2026-12-27
slug: how-to-self-host-n8n-step-by-step
type: article
tags: n8n, self-hosting, Docker, automation
key: n8n-bepul-serverga-ornatish-bosqichlari
rubric: biznes
cohort: biz3
---

To self host n8n, take a Linux server (a free one is possible under Oracle Cloud Always Free), point a subdomain at it, install Docker and start n8n with Traefik through Docker Compose. The software itself costs nothing in the self-hosted community form, but the domain, maintenance time and responsibility for data stay with you.

## What a free server really means

Free means limited resources and no guarantee. According to [Oracle's official documentation](https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm), as of December 2026 Always Free covers Arm Ampere A1 capacity (2 OCPUs and 12 GB in total) and up to two small AMD machines with 1 GB each.

- The server is created in your home region, and you may hit an "out of host capacity" error.
- If CPU, network (and memory on A1) stay under 20% for 7 days, the instance may be reclaimed.
- According to [Oracle's documentation](https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier.htm), most users need a mobile phone number and a credit card to sign up; the card is not charged unless you upgrade. Check at sign-up whether yours is accepted.

Small n8n workflows barely load a machine, so plan for reclamation and never rely on it without backups. The alternative is a low-cost paid server such as [Hetzner](/en/blog/hetzner-for-business/).

## What you need

| Item | Purpose | Cost |
|---|---|---|
| Linux server (Ubuntu) | runs n8n | free or paid |
| Domain or subdomain | HTTPS and webhooks | usually paid |
| Docker and Compose | installation | free |
| Email | TLS certificate | free |
| Backup storage | recovery | by size |

The [n8n documentation](https://docs.n8n.io/deploy/host-n8n/install-options/use-a-cloud-provider/use-docker-compose) recommends self-hosting for experienced users. If servers are new to you, consider n8n Cloud, described in [n8n explained](/en/blog/n8n-for-business/). For the container tool see [Docker explained](/en/blog/docker-for-business/).

## Installation steps

The order follows the n8n Docker Compose guide.

1. Create the server, log in with an SSH key and disable password login.
2. In the cloud panel and server firewall open only ports 22, 80 and 443.
3. Install Docker Engine and Compose, then check `docker --version` and `docker compose version`.
4. Create an `n8n` A record pointing at the server IP.
5. Make folders: `mkdir n8n-compose`, and inside it `mkdir local-files`.
6. Fill `.env` with `DOMAIN_NAME`, `SUBDOMAIN`, `GENERIC_TIMEZONE=Asia/Tashkent` and `SSL_EMAIL`.
7. Copy `compose.yaml` from the official guide; it has `traefik` and `n8n` services.
8. Run `sudo docker compose up -d`.
9. Open `https://n8n.yourdomain.uz` and create the owner account immediately.

Port 5678 is bound to the server only (127.0.0.1); outside access goes through Traefik over HTTPS. Do not rewrite the compose file from memory, since an outdated example breaks the setup.

## If it does not open

DNS and ports cause most problems. Check the A record points to the right IP and that 80 and 443 are open both in the cloud panel and on the server. With no certificate, read `sudo docker compose logs traefik`. A wrong webhook URL means checking `N8N_WEBHOOK_URL` in compose (`WEBHOOK_URL` in older versions).

## From Level Marketing's experience: the process matters more than the server

Level Marketing is a marketing agency in Tashkent with three years of work, more than 25 specialists and over $600,000 of ad budgets managed in Meta accounts.

The costliest mistake in lead automation is notifications that silently stop. Our standard is to reply to a lead within 30 minutes, and nobody can meet it if a free server is off. We advise against connecting your ad lead flow to an untested machine and suggest keeping a second way to see leads, for instance inside Meta itself.

Across our ad accounts the average lead-form cost in education is $1.59: ten lost enquiries can cost more than server rent. To check your lead path, [request a free audit](/en/request/).

Write down who logs in, who pays for the domain and who applies updates.

## Backups and updates

n8n data and the encryption key live in the `n8n_data` volume. Lose the key and saved credentials cannot be opened, so back up the volume regularly and keep a copy elsewhere. Test a restore at least once.

Before updating read the release notes, take a backup, then pull the new image and restart following the official instructions. Once a week review failed executions.

## Safety rules

- Strong password and two-factor protection for the owner.
- SSH by key only.
- Keep the operating system updated.
- Give workflows keys with minimum rights.
- Never import someone else's workflow without reading it.

See [what permissions not to give an AI agent](/en/blog/what-permissions-not-to-give-an-ai-agent/) for the rights to withhold.

## Questions and answers

### Can I skip the domain?

A local install is fine for trials, but webhooks and Telegram need a public HTTPS address.

### Is a free server enough?

It may cope with small workflows, but there is no guarantee and it can be reclaimed.

### How is this different from installing on a computer?

A server runs around the clock, while a laptop sleeps.

### How do I add a Telegram bot afterwards?

See [how to build a Telegram AI bot with n8n](/en/blog/how-to-build-a-telegram-ai-bot-with-n8n/).

## The short version

A free server is a good start for learning and internal tasks. For flows that sales depend on, plan backups, monitoring and a dependable machine. A free audit shows where enquiries are lost.

## More on this topic

- [n8n explained: business automation, pricing and lead → CRM flow](/en/blog/n8n-for-business/)
- [Docker explained: containers, licence and running n8n on a server](/en/blog/docker-for-business/)
- [What is Hetzner: cloud server price, account checks and control](/en/blog/hetzner-for-business/)
