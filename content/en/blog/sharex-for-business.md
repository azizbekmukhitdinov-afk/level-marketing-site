---
title: ShareX download: screenshots and screen recording, where files go
description: What ShareX is, where to download it from the official site, screenshots, GIF and screen recording, and the auto-upload risk (December 2026). Bug report template.
date: 2026-12-13
slug: sharex-for-business
type: article
tags: ShareX, screenshot, screen recording, Windows, staff guide
key: sharex-biznes-uchun
rubric: biznes
---

ShareX is a free, open-source program for Windows that takes screenshots, draws arrows and numbers on them, records GIFs and screen video and sends the result to a chosen destination. The official site is getsharex.com. The main warning: until you have checked where uploads go, do not capture screens that contain client data.

## What ShareX is and who makes it

ShareX has been developed by the ShareX Team since 2007. The official page describes it as a free and open-source screenshot tool with no advertisements, no account needed and a lightweight footprint. Platform: Windows only. The site has a separate "macOS and Linux artifacts" page, but the main program is built for Windows.

According to the site, ShareX has been downloaded more than 34 million times and has been in development for over 18 years. The interface language list includes Russian; Uzbek is not visible in the list. Alongside the new interface the site offers "ShareX Classic", the familiar look of earlier versions: if the new design does not suit you, go back to the old one.

## ShareX download: the official site and version

Take the program only from getsharex.com/downloads or from the Microsoft Store and Steam links the site gives. Options: Setup (installer), Portable (no installation), Dev build (test build), Microsoft Store and Steam. Searches such as "sharex download" or "sharex download for PC" sometimes show copies with an advertising installer: put only the official version on a work computer. The source code is open and visible on GitHub (search "sharex github").

On the official changelog (December 2026) the latest version is 22.5.0 of 26 November 2026. It updates text recognition (OCR): PaddleOCR replaces Windows OCR, it is stated to support more than 100 languages and runs on the device itself. Uzbek support is not named on the page, so test it yourself.

## What ShareX can do

From the official page:

| Group | What is there |
|---|---|
| Capture methods | full screen, active window, selected region, scrolling page, monitor |
| Screen recording | video and GIF |
| Annotation | rectangle, arrow, text, numbered step (Step), blur, pixelate, highlight |
| After-capture actions | copy to clipboard, save to file, open in editor, QR code |
| Upload | image, file, text, URL; link shortening |
| Extra tools | ruler, colour picker, OCR, image resizer, GIF trimmer |

About AI: ShareX has no generative AI. The only "smart" feature is text recognition (OCR), described above, which runs locally. For wording, structuring a bug description or writing a guide use an external assistant (ChatGPT, Claude, Gemini), but do not send it a screen with client data. More: [AI and data privacy: what never to paste and which plan to use](/en/blog/ai-data-privacy/).

## Warning: upload destinations and confidential screens

According to ShareX's privacy policy (getsharex.com/privacy-policy) the application itself collects no data. It sends files only to third-party services that the user has chosen and configured. For update checks it uses the GitHub API. So the risk is not in the program but in your settings: a screenshot goes wherever the upload destination points.

Rules for a business:

1. On first launch open the Destinations settings and see where uploads go. If unsure, turn uploading off.
2. In After capture tasks clear the "Upload image to host" tick. Keep copy to clipboard and save to file.
3. If you need uploading, choose the company's own storage. The official site has separate guides for Amazon S3, Google Cloud Storage and Cloudflare R2.
4. Turn on "Show Before upload window": the program will ask before every upload.
5. Before capturing a screen that shows a client's name, phone, payment sums or passwords, hide the data with Blur or Pixelate.

A public link is open: anyone who knows it sees the picture. So attach the file to the chat or bug tracker yourself rather than sending a public link. The same risk is described in [Lightshot for business: public prnt.sc links and a safe workflow](/en/blog/lightshot-for-business/).

## 3 business uses for ShareX

### 1. A bug report for a developer

A developer cannot act on "it does not work". Template:

1. Capture the error screen with Region capture so the error text and the address bar are visible.
2. Mark the place with an arrow and number the actions with the Step tool: 1, 2, 3.
3. For a complex case record a GIF: in 10–15 seconds the pressed buttons are visible.
4. Add to the message: what you did, what you expected, what happened, browser and date.

On writing tasks, see [AI for a technical brief (TZ): interview prompts and example](/en/blog/ai-technical-brief-writer/).

### 2. A guide for a staff member

To explain an action in the CRM or a till program to a newcomer, capture every step. Add a Step number and one sentence to each picture. Keep the finished guide in a work folder. How to write and update such documents is in [Business SOPs: how to write them and keep them alive](/en/blog/business-sops/). If you need to explain with video, there are [OBS Studio](/en/blog/obs-studio-for-business/) and [Loom AI](/en/blog/loom-ai-for-business/).

