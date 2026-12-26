---
title: What is bitrate: video quality, file size and export
description: What is bitrate: how to read Mbps, a file size formula, CBR vs VBR, a table of YouTube upload recommendations and practical export rules.
date: 2026-12-26
slug: what-is-bitrate
type: article
tags: bitrate, video, export, editing, YouTube
key: bitreyt-nima
rubric: video
cohort: biz2
---

Bitrate is the amount of data used for each second of video, usually measured in megabits per second (Mbps). A higher bitrate keeps more detail and makes a heavier file. When it is too low, blocks and blur appear in busy scenes. It is the main trade-off between picture quality and file size.

## Bitrate, resolution and frame rate

These are three different things. Resolution is the number of pixels (1080p), frame rate is frames per second, and bitrate is the data spent on recording them. A 1080p clip with a low bitrate can look worse than 720p. If the frame rate doubles, bitrate has to rise too for the same quality.

Audio bitrate is listed separately, usually in kbps.

## Types of bitrate: CBR and VBR

| Type | How it works | When it fits |
|---|---|---|
| CBR (constant) | the same amount every second | live streaming |
| VBR (variable) | more for complex scenes, less for simple ones | exporting a finished video |

VBR usually takes a target and a maximum value. A person talking against a wall needs little data; leaves in the wind or sport need a lot.

## Recommended bitrate for YouTube

YouTube's [official help page](https://support.google.com/youtube/answer/1722171) gives these targets for SDR uploads (as of December 2026) and notes that no bitrate limit is required.

| Quality | 24–30 fps | 48–60 fps |
|---|---|---|
| 2160p (4K) | 35–45 Mbps | 53–68 Mbps |
| 1440p | 16 Mbps | 24 Mbps |
| 1080p | 8 Mbps | 12 Mbps |
| 720p | 5 Mbps | 7.5 Mbps |

Other platforms recompress uploads in their own way, so check their help centres.

## File size formula

Size (MB) ≈ (video bitrate + audio bitrate, Mbps) × duration (seconds) ÷ 8. Illustrative example: a 60-second 1080p clip at 30 fps with 8 Mbps video and 0.384 Mbps audio. (8 + 0.384) × 60 ÷ 8 ≈ 62.9 MB. The same clip at 16 Mbps is about 123 MB, almost twice as large, while the visible difference may be small.

| Duration | 5 Mbps | 8 Mbps | 12 Mbps |
|---|---|---|---|
| 30 seconds | ≈ 19 MB | ≈ 30 MB | ≈ 45 MB |
| 1 minute | ≈ 38 MB | ≈ 60 MB | ≈ 90 MB |
| 10 minutes | ≈ 375 MB | ≈ 600 MB | ≈ 900 MB |

The table covers video only; audio adds a little.

## Practical export rules

1. A value far above the source will not bring quality back.
2. Keep the frame rate you filmed in.
3. H.264 is widely supported and is the codec YouTube names.
4. Messengers may compress a file sent as video; send it as a document if you need the original.
5. Watch the export on a phone.

For the tools, see [video editing apps](/en/blog/video-editing-apps/) and [DaVinci Resolve](/en/blog/davinci-resolve-for-business/).

## From Level Marketing's experience: the first second beats file weight

Level Marketing is a three-year-old marketing agency in Tashkent, trusted by more than 30 brands, with over 25 specialists. We transcribed about 3,000 of our own ad videos and compared hook rate, hold rate and lead cost. Our advice from that work: set the technical values once and move your attention to the content.

In practice the team keeps one export preset, for example "Reels 1080×1920, H.264, VBR", and every editor uses it. Review time then goes to the opening, the offer and the call to action instead of quality arguments. When Reels are produced in 48 hours, a preset cuts errors and repeat exports. Update the preset together as a team if anything needs to change.

A [free audit](/en/request/) can show where your videos and ads are losing people.

## Finding the cause of poor quality

The bitrate is not always to blame.

| Symptom | Likely cause | What to do |
|---|---|---|
| Blocks during movement | low bitrate | raise it |
| Whole frame soft | low resolution or focus | check the source |
| Grain in the dark | not enough light | add light |
| Stutter | wrong frame rate | restore the original |
| Worse after upload | platform recompression | wait for processing |

## Example: a course lesson and an ad

Illustrative example. A learning centre has a 20-minute recorded lesson and a 30-second ad. The lesson shows a teacher and slides with little movement, while the ad changes shots quickly. The lesson at 5 Mbps is about 750 MB; at 16 Mbps it would be about 2.4 GB and hard to download on mobile data. The ad at 8–10 Mbps is about 30–38 MB. Export one fragment both ways and compare on a phone.

## What to ask your editor for

Ask for a high-quality master, ready platform versions, a copy without subtitles and the project archive. With a master saved, you never need to recompress compressed video, and each recompression loses a little quality. Also plan storage: thirty one-minute 1080p clips a month at 8 Mbps take about 1.8 GB, and raw footage can take several times more.

## Questions and answers

### What is a good bitrate?

It depends on the platform and format. For 1080p at 30 fps YouTube points to 8 Mbps.

### Does a higher bitrate improve a video?

Only if the source holds the detail. A badly filmed shot stays bad in a large file.

### What is the difference between Mbps and MB/s?

The first is megabits, the second megabytes. One byte is eight bits.

### How do I shrink a file?

Lower the bitrate or resolution and cut what you do not need.

## Bottom line

Bitrate balances quality against size. Follow the platform guidance, estimate the size with the formula and check the result on a phone.

## More on this topic

- [Video editing apps: for phone and computer](/en/blog/video-editing-apps/)
- [DaVinci Resolve explained: free vs Studio, Reels and colour](/en/blog/davinci-resolve-for-business/)
- [How to edit video on a phone: 7 steps for Reels](/en/blog/how-to-edit-video-on-a-phone/)
