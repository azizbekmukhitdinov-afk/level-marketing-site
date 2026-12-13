---
title: Speedtest for business: how to measure internet speed properly
description: What Speedtest, fast.com and Yandex Internetometer measure, what download, upload, ping and jitter mean, speeds for Zoom and live streams, plus a provider complaint template.
date: 2026-12-13
slug: speedtest-for-business
type: article
tags: speedtest, internet speed, ping, jitter, provider
key: speedtest-biznes-uchun
rubric: biznes
---

Speedtest is an internet speed measurement service; the best known is Speedtest by Ookla. It shows four things: download, upload, ping and jitter. For a business, upload and stability matter most: video calls, live streams and uploading Reels depend on them. Below is the right order for measuring and approximate requirements for common work tasks.

## What Speedtest measures: download, upload, ping and jitter

**Download** is the speed at which data reaches you: opening websites, watching video, downloading files. **Upload** is the speed at which data leaves you: your video in Zoom, a live stream, uploading Reels to Instagram, sending files to the cloud. **Ping** is the time a small packet takes to reach a server and return (in milliseconds); lower is better. **Jitter** is the variation in ping; with high jitter a voice call breaks up. Some tests also show packet loss.

Home providers often advertise download, while upload can be much lower. For a business your own upload measurement matters more than the advertised figure.

## Speedtest by Ookla, fast.com and Yandex Internetometer: what is the difference

All three answer the same question but show different things.

| Service | What it shows | Note |
|---|---|---|
| Speedtest by Ookla | Download, upload, ping; jitter appears in the results | You can pick a server |
| fast.com (Netflix) | Download first; "Show more info" adds upload and latency | Netflix announced the addition of upload and latency |
| Yandex Internetometer | Incoming and outgoing speed | As described on the Yandex page |

Searches such as "speedtest uz" and "speedtest uztelecom" usually mean measuring to a local provider's server: in Speedtest you can choose a server manually. "Speedtest google" also works: the built-in test in Google search gives a simpler result. It is more reliable to use two services and compare.

About the Speedtest Global Index: the ranking is updated regularly, so look up the current country ranking on Ookla's own page.

## How to measure internet speed properly: 7 steps

Wrong measuring is the most common mistake. Before you complain to your provider:

1. **Plug in a cable.** Wi‑Fi lowers the result, especially through a wall.
2. **Close other apps.** Downloads, cloud sync and open videos eat the channel.
3. **Disconnect other devices** or make sure they are idle.
4. **Measure against several servers.** The gap between near and far shows up.
5. **Measure at different hours.** For example 10:00, 15:00 and 21:00.
6. **Run at least 3 tests and take the average.** One result can be a fluke.
7. **Keep a record.** Save screenshots with the date and time.

## How much speed each task needs (approximate table)

Some figures come from official service pages, some are approximate. Do not take the "approximate" rows as a hard norm.

| Task | Requirement | Source |
|---|---|---|
| Zoom, 1:1 video, 720p | ≈ 1.2 Mbps both ways | Zoom official page |
| Zoom, group video, 720p | upload ≈ 2.6 Mbps, download ≈ 1.8 Mbps | Zoom official page |
| Zoom, group video, 1080p | upload ≈ 3.8 Mbps, download ≈ 3.0 Mbps | Zoom official page |
| Zoom, screen sharing | ≈ 50–150 kbps | Zoom official page |
| YouTube live, 720p | encoder bitrate ≈ 3–8 Mbps | YouTube help |
| YouTube live, 1080p, 30 fps | ≈ 5–14 Mbps | YouTube help |
| Uploading Reels | Approximate: for a 10–20 second clip, 3–5 Mbps upload is comfortable | Approximate |
| Cloud CRM (tables, cards) | Approximate: 5–10 Mbps for a small team and low ping | Approximate |
| IP telephony | Approximate: ≈ 0.1 Mbps per call and low jitter | Approximate |

