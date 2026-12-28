---
title: OBS Studio review: screen recording and live streams, settings
description: What OBS Studio is, where to download it safely, how to build a scene, a recording table with file-size maths, black screen fixes and a comparison with StreamYard and Loom.
date: 2026-12-13
slug: obs-studio-for-business
type: article
tags: obs studio, screen recording, live streaming, training video, free software
key: obs-studio-biznes-uchun
rubric: video
---

OBS Studio is free, open-source software for video recording and live streaming. According to the official obsproject.com site it is available for Windows, macOS and Linux. Businesses use it for staff training screen recordings, product demos and YouTube live streams.

## What OBS Studio is and who builds it

The official site describes the program as free and open-source software for video recording and live streaming, created and maintained by Lain with its contributors. The page does not name the licence; if you need commercial-use terms, read the legal texts on the site.

The idea of OBS: you build a scene and add sources to it: a screen, a window, a webcam, a microphone, a logo. Then you start a recording or a stream. It is not a video editor: cutting and subtitles need a separate program.

## OBS Studio download: official site only

As of December 2026 the official site shows version 33.0.3 (released 29 October). For Windows it lists Windows 10 and 11, for macOS version 13.0 or later with separate Intel and Apple Silicon downloads. Linux is listed too.

Answers to common searches:

- **obs studio for mac** — yes, there is an official build for macOS 13.0 and later.
- **obs studio windows 7** — the official site lists only Windows 10 and 11; do not hunt for the program on dubious sites for older systems.
- **obs studio for android** — the official site shows no Android version (only Windows, macOS, Linux). Apps called "OBS for Android" are not the official project.
- Searches such as "obs studio download free" often surface ads and fake sites: make sure the address bar says obsproject.com and do not download "crack" files or unknown installers.

The official page carries no warning about fake sites, so caution is on you: scan the file with an antivirus before installing.

## How to build a scene in OBS Studio: step by step

According to the official quick-start guide OBS opens with a blank scene. Sources are added with the "+" button in the Sources panel at the bottom.

1. **Create a scene.** For example, call it "Training".
2. **Add the screen.** Display Capture or Window Capture on Windows and Linux, macOS Screen Capture on macOS. If you need one program, recording a window is safer (personal notifications stay out of frame).
3. **Webcam.** Add a Video Capture Device source and shrink it into a corner.
4. **Sound.** OBS captures desktop audio and the microphone by default. Watch the Audio Mixer meters: if they do not move, pick the device in Settings > Audio.
5. **Settings.** Check the recording parameters in Settings > Output. If you do not know what to choose, the Auto-Configuration Wizard (Tools menu) sets things up for your goal and hardware.
6. **Test.** The official guide advises a test recording of a few minutes before the real one.

## OBS recording settings: a table and file-size maths

The official material does not give one set of numbers for every device, only specific cases. For example, for the Apple VT H.264 encoder on Intel Macs the page lists these bitrates:

| Resolution | FPS | Bitrate (Kb/s) |
|---|---|---|
| 1280x720 | 30 | 3000 |
| 1280x720 | 60 | 6000 |
| 1920x1080 | 30 | 8000 |
| 1920x1080 | 60 | 16000 |

For other devices the official page gives no general numbers: use the Auto-Configuration Wizard or the OBS help portal. On encoders, the official guide says: NVENC on NVIDIA cards, AMF on AMD, QSV on Intel; if you have an NVIDIA or AMD card, choose its hardware encoder instead of Intel QSV. Apple Silicon Macs support recording to H.264, HEVC and Apple ProRes.

On format: OBS's "Standard Recording Output Guide" recommends MKV because a recording that is not stopped cleanly does not corrupt the whole file. Afterwards use File > Remux Recordings to get an MP4.

**File-size maths** (illustrative example): 1080p/30 at 8000 Kb/s is about 1 MB/s, roughly 60 MB a minute. A 20-minute training video is about 1.2 GB (not counting audio). Audio adds a little. Keep at least 12 GB free for 10 such videos.

## 3 business uses

### 1. Screen recording for staff (training)

Show work in the CRM or a report in a 5-minute video. Rule: one video, one task. Outline: what we do, the steps, the result. Keep the webcam small in a corner: a face builds trust but must not cover the screen. For internal videos, make sure client data stays out of frame.

### 2. Product demo with a webcam

For someone selling software or a service: screen on the left, you at the bottom right. Show three things: the problem, the solution, the result. Show the request link at the end. Edit short clips in [DaVinci Resolve](/en/blog/davinci-resolve-for-business/) or a phone editor.

### 3. Live stream to YouTube

