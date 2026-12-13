---
title: VS Code: what it is, vscode.dev and Copilot pricing for owners
description: What VS Code is, where to download it, how vscode.dev works in a browser, GitHub Copilot plans and how an owner without a developer can edit site text.
date: 2026-12-13
slug: vs-code-for-business
type: article
tags: vs code, code editor, vscode.dev, github copilot, hiring a developer
key: vs-code-biznes-uchun
rubric: biznes
---

VS Code (Visual Studio Code) is a free code editor from Microsoft: you open and edit the files of a website, a Telegram bot or a script in it. The official page describes it as "Free, built on open source", available for Windows, macOS and Linux. There is also a browser version, vscode.dev. For a business owner it is useful for two things: speaking the same language as a developer and making small edits yourself.

## What VS Code is and what it is used for

VS Code is not a programming language; it is a text editor. What Word is for documents, VS Code is for code files: HTML, CSS, JavaScript, Python, JSON and plain configuration. It colours syntax, flags errors, searches across all files and can "replace everywhere".

For an owner it has three practical values:

- you can open and look at a site or bot that a developer handed over;
- you can fix a price, phone number or text on a landing page without waiting for a programmer;
- you can check the words "the work is done": are the files, documentation and settings in place.

The official page now also stresses AI agents and a choice of models: Anthropic, OpenAI, Google, Microsoft or your own key (BYOK). More on that below.

## VS Code download: Windows and Mac

For the query "vs code download" the official site is one: code.visualstudio.com, the Download page. It detects your system: x64 "User Installer" for Windows, Universal .dmg for macOS, .deb for Linux. The requirements are listed on the page: Windows 10 or 11 (64-bit), macOS 12.0 or later.

Steps:

1. Type code.visualstudio.com by hand; do not click ads.
2. Click the button for your system ("Download for Windows").
3. Run the installer and keep the "Add to PATH" option.
4. The first time you open a folder, VS Code asks "Do you trust the authors of the files in this folder?". Answer "Yes" only for folders you trust: this is the Workspace Trust security feature.

"VS Code download for Windows 11" and "for Mac" lead to the same page: there is no separate "Windows 11 version", Windows 10 and 11 use the same installer.

## VS Code online: vscode.dev in the browser

VS Code online is the version at vscode.dev. According to the official documentation it is meant for browsing GitHub and Azure Repos repositories and making lightweight changes, with search, syntax highlighting and extension support. A GitHub repository can be opened directly with the address `vscode.dev/github/<organization>/<repo>`.

When a developer says "the code is on GitHub", you can look at it through vscode.dev with no install, even from a phone. The limit: the browser version does not offer everything the full desktop app does (such as a terminal and some extensions), so serious work is easier on a computer.

## What an owner should know when hiring a developer

When a site or bot is handed over, what matters is not VS Code but where the code is stored. Before signing, ask the developer for answers to this table.

| Question | Why it matters | A good answer |
|---|---|---|
| Where is the code stored? | So code does not vanish with the developer | Your GitHub account or organisation |
| Whose name are the domain and hosting in? | Ownership disputes | Your account |
| Are passwords and keys written in the code? | Theft of a bot token | A separate `.env` kept out of the repository |
| Is there a README? | A new developer gets started fast | Start-up steps are written down |
| Who updates it, and how? | Time to fix things | A named person and a deadline |

More on domain and hosting: [domain and hosting](/en/blog/what-are-domain-and-hosting/). To estimate cost, see [website cost](/en/blog/website-cost/), and the choice between a developer and a builder is covered in [how to build a business website](/en/blog/how-to-build-a-business-website/).

## AI in VS Code: Copilot, Cursor and Claude Code

VS Code itself is free and mainly an editor. AI features, per the official page, are added through GitHub Copilot. On GitHub's official plans page (as of December 2026):

| Plan | Price | What it gives |
|---|---|---|
| Free | $0 | 2,000 completions a month, limited chat and agent |
| Pro | $10 per user / month | unlimited completions, $15 monthly credits |
| Pro+ | $39 per user / month | premium models, $70 credits |
| Max | $100 per user / month | highest volume, $200 credits |

Prices change, and payment and Copilot availability from Uzbekistan should be checked at github.com/features/copilot/plans before you sign up. A detailed calculation: [GitHub Copilot](/en/blog/github-copilot-for-business/). A separate product with a similar idea is [Cursor AI](/en/blog/cursor-ai-for-business/), and a terminal agent is covered in [Claude Code](/en/blog/claude-code-for-business/).

