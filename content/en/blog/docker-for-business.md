---
title: Docker explained: containers, licence and running n8n on a server
description: What Docker is and why developers ask for it, the Docker Desktop licence (250 staff and $10M), running n8n on a VPS with one command, prices as of December 2026.
date: 2026-12-13
slug: docker-for-business
type: article
tags: Docker, container, VPS, n8n, server
key: docker-biznes-uchun
rubric: biznes
---

Docker is a technology that packs a program together with everything it needs into one "box" (a container) and runs it the same way on any computer or server. When a developer says "we need Docker", they usually want the program to move to another server quickly and to avoid the "it works for me, not for you" problem.

## What Docker is and what a container is

A container is like a mobile kitchen: the stove, the dishes, the ingredients and the recipe are in one box. Wherever you ship it, the dish comes out the same. Without Docker, installing a program means a long list: Node, Python, a database, versions, all to be set up again on every server.

Three basic terms:

- **Image** — a ready "mould" of the program and its environment; it does not change;
- **Container** — a live copy started from an image;
- **Docker Hub** — a warehouse of ready images (for example the n8n image is stored there).

Docker is a product of Docker, Inc.; Docker Desktop is installed on a computer (Windows, macOS), while on a server people normally install Docker Engine.

## What Docker changes: 3 benefits for an owner

1. **Moving to another server in an hour.** Hosting got more expensive or the server is slow: move the image and the data folder to a new server and start it with one command.
2. **Test and production match.** What a developer checked on their computer works the same on the server.
3. **Updating and rolling back is easier.** A new version broke — go back to the previous image.

Docker is not magic: it does not solve security, backups or monitoring by itself. A person must still be responsible for these.

## Docker Desktop download and licence

