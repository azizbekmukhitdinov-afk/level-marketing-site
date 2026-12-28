---
title: Jitsi Meet explained: free video calls, own server and privacy
description: What Jitsi Meet is, joining without an account, self-hosting, recording and privacy rules, a neutral table versus Zoom and Google Meet, as of December 2026.
date: 2026-12-13
slug: jitsi-meet-for-business
type: article
tags: Jitsi Meet, video calls, online meeting, open source, privacy
key: jitsi-meet-biznes-uchun
rubric: biznes
---

Jitsi Meet is a free, open-source video meeting service: a client opens a link and joins without creating an account. The official jitsi.org page describes it as fully encrypted and 100% open source. You can also install it on your own server, so the calls stay inside your company.

## What is Jitsi and who is behind it (jitsi meet, jitsi online)

Jitsi is a family of video projects, and Jitsi Meet is the part for meetings in the browser and apps. The official page states that Jitsi is a trademark of 8x8, Inc., and promotes a paid service called JaaS (Jitsi as a Service) from the team that builds Jitsi. So one name covers three different things:

- the open-source software, free to download and run on your own server;
- meet.jit.si, the public server where anyone can create a room instantly;
- JaaS, the paid managed version from 8x8 (see 8x8's official page for prices).

Features listed on the official page: screen sharing, invitations by a custom URL, chat, shared document editing through Etherpad, HD audio and encryption by default. The official jitsi.org page does not list AI features; below is how to use an external AI after a meeting.

## Jitsi Meet online: joining without registration

To use Jitsi Meet online, open meet.jit.si, type a meeting name and press "Start meeting". The official page says no account is needed. You only send the client a link.

One security point matters. Jitsi's own security page says the meeting name works as an access credential: anyone who learns it can try to join. So do not call a room "meeting" or "demo". Use a random name (for example 12 characters), set a password and keep a lobby on. The password resets when the last participant leaves, so set it again for every meeting.

The public server's limits on participants and time are not listed on the official jitsi.org page; look for them in the terms of service. Before an important meeting, read the terms and run a test call with 3–4 people.

## Jitsi Meet download and install

A computer needs only a browser. For the mobile app and desktop client use only the links on the official jitsi.org page, the App Store or Google Play. Do not download "pro version" files from Telegram channels: the software is free anyway, so a "cracked" copy gives you nothing except possible malware.

Check the interface language in the app settings: the official page does not promise Uzbek. Russian is familiar to most clients, but confirm that in the app too.

## Jitsi on your own server: calls stay in the company

Jitsi's main distinction is that you can deploy it yourself, so meeting traffic does not pass through a third-party service. According to the official handbook (jitsi.github.io/handbook) you need:

| Requirement | Value in the official guide |
|---|---|
| Operating system | Debian 12 or newer, Ubuntu 24.04 or newer |
| Domain | for example meet.yourdomain.uz, an A record to the server's public IP |
| Ports | 80/TCP and 443/TCP (web and certificate), 10000/UDP (audio and video), 5349/TCP (fallback if UDP is blocked) |
| Certificate | Let's Encrypt recommended; self-signed does not work for mobile apps |
| Recording | a separate component (Jibri); not covered in the quick-start guide |

This is an IT specialist's job, and the owner asks three questions: whose account the server is on, whether backups exist, and who watches updates. According to 8x8's information, it provides no commercial support for self-hosted Jitsi, so your specialist is responsible for outages.

Where personal data must be stored is a legal question: check Uzbekistan's requirements on lex.uz or with a lawyer; no legal advice is given here.

## Recording and privacy

Recording works differently on the public server and on your own, so test it in advance. On your own server recording needs the separate Jibri component; in JaaS, according to 8x8, recording is a paid add-on.

Privacy rules (a working routine, not legal advice):

1. Warn participants and get consent before recording: voice and face are personal data.
2. Store the recording not in a shared folder but where only the right people have access.
3. Set a retention period (for example 90 days) and delete after it.
4. Encryption limits: according to Jitsi's page, E2EE works in Chromium 83+ browsers and covers only audio, video and screen sharing; chat and polls are not covered.

## Three business uses

### 1. A proposal presentation to a client

Upload the presentation in advance, test the screen-share button and send the link and password in one message. Right after the meeting send a written summary: what was agreed, the deadline and the next step.

### 2. A meeting with remote staff

For short daily meetings one permanent room works (random name, password). The rule: the agenda goes in the chat before the meeting, 15 minutes, and at the end every task has an owner and a deadline.

### 3. An online consultation

For a doctor, lawyer or trainer: a separate room per client, a lobby, and recording only with the client's consent. For health and financial topics consider your own server instead of the public one.

## AI after the meeting: a copyable prompt

Jitsi does not write summaries itself (no such feature is listed on the official page). If you have a recording or notes, you can use ChatGPT, Claude or Gemini:

> Below are meeting notes. Write a short summary: 1) decisions made, 2) a task table (task, owner, deadline), 3) open questions. Do not add anything that is not in the notes.

