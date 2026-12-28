---
title: GitLab explained: pricing, Duo AI and a handover checklist
description: GitLab keeps code, CI/CD and tasks in one place. Plans, how it differs from GitHub, and a 10-point checklist of what to demand when a developer hands over your site or bot.
date: 2026-12-13
slug: gitlab-for-business
type: article
tags: gitlab, repository, developer, technical brief, website order
key: gitlab-biznes-uchun
rubric: biznes
---

GitLab is a platform where developers store code, track changes and automatically test and publish them to a server: a code repository, CI/CD (automatic checks and publishing) and a task list in one place. For a business owner who ordered a website, app or bot, the main question is not technical: whose account does the code sit in? Below: plans, how it differs from GitHub, and a handover checklist.

## What GitLab is and why it matters

When a developer works on a project, every change is saved: you can see who added what and when, and go back to an older version if needed. The system that does this is Git; GitLab is the service that shows it in a browser: code, discussions, tasks and automatic checks.

An owner needs only three terms:

| Term | In plain words | What it gives you |
|---|---|---|
| Repository | the project's code and its history | if the developer leaves, work can continue |
| CI/CD | automatic checking and publishing of code | fewer errors, faster updates |
| Issues | a task list | you see what is done and what is left |

Even if you never write code, the repository is your asset: it contains what you paid for (the site, bot or app).

## GitLab.com vs self-managed