In Settings > Stream choose the service and enter the stream key. Never share the key or show it on screen. On selling during streams see [live selling](/en/blog/live-selling/); on running a channel, [YouTube for business](/en/blog/youtube-for-business/). If you want something simpler in the browser, look at [StreamYard](/en/blog/streamyard-for-business/).

## OBS black screen and lag: what to do

Common problems and simple checks:

| Problem | Typical cause | What to do |
|---|---|---|
| Black screen (Windows) | Laptop with two graphics cards, wrong source | Run OBS on the right graphics card; try Window Capture or Game Capture instead of Display Capture |
| Black screen (macOS) | Screen recording permission missing | In System Settings > Privacy & Security allow OBS to record the screen and restart it |
| Lag, dropped frames | High resolution, weak processor | Drop from 1080p to 720p, enable a hardware encoder, use 30 FPS |
| No sound | Wrong device selected | Pick the device in Settings > Audio, check the Audio Mixer |
| File will not open | MP4 stopped incorrectly | Record to MKV, then Remux |

These are common causes; for your case read the guides in the OBS knowledge base (obsproject.com/kb).

## OBS Studio, StreamYard, Loom and built-in recording

A neutral comparison by criteria:

| Criterion | OBS Studio | StreamYard | Loom | Built-in screen recording |
|---|---|---|---|---|
| Where it runs | Installed on the computer | Browser | Browser/app | Inside the system |
| Price | Free (official site) | Check the official page | Check the official page | Free |
| Setup | More complex, full control | Simple | Very simple | Simplest |
| Pick it when | Scenes, fine control | Live streaming | Quick video message | One-off recording |

For quick video messages see the article on [Loom AI](/en/blog/loom-ai-for-business/).

## From Level Marketing's experience: tying training and demo video to sales

Level Marketing is a marketing agency in Tashkent: 25+ specialists (targeting, SMM, video, analytics), 30+ brands, more than 200 projects and over $700,000 of ad budgets in Meta accounts. Video more often starts with a script than with a program.

We transcribed about 3,000 of our own ad videos and compared hook rate, hold rate and cost per lead; our rules on hooks and video length come from that work. A practical takeaway for screen recording: in a demo clip show the result in the first 3 seconds, not a tour of the interface.

A long training video cannot be advertised, but a short fragment of it can be used for sales. Next to an ad you need a lead form: a video without one collects views but brings no enquiries.

We produce Reels in 48 hours and answer a new lead within 30 minutes. Answer enquiries after a live stream just as fast.

For B2B demos see the [TEH case](/en/blog/case-teh-power-tools/): a power tools wholesaler going online; across our ad accounts the average B2B lead costs about $1.89. For electronics stores that figure is $0.39.

Want your video to bring leads? [Request a free audit](/en/request/).

## Limits and privacy

OBS runs on your computer and recordings stay on your disk. The risk is elsewhere: a password, a client's phone number or private messages can end up on screen. Turn off notifications (Do Not Disturb) before recording and capture only the window you need. On a live stream never show the stream key.

Limits: the OBS interface can look complex to a beginner; a weak computer struggles with a quality stream; there are no editing tools.

## Illustrative example: a 15-minute CRM lesson

Illustrative example (numbers for demonstration): a 15-minute video teaching managers to work in the CRM. Scene: screen plus a small camera. 1080p/30. Bitrate 8000 Kb/s is about 60 MB a minute, about 0.9 GB in total. Record to MKV, then Remux to MP4. If the size is too big to send in Telegram, shorten the video or drop to 720p.

Result: 10 new managers watch the same lesson and the head does not repeat himself. If the lesson has to be re-shot several times a month (the interface changes), split it into short 3–5 minute parts.

## Questions and answers

### Is OBS Studio free?

Yes, the official site calls it free and open source. Download only from obsproject.com.

### Does OBS Studio work on Android?

The official site lists only Windows, macOS and Linux. There is no official Android version.

### Which format is best for OBS recordings?

The official guide recommends MKV: if recording stops suddenly the file is not corrupted; then Remux to MP4.

### What if OBS shows a black screen?

Try Window Capture or Game Capture, pick the right graphics card on a laptop, and on macOS grant screen recording permission.

## Conclusion

OBS Studio is a free and powerful tool that needs setting up. Download it from the official site, build one scene, make a 3-minute test recording and record to MKV. If you need to tie video to sales, ask Level Marketing for a free audit.

## More on this topic

- [Live selling: selling via live streams on Instagram and TikTok](/en/blog/live-selling/)
- [YouTube for business: channel, Shorts and long videos](/en/blog/youtube-for-business/)
- [DaVinci Resolve explained: free vs Studio, Reels and colour](/en/blog/davinci-resolve-for-business/)