Caution: get consent or remove names before sending a client's personal or commercial data to an external AI.

## From Level Marketing's experience: how to run meetings and client contact

Level Marketing is a marketing agency in Tashkent, three years old, with 25+ specialists and 30+ brands. Across 200+ projects we have managed more than $700,000 in ad budgets.

When choosing a video tool, speed and routine matter more than the tool itself. Our rule is to answer a lead within 30 minutes. The first reply sets the tone, so the meeting link must be ready in advance: the client joins in one tap. Put the link, password and time in a single message.

The second rule is about reporting: we present the monthly report in person in the client's office. If your own client is in another city or country, hold that meeting online and keep the structure: numbers first, then conclusions, then next month's plan. Test screen sharing before the start.

Our work follows six steps: brief and point A, strategy (plan versus actual), content, launch, optimisation, report and point B. A short meeting, online or offline, is useful at the end of each step. The choice of program is secondary; the agenda is what counts.

| Rule | What to do |
|---|---|
| Reply to a lead | within 30 minutes, with a meeting link |
| Report | once a month: numbers and conclusions |
| End of a meeting | task, owner and deadline in writing |

To review your client communication routine together, [request a free audit](/en/request/).

## Jitsi Meet, Zoom and Google Meet: a neutral comparison

These are criteria you can check on the official pages. Prices and limits change: verify them yourself before deciding.

| Criterion | Jitsi Meet | Zoom | Google Meet |
|---|---|---|---|
| Account to join | jitsi.org: not needed | the meeting is created with an account, a guest joins by link | created with a Google account |
| Open source | yes | no | no |
| Own server | possible | no | no |
| Official AI assistant | not listed on the page | yes, [Zoom AI Companion](/en/blog/zoom-ai-companion-for-business/) | depends on the plan, [Google Meet](/en/blog/google-meet-for-business/) |
| Support | community; for business, JaaS from 8x8 | commercial | commercial |

More: [Zoom for business: free 40-minute limit, plans and security](/en/blog/zoom-for-business/) and [Microsoft Teams explained: free plan, price and work-chat rules](/en/blog/microsoft-teams-for-business/).

## Illustrative example: 10 minutes of checks before a meeting

An agency holds 5 client presentations a month, 45 minutes each (illustrative example). Adding 10 minutes of technical checks to each costs 50 minutes a month, which is cheaper than losing 5–10 minutes to "we can't hear you". The checklist:

1. Browser updated, Chromium-based.
2. Microphone and camera selected.
3. Presentation file open.
4. Room name random, password set.
5. Backup channel: the client's Telegram.

## Questions and answers

### Is Jitsi Meet free?

The official page calls it free and open source. If you install it on your own server, the server cost and the specialist's time are counted separately. 8x8's JaaS is paid.

### Do you need an account for Jitsi Meet?

According to the official page you can use it without an account: opening the link is enough.

### Does Jitsi work in Uzbekistan?

The official pages list no special restriction or guarantee for Uzbekistan. Test it on your own internet before an important meeting and prepare a backup channel.

### Does Jitsi record calls?

The official jitsi.org page does not mention recording. On your own server the Jibri component is needed; in JaaS recording is paid. Get consent before recording.

## Conclusion

Jitsi Meet fits when you need joining without an account and control over your own server: a client presentation, an internal meeting, a consultation. If you need a large team and vendor support, look at commercial services too. To review your client communication routine, use Level Marketing's free audit.

## More on this topic

- [Zoom for business: free 40-minute limit, plans and security](/en/blog/zoom-for-business/)
- [Google Meet for business: free limits, price, minutes template](/en/blog/google-meet-for-business/)
- [Video podcasts for business: expertise and a content engine](/en/blog/video-podcast-for-business/)
