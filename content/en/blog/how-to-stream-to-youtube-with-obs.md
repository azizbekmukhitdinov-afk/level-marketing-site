---
title: How to stream to YouTube with OBS: settings step by step
description: How to stream to YouTube with OBS: get a stream key, pick bitrate from the table, set audio and codec, build scenes and test before going live.
date: 2026-12-27
slug: how-to-stream-to-youtube-with-obs
type: article
tags: obs, youtube, live streaming, settings
key: obs-orqali-youtubega-jonli-efir-uzatish-sozlamalari
rubric: video
cohort: biz3
---

How to stream to YouTube with OBS: enable live streaming and copy your stream key in YouTube, choose the YouTube service in OBS and paste the key, set a bitrate that fits your upload speed and a 2-second keyframe interval. Run a private test before the public broadcast.

## What you need first

A computer, a steady connection, a microphone and a verified YouTube channel. According to YouTube Help, enabling live streaming for the first time can take up to 24 hours, the channel must have no live restrictions in the past 90 days and streamers must be at least 16 ([Get started](https://support.google.com/youtube/answer/2474026), December 2026). OBS Studio is free and open source; see [OBS Studio review: screen recording and live streams, settings](/en/blog/obs-studio-for-business/).

## Get the key and connect OBS

Following the [encoder streaming guide](https://support.google.com/youtube/answer/2907883):

1. In YouTube Studio click Create, then Go live.
2. Open the Stream tab and set a title and visibility.
3. Copy the stream key.
4. In OBS open Settings, then Stream, choose YouTube and paste the key.
5. Press Start Streaming in OBS, wait for the preview in YouTube and click Go live.

Treat the key like a password. Keep it out of screen recordings and chats, and create a new one if you suspect a leak.

## Bitrate and quality

Quality depends on upload speed. From [YouTube's table](https://support.google.com/youtube/answer/2853702) for H.264:

| Resolution and frame rate | Minimum | Recommended |
|---|---|---|
| 1080p, 60 fps | 6 Mbps | 17 Mbps |
| 1080p, 30 fps | 5 Mbps | 14 Mbps |
| 720p, 60 fps | 3 Mbps | 8 Mbps |
| 720p, 30 fps | 3 Mbps | 8 Mbps |

Set the bitrate well under your measured upload speed to leave headroom. Use CBR and a keyframe interval of 2 seconds (no more than 4). Video codec is H.264, H.265 or AV1; audio is AAC or MP3 at 128 Kbps for stereo. These go in the Output settings (advanced mode), while resolution and frame rate are under Video. Section names may differ slightly between OBS versions.

## From Level Marketing's experience: a stream should lead somewhere

Level Marketing has worked in Tashkent for three years, with more than 25 specialists and over 200 projects. Our work runs in six steps: brief, strategy, content, launch, optimisation and report. Planning a broadcast the same way keeps the setup time from being wasted.

Our advice: before touching OBS, write down why you are streaming. For example, a 30-minute lesson ending with a request form. That tells you which address and text to show on screen. We work to a rule of replying to a lead within 30 minutes, so message the people who asked questions soon after you finish. To link streams with advertising, [request a free audit](/en/request/). Selling live is covered in [Live selling: selling via live streams on Instagram and TikTok](/en/blog/live-selling/).

## Scenes and sources

Use the "+" in the Sources dock to add a camera (Video Capture Device), screen capture, image and text. The official [quick start guide](https://obsproject.com/kb/quick-start-guide) suggests running the Auto-Configuration Wizard (Tools menu) first, which picks settings for your computer and network. Check that the audio meters move; if not, choose the device under Settings, then Audio. Make at least two scenes: host alone, and screen plus host. Illustrative case: in a learning centre lesson the first scene shows the teacher and the second a slide with a small camera window.

## Common problems

| Symptom | Likely cause | Fix |
|---|---|---|
| Picture breaks up | Bitrate too high | Lower it, use 720p |
| No sound | Wrong microphone | Pick the device under Audio |
| Black screen | Source lacks permission | Re-add it, check system permissions |
| Computer lags | Heavy load | Lower frame rate and resolution |

## Testing and afterwards

First run ten minutes in private mode and watch the recording. After the event check the file and note timestamps for clips. Only the responsible person should keep the stream key.

## How much data a stream uses

Use the formula bitrate (Mbps) × seconds ÷ 8 = megabytes. If you stream over mobile data, this stops the plan running out midway.

| Bitrate | 30 minutes | 1 hour |
|---|---|---|
| 3 Mbps | about 0.7 GB | about 1.4 GB |
| 8 Mbps | about 1.8 GB | about 3.6 GB |
| 14 Mbps | about 3.2 GB | about 6.3 GB |

Allow a little extra for audio and overhead. Example: 8 Mbps × 3600 seconds ÷ 8 = 3600 MB, roughly 3.6 GB. With 5 GB left, an hour at 720p fits, but remember that the test run uses data too.

## Stream-day routine

1. An hour before, restart the computer and close unused programs.
2. Pause cloud uploads and updates, which eat upload speed.
3. Switch through every OBS scene once.
4. Check that the microphone meter moves.
5. Verify title, thumbnail and visibility in YouTube.
6. Go live and listen for a minute on a second device.

Keep a separate screen or phone for comments, or questions will sit hidden behind the OBS window.

## Questions and answers

### Can I stream without a key

Some OBS versions offer account connection, but the key works everywhere. Follow what the official instructions show.

### Which quality should I choose

On an unsteady network start with 720p at 30 fps and raise it after testing.

### Is there OBS for phones

OBS Studio is desktop software. From a phone you stream in the YouTube app, which requires at least 50 subscribers.

### Can I reduce delay

YouTube offers latency settings. Low latency speeds up replies to comments but needs a better connection.

## Conclusion

Protect the key, match bitrate to speed and always test. To see whether streams bring customers, [ask for a free audit](/en/request/).

## More on this topic

- [OBS Studio review: screen recording and live streams, settings](/en/blog/obs-studio-for-business/)
- [Live stream preparation checklist before going live](/en/blog/live-stream-preparation-checklist-before-going-live/)
- [What is Restream: one live stream to YouTube, Facebook, Telegram](/en/blog/restream-for-business/)