The official GitLab page lists three options ([about.gitlab.com](https://about.gitlab.com/install/ce-or-ee/)):

| Option | Who uses it | Who runs the server |
|---|---|---|
| GitLab.com | most people, quick start | GitLab the company |
| Self-managed | those who want it on their own server | you or your IT specialist |
| Dedicated | large companies (1000+ seats) | GitLab, in a separate environment |

For a small business GitLab.com almost always fits: no server to set up, update and back up. Self-managed makes sense only when there is a strict requirement to keep data in-house and an IT specialist to run it.

## GitLab pricing: plans (as of December 2026)

According to the official pricing page ([about.gitlab.com/pricing](https://about.gitlab.com/pricing/)):

| Plan | Price | Main points |
|---|---|---|
| Free | $0 | on GitLab.com up to 5 users in a private top-level group, 400 compute minutes a month |
| Premium | $29 per user per month (billed annually) | advanced CI/CD, project management, priority support, 10,000 minutes a month |
| Ultimate | by arrangement with sales | security, compliance and governance tools |

For Free the page lists 10 GiB of storage per project. Prices and terms change, so re-check the page before paying. The page does not separately state whether payment and account opening work from Uzbekistan, so check in advance: nothing is guaranteed.

For a small project Free is often enough: the developer creates the project in your account and does the rest.

## GitLab Duo: AI features

GitLab Duo is GitLab's family of AI assistants (code suggestions, explanations and more). According to the pricing page, on Free AI access comes through a separate purchase of "GitLab Credits", while Premium and Ultimate include credits worth $8 and $16 per user per month; these are marked as a limited-time offer and may change. Check the exact feature list on the page: AI products change fast.

For an owner, Duo is a developer's tool, not your task. Even if AI wrote the code, responsibility stays with the developer. On reviewing code: [GitHub Copilot for business: plans, price, measuring benefit](/en/blog/github-copilot-for-business/).

## GitLab vs GitHub: a neutral comparison

Both store code and support teamwork. Compare by criteria:

| Criterion | GitLab | GitHub |
|---|---|---|
| Core idea | code, CI/CD and tasks on one platform | code hosting and teamwork |
| Install on your own server | official self-managed option | check the official site |
| Familiarity among developers | wide | very wide |
| Price | Free, Premium $29/month, etc. | check the official page |

For an owner the platform matters less than who owns the account. If a developer is comfortable on their own platform, it does not get in the way of a contract; code can be moved later.

## From Level Marketing's experience: acceptance by facts

Level Marketing is a marketing agency in Tashkent; we have 25+ specialists (targeting, SMM, video, analytics) and 200+ projects behind us. Accepting a technical project works like accepting marketing work: instead of the word "done" you need a verifiable result.

What our facts mean for a client:

- **Decisions by facts.** We transcribed about 3,000 of our own ad videos and compared hook rate, hold rate and lead cost; our rules on hooks and video length come from that. Ask the same of a developer: not "everything works" but a test checklist and a result.
- **A 6-step process:** brief and point A → strategy (plan vs actual) → content → launch → optimisation → report and point B. At handover point B is written down too: what was delivered, where it lives, in whose account.
- **Report in person.** We present the monthly report to the client in person at their office. Ask the developer to hand over the same way, in front of you: open the repository from your own account.

| In our marketing work | At developer handover |
|---|---|
| Brief and point A | technical brief and current state |
| Plan vs actual | tasks and what was completed (issues) |
| Report, point B | version/tag, documentation and access list |

Ordered a site or bot and want to accept the technical side without surprises? [Leave a request for a free audit](/en/request/). A public case: [iComfort case: Instagram and paid ads for an electronics store](/en/blog/case-icomfort/).

## The owner's rule: the repository belongs in the company's account

The most common problem: the developer keeps the code in their personal account and gives the client view-only access. If you part ways or fall out, the code is gone. The right order is the reverse:

1. Create a company group in GitLab; the Owner is you or a trusted director, on a company email, not a personal one.
2. Turn on 2-step verification: [Google Authenticator explained: codes, moving phones, team rules](/en/blog/google-authenticator-for-business/).
3. Create the project repository inside that group.
4. Invite the developer to the group with the role they need (usually Developer, not Owner).
5. When the work ends, close their access.

The official plan table says Free allows up to 5 users per group: enough for a small project, but keep it in mind as your team grows.

## What to demand when a developer hands over a project

Add this list to the acceptance document:

1. The repository is in the company group and you are Owner.
2. All code, including the site, bot and admin part, is in the repository.
3. A `README` file explaining how to run it (which server, which command).
4. Secret keys (passwords, tokens, API keys) are not in the code but in a separate secrets section, and you hold the list.
5. Domain, hosting and database access are registered to you.
6. A database backup and restore instructions.
7. Copyright and ownership of the code are stated in the contract (check with a lawyer).
8. The working version is marked with a tag or version number.
9. A list of third-party services and who pays for them.
10. After the developer leaves, their access is closed and passwords are changed.

Help with the brief: [AI for a technical brief (TZ): interview prompts and example](/en/blog/ai-technical-brief-writer/); choosing criteria: [How to build a business website: site builder, AI or developer](/en/blog/how-to-build-a-business-website/). Cost: [Website cost in Uzbekistan: landing page, corporate site, store](/en/blog/website-cost/).

## The arithmetic: is Free enough or do you need Premium (illustrative example)

Illustrative example: a small team of an owner, 2 developers and a freelance designer, 4 people in all. Free allows up to 5 users in a private group, so the team fits. Premium for 3 people: 3 × $29 × 12 = $1,044 a year (billed annually, per the official pricing page).

| Question | Free | Premium |
|---|---|---|
| Do 4 people fit | yes (up to 5) | yes |
| Automatic check minutes | 400 a month | 10,000 a month |
| Yearly cost | $0 | $1,044 for 3 people |
| Who needs it | a small project, one site or bot | many projects, a frequently updated product |

Rule: start with Free. If minutes run out or the team exceeds 5 people, consider Premium. If a developer says "Premium is a must", ask which feature is missing from Free.

## What an owner can see in a repository

Even without reading code, three things on the repository's home page are enough:

- **Commits (change history):** when the last change happened. If nothing changed for a month, work may have stalled.
- **Issues:** open and closed tasks. The completed ones should match the contract stages.
- **README:** whether it says how to run the project. If it is empty, the handover is not ready.

Ten minutes once a month saves many surprises.

## GitLab sign in, upgrade path and other searches

"GitLab sign in" means logging in at gitlab.com; with 2-step verification on it asks for a code. "GitLab upgrade path" is the order of step-by-step updates of a self-managed installation: a technical question for an IT specialist; on GitLab.com the company updates it. "GitLab download" is needed only for self-managed, and only from the official about.gitlab.com page. An ordinary client downloads nothing: a browser is enough.

## Three uses

### 1. A website or app with a developer

You own the repository and the developer is an invited member. Weekly you can look at their tasks and changes without reading code: what is done shows by dates.

### 2. A Telegram bot and automation

The bot's code also lives in the repository. If the server breaks or the developer changes, a new specialist takes the repository and brings the bot back up. On bots: [How to create a Telegram bot: from BotFather to your first lead](/en/blog/create-a-telegram-bot/).

### 3. A tool you built yourself with AI

A small tool you made with AI is also worth putting in a repository so it is not lost. More: [Vibe coding for business: building tools with AI, no developer](/en/blog/vibe-coding-for-business/).

## Questions and answers

### Is GitLab free?

The pricing page lists the Free plan as $0, but with limits on users, compute minutes and storage. Check the current terms there.

### How do I sign in to GitLab?

Through gitlab.com with email and password. Turn on 2-step verification and store the codes safely.

### What is GitLab Duo?

GitLab's set of AI features. Depending on the plan it is provided through credits; details are on the official pricing page.

### Which to choose, GitLab or GitHub?

Choose the platform together with the developer. The main thing is that the repository is in the company's account and you are the owner.

## Conclusion

GitLab is a tool for the developer and a guarantee for the client: if the code is in your account, the access is yours and the handover checklist is done, the project is not tied to one person. To go through your marketing and site together, use Level Marketing's free audit.

## More on this topic

- [GitHub Copilot for business: plans, price, measuring benefit](/en/blog/github-copilot-for-business/)
- [AI for a technical brief (TZ): interview prompts and example](/en/blog/ai-technical-brief-writer/)
- [How to build a business website: site builder, AI or developer](/en/blog/how-to-build-a-business-website/)