Docker Desktop is downloaded from the official docker.com. The licence terms matter because some companies must buy a paid subscription. According to the official documentation ([docs.docker.com](https://docs.docker.com/subscription/desktop-license/)) Docker Desktop is **free** for:

- small businesses — **fewer than 250 employees AND annual revenue below $10 million**;
- personal use;
- education;
- non-commercial open-source projects.

A paid subscription is needed for professional use in larger organisations, government entities and commercial use beyond the free limits. Note that both conditions must hold at once: fewer than 250 employees and less than $10 million in revenue. Most small and medium businesses in Uzbekistan fall below that limit, but check your own situation against the official terms and with a lawyer.

## Price as of December 2026

The official pricing page ([docker.com/pricing](https://www.docker.com/pricing/)):

| Plan | Price | What is included |
|---|---|---|
| Personal | free | Docker Desktop, Engine, Hub, Scout; 1 user; 100 Docker Hub pulls per hour; 1 private repository |
| Teams | from $15 per user/month | audit logs, Hub roles, 2+ users, unlimited pulls and private repositories |
| Business | custom | SSO, SCIM, extended security, no user cap |

Prices change, so check the page before paying. The official page says nothing about whether payment from Uzbekistan works; test your payment method in advance.

## Does Docker have AI?

Docker mentions AI on its site like this: the pricing page lists "Sandboxes", an isolated environment for AI agents that write code, and the documentation site has an "Ask Docker" assistant. These are not Docker's main job (containers) and are not needed for the core work. Docker itself is not an AI product.

In practice AI helps you learn: you can ask ChatGPT, Claude or Gemini to "explain this docker-compose file in plain words". Just never send passwords, tokens or the contents of a `.env` file to an AI. On building code with AI: [AI for writing code: what a non-programmer can build](/en/blog/ai-for-writing-code/).

## Running n8n on a server with Docker

n8n is an automation tool; your own copy on your own server is usually run through Docker ([n8n explained](/en/blog/n8n-for-business/)). According to the official documentation ([docs.n8n.io/hosting/installation/docker](https://docs.n8n.io/hosting/installation/docker/)) the quick-test command looks like this:

```
docker volume create n8n_data
docker run -it --rm --name n8n -p 5678:5678 -v n8n_data:/home/node/.n8n n8nio/n8n
```

The documentation adds time-zone variables (`GENERIC_TIMEZONE`, `TZ`) to this command — replace them with your own zone. Important warnings:

- the first line creates a "volume" for data: without it the data disappears when the container is removed;
- `--rm` deletes the container when it stops — this is for testing only;
- the n8n documentation marks this page "outdated" and recommends the Docker Compose method for a working installation;
- the documentation says self-hosting n8n needs technical knowledge, otherwise data loss and security problems are possible; if you lack experience, consider n8n Cloud.

Steps (overview): rent a VPS → install Docker Engine following the official guide ([docs.docker.com/engine/install](https://docs.docker.com/engine/install/)) → start n8n with the Compose file from the current documentation → connect a domain and HTTPS → make a backup and update plan. Docker is also used for local AI such as Ollama, but the computer requirements differ: [Ollama for business: run AI on your own PC, models and costs](/en/blog/ollama-for-business/).

## From Level Marketing's experience: why an owner should not trust "one command"

Level Marketing is a marketing agency in Tashkent: 3 years, more than 200 projects, over $700,000 of ad budgets in Meta accounts. An owner needs to dig less into technical detail, but one rule holds: a technical solution must not break the sales chain.

When a lead from an ad lands in an automation, its speed matters: for the rule of replying to a lead within 30 minutes to work, the server must not "go down". So before moving automation to your own server ask yourself: if the server stops, where do leads go and who notices?

Across our ad accounts the average cost per lead is $1.89 in B2B and production, $1.59 in education and $0.49 in clinics (these are lead-form ad numbers, not sales). That means every lost lead is ad money already spent. Therefore:

- if a server is deployed, set up a daily check: a test request every morning;
- a backup of the data folder must be kept elsewhere;
- the administrator's access must belong to the company, not one employee.

Before choosing a technical solution recall the 6 steps of the process: brief and point A, strategy, content, launch, optimisation, report. The answer to "what will automation improve" comes in the first two steps. If you want to review the path from ad to lead together, [request a free audit](/en/request/).

## Docker install: yourself or a specialist

Installing Docker comes in two kinds. On a computer (for learning and tests) you install Docker Desktop: download the program and follow the installer. On a server (VPS) Docker Engine is installed through the command line, which needs SSH access to the server.

A practical rule for an owner: for practice, install Docker once on your own computer — then the word "container" stops being a mystery. Hand the working server to an experienced person and accept their work with the eight questions below.

## 8 questions for a developer or contractor

1. Why does this project need Docker — moving, a test environment or scale?
2. Where are the images stored (Docker Hub, a private registry) and who owns them?
3. Where is the data (database, uploaded files) and how often are backups made?
4. If the server goes down, how many minutes does recovery take?
5. Where are passwords and tokens kept (`.env`, a secrets store)?
6. How are updates done, by whom and when?
7. Who has access to the server and how is a departed employee's access closed?
8. Does the Docker Desktop licence apply to our company (250 employees / $10M)?

## Docker, ordinary hosting and a VPS without Docker compared

| Criterion | Docker (on a VPS) | Ordinary hosting | VPS without Docker |
|---|---|---|---|
| Setup complexity | medium, a technical person needed | low, through a panel | high, everything by hand |
| Moving | fast: image + data | site files and database | slow, set up again |
| Running your own programs (n8n etc.) | yes | usually no | yes |
| Responsibility | yours: security, backups | largely the hoster's | fully yours |
| Best for | automation, AI tools, special apps | an ordinary site, a business card | an experienced administrator |

An ordinary site and mail are fine on hosting: [What are a domain and hosting? Costs and checklist](/en/blog/what-are-domain-and-hosting/).

## Security and privacy

- Take only trusted official images from Docker Hub (check the official page and the publisher).
- If the server will hold customer data, check the legal requirements for storing it on lex.uz or with a lawyer.
- Before opening a container's ports to the internet find out who they are open to: an n8n login without a password is dangerous.
- Do not keep the administrator password in a developer's personal messenger.

## Questions and answers

### Is Docker free?

The Docker Personal plan is free; Docker Desktop is also free for small businesses (fewer than 250 employees and under $10 million revenue). Otherwise a paid subscription is needed. Check the terms on the official page.

### What is the difference between Docker Desktop and Docker Engine?

Docker Desktop is an app for Windows and macOS (with an interface). Servers usually run Docker Engine, whose installation guide is on docs.docker.com. The licence question mostly concerns Docker Desktop.

### What is Docker Hub?

Docker Hub is a catalogue of ready images. It holds official images of n8n, databases and other programs; the pricing page lists a free-plan limit of 100 pulls per hour.

### Does my business need Docker?

If you only have a website and Instagram — no. If n8n, your own CRM or a special app runs on a server — probably yes, but a developer or administrator decides that.

## Conclusion

For an owner, Docker mostly means "easy to move and repeat", while technical detail stays with a specialist. Licence terms, backups and access must stay with you. To check the path from ad to lead you can ask Level Marketing for a free audit.

## More on this topic

- [n8n explained: business automation, pricing and lead → CRM flow](/en/blog/n8n-for-business/)
- [Ollama for business: run AI on your own PC, models and costs](/en/blog/ollama-for-business/)
- [What are a domain and hosting? Costs and checklist](/en/blog/what-are-domain-and-hosting/)