## From Level Marketing's experience: site fixes and ad speed

Level Marketing is a marketing agency in Tashkent, 3 years old; 30+ brands trust us and we have managed more than $600,000 in ad budgets. A site fix directly affects advertising: ads bring people to the page, and a broken form burns the budget.

Illustrative example (a calculation, not a measurement): across our ad accounts a lead-form lead in education costs $1.59 on average. At $30 a day that is about 19 leads. If the site form breaks for a day and the ads send people to the site, that many enquiries are lost in a day. So:

- Learn to fix text, price and phone in an editor such as VS Code, or put a "fix within a day" term into the developer's contract.
- Save a copy of the file before editing, and test the form yourself afterwards: send an enquiry and confirm it reaches the CRM or Telegram.
- A lead should get a reply within 30 minutes, so test the form after every edit; otherwise the enquiry simply never arrives.
- For landing structure see [a landing page that converts](/en/blog/landing-page-that-converts/), and for speed see [website speed](/en/blog/website-speed/).

Our agency work follows 6 steps: brief and point A, strategy, content, launch, optimisation, report and point B. No site fix should delay the "launch" step. We make Reels in 48 hours, so the page has to be updated at the same pace. To review how your ads and site fit together, [request a free audit](/en/request/).

## Without a developer: 3 practical jobs

### 1. Change text on a landing page

1. Get a copy of the site files from the developer and put it in a separate folder.
2. In VS Code choose "File — Open Folder" and open that folder.
3. Press `Ctrl+Shift+F` and search for the old price ("890 000").
4. Type the new value and save with `Ctrl+S`.
5. Before uploading to hosting, open the page in a browser and check the result.

### 2. Understand a bot's settings

A bot folder may contain `config.json` or `.env`. Never send the token to anyone or paste it into chats; texts in the settings (greeting, price, working hours) can be changed, but do not touch the token.

### 3. Read code with AI

Remove the token and give the AI the file text:

> In this site file show where the phone number, price and enquiry form are. In plain words, tell me what is safe to change and what not to touch. The file has no tokens, do not ask for passwords.

Never upload keys, tokens or client data to an AI chat.

## Accepting the work: 6 checks

On the day a developer says "done", open VS Code and look. You do not need to program; you need order and questions.

1. The folder has a `README` that describes the start-up steps.
2. Passwords, tokens and keys are not written openly in files (search for "token", "password", "api_key").
3. The code has been moved to your GitHub account and you can see the history of changes.
4. The site form sends a test enquiry: check yourself that it reached the CRM or Telegram.
5. The page opens correctly on a phone and a computer and the images are not heavy.
6. It is clear whose name the hosting, domain and bot account are in, and this is written down.

The list is not about distrust but about an orderly handover. A good developer will not mind these questions, since they make later edits easier too.

## Extensions: what to install

VS Code is extended with plug-ins from the official Extension Marketplace. An owner needs few. A simple rule: before installing, look at the publisher name and download count, do not install extensions by unknown authors, and keep no more than 3-5 on a work computer. Any extension can read your files, so vet it like a phone app.

## Limits and privacy

According to Microsoft's documentation, VS Code sends telemetry, which can be switched off with the `telemetry.telemetryLevel` setting, value "off". If you work with company documents, check this setting.

An editor does not teach you to write code. Hand complex changes, payments and database work to a developer.

## Questions and answers

### Is VS Code free?

Yes, the official page says "Free, built on open source". AI services such as GitHub Copilot can be paid and have their own plans.

### Is there a separate VS Code version for Windows 11?

No. Windows 10 and 11 (64-bit) share one installer; get it from the Download page of code.visualstudio.com.

### Can VS Code be used in a browser?

Yes, at vscode.dev. It is meant for browsing GitHub repositories and small edits; some desktop features are missing.

### Is it risky to change site text yourself?

If you made a copy and tested the form after editing, replacing text is low risk. Do not touch the code logic.

## Who it is for

VS Code is not only for programmers: it helps an owner fix site text, look at files from a developer and check the quality of the work. If you want to write code yourself, count AI assistants (Copilot, Cursor, Claude Code) and their plans separately. To assess how your ads and site fit together, use Level Marketing's free audit.

## More on this topic

- [GitHub Copilot for business: plans, price, measuring benefit](/en/blog/github-copilot-for-business/)
- [Cursor AI for business: what it is, pricing and risks](/en/blog/cursor-ai-for-business/)
- [Claude Code: what it is and what a non-coder can build](/en/blog/claude-code-for-business/)