Sources: [Zoom recommended bandwidth](https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0060748) and [YouTube live encoder settings](https://support.google.com/youtube/answer/2853702). YouTube's own page advises running a speed test and choosing a quality your upload can sustain.

## Illustrative example: a live stream calculation

**Illustrative example (the numbers are invented).** A shop wants a 1080p, 30 fps stream; YouTube lists 5–14 Mbps, so take the middle, 8 Mbps. The test results:

| Time | Upload (Mbps) |
|---|---|
| 10:00 | 22 |
| 15:00 | 14 |
| 21:00 | 6 |

If the stream is at 21:00, 6 Mbps of upload cannot carry 8 Mbps. The fix: lower the bitrate to 4 Mbps (720p) or move the stream to 15:00. A general rule: upload should be at least twice the bitrate you need, so about 16 Mbps for 8 Mbps. For stream setup see the [OBS Studio article](/en/blog/obs-studio-for-business/) and for selling see [live selling](/en/blog/live-selling/).

## What matters for Zoom and video meetings

In a video call, stability matters more than raw speed: low ping and small jitter. Before a call, measure over cable and stop downloads on the second computer. Zoom settings and security are covered in [Zoom for business](/en/blog/zoom-for-business/).

## IP telephony and cloud CRM: stability over speed

A cloud CRM works with small requests, so a huge download is not needed; ping and the absence of dropouts matter. In IP telephony the voice travels as a stream of small packets: even on 100 Mbps, high jitter breaks a conversation. A rule for a call centre or sales team: during work hours (say 11:00 and 16:00) watch ping and jitter for 15 minutes in a row. If values jump often, the cause is usually Wi‑Fi or an overloaded network: switch to cable and put phones on a separate network segment.

A simple checklist for a small office:

- The router is in a central, open place and its firmware is up to date.
- Phones and computers are on cable.
- There is backup internet (a second provider or a phone hotspot).
- The contract states a guaranteed minimum speed and a repair deadline.
- Once a month you measure at the same hour and log the result in a table.

## From Level Marketing's experience: speed and reply time

Level Marketing has worked in Tashkent for three years, with 25+ specialists. Internet speed seems far from our field, but two of our rules depend on it directly: Reels are produced in 48 hours, and a lead gets a reply within 30 minutes. The first needs fast upload of finished video, the second needs a CRM and phone that never drop.

Across our ad accounts, the average cost per lead-form lead is $1.59 in education, $0.49 for clinics and $0.39 for electronics stores. These are Meta ad numbers, not sales. The practical conclusion: if a lead is cheap and the manager replies late, the delay is what makes everything else expensive. A lead that arrives on a day the internet was down is a paid-for and lost lead. So backup internet in the office and a ping/jitter check during calls are cheap insurance.

| Niche | Average lead cost across our ad accounts |
|---|---|
| Education | $1.59 |
| Clinics and medicine | $0.49 |
| Electronics stores | $0.39 |

If you work in B2B, see the public case of a wholesaler: [TEH case: a power tools wholesaler goes online — 18,661 enquiries at $0.51 each](/en/blog/case-teh-power-tools/). In a free audit we go through your ads and lead handling: [leave a request](/en/request/).

## What to tell your provider

Write the complaint with numbers. Template:

> Contract number: ___. Speed in my plan: ___ Mbps. Measured over cable with no other apps: at 10:00 download ___ / upload ___, at 15:00 ___ / ___, at 21:00 ___ / ___. Ping ___ ms, jitter ___ ms. Results are in the attached screenshots. Please check the cause and tell me when it will be fixed.

If the plan says "up to" N Mbps, ask for the guaranteed minimum in the contract. For a business, compare dedicated corporate plans and response times.

## Questions and answers

### Can I trust a Speedtest result?

It depends on conditions: Wi‑Fi, server, time. Do not rely on one result; measure over cable several times at different hours.

### Is Speedtest free?

The basic test normally opens for free. Check the current terms on the service's page.

### What ping should I have?

There is no fixed number: for video calls a low, stable ping matters. Note your usual value and watch for sharp jumps.

### What if my upload is not enough?

Lower the stream or video quality, change the time, or switch to a business plan.

## Conclusion

Speedtest is a diagnostic tool, not a verdict. Cable, closed apps, several servers and different hours make the result reliable. Check upload and jitter first, compare them with official requirements and, if needed, go to the provider with numbers. To review your ads and lead handling together, ask Level Marketing for a free audit.

## More on this topic

- [Zoom for business: free 40-minute limit, plans and security](/en/blog/zoom-for-business/)
- [OBS Studio review: screen recording and live streams, settings](/en/blog/obs-studio-for-business/)
- [Live selling: selling via live streams on Instagram and TikTok](/en/blog/live-selling/)