### 3. A report screenshot with marked numbers

A snapshot of an ad or sales table with a frame around the key figure, sent to a manager, takes ten minutes. Rule: add one conclusion to the picture ("CPL up: week 3") and leave only the needed row in the frame. Cover confidential columns (client phone, prices) with Blur.

## From Level Marketing's experience: the report and the screenshot

We present our report in person in the client's office every month. Do the same: give each number in a report one sentence and one arrow. That is what the screenshot is for: when a mark saying "what changed" stands next to a figure, the talk moves from explaining the number to the question "what do we do next".

Level Marketing is a marketing agency in Tashkent, 3 years old, with 25+ specialists and 30+ brands. We have managed more than $600,000 of ad budgets in Meta accounts; that is an ad figure, not sales. Three rules for a staff member working with screenshots:

| Rule | How to follow it |
|---|---|
| Confidentiality | cover client phones and sums with Blur |
| Clarity | one conclusion and one mark per picture |
| Destination | the picture goes only to company storage or the work chat |

Our own CRM has an AI assistant: it checks the quality of sales calls and reminds the team about leads with no call. The lesson for you: keep lead data in one system, not in a random free service. Instead of uploading a client's screen, copy the needed field into the CRM or an internal folder.

One more practical rule: reply to a lead within 30 minutes. A short staff guide (with screenshots, no more than 5 steps) helps to keep it: a newcomer sees which button to press and what to write in the first message. Our specialists' bonus depends on the client renewing; clear reports and guides help keep a client, so invest time in them.

If you want us to look at your ad report or your lead handling, [request a free audit](/en/request/).

## ShareX, Lightshot and Windows tools: a neutral comparison

| Criterion | ShareX | Lightshot | Built-in Windows tool |
|---|---|---|---|
| Price | free, open source | free | part of the system |
| Video and GIF recording | yes | check | recording options depend on version |
| Annotation tools | many (Step, Blur, Spotlight) | simple | simple |
| Auto-upload | configurable, you choose | cloud upload exists | none |
| Difficulty | medium | low | low |

Rule: if you take one or two screenshots a day, the built-in Windows tool is enough. If you need annotation, GIFs and batch work, take ShareX. [Lightshot](/en/blog/lightshot-for-business/) needs separate care because of public links. For browser work see [Google Chrome for business: profiles, passwords and extensions](/en/blog/google-chrome-for-business/).

## Bug report template: a filled example

An illustrative example. An online shop owner writes to a developer. A bad message: "The cart does not work". A good one looks like the table below.

| Field | Filled example |
|---|---|
| Date and time | 13 December, 14:20 |
| Device and browser | Windows, Chrome |
| Page | /cart/ |
| Steps | 1) product added 2) "Checkout" pressed 3) page stayed blank |
| Expected result | the order form opens |
| Actual result | blank screen, GIF attached |
| Picture | 1 screenshot, error text marked with an arrow |

With such a report the developer starts work without follow-up questions. Keep the template in Word or Google Docs and copy it each time. ShareX can quickly copy the picture to the clipboard or save it to a file for pasting into a chat window, but before sending make sure no other client's data is in the picture.

## Limits

- Windows only; the main program does not run on Mac.
- There are many settings; allow 20–30 minutes for the first setup.
- If auto-upload is left in the wrong state, data can go to a third-party service.
- Always check OCR results, especially for Uzbek text.
- For a team, fix the rule: who uploads what and where.

## Questions and answers

### What is ShareX?

ShareX is a free, open-source Windows program that captures the screen, annotates the image, records GIFs and video and sends the result to a chosen destination.

### Where is it safe to download ShareX?

Only from getsharex.com or from the Microsoft Store and Steam through links on the site. "Free" copies on other sites can carry ads or malware.

### Does ShareX upload screenshots to the internet by itself?

According to the official privacy policy the program sends files only to a third-party service that you chose and configured. Check the upload settings and turn them off if unneeded.

### Does ShareX work on Mac or on a phone?

The main program is for Windows. The site has a page for macOS and Linux, but Mac owners will usually find the system tool or another program more convenient.

## Conclusion: who ShareX suits

ShareX suits a manager, an SMM specialist or an assistant who often captures the screen on Windows for reports, guides and bug descriptions. One rule matters most: choose the upload destination yourself and cover confidential data. To review your reports and lead handling, book Level Marketing's free audit.

## More on this topic

- [Lightshot for business: public prnt.sc links and a safe workflow](/en/blog/lightshot-for-business/)
- [OBS Studio review: screen recording and live streams, settings](/en/blog/obs-studio-for-business/)
- [Business SOPs: how to write them and keep them alive](/en/blog/business-sops/)
