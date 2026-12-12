---
title: HandBrake explained: compress video for web, RF settings, MOV
description: What HandBrake is, where to download it safely, which RF to pick, how to turn MOV into MP4 and shrink a phone video for a site. As of December 2026.
date: 2026-12-13
slug: handbrake-for-business
type: article
tags: handbrake, video compression, mp4, website video, editing
key: handbrake-biznes-uchun
rubric: video
---

HandBrake is a free, open-source video transcoder: it converts video between formats and shrinks file size. It runs on Windows, Mac and Linux, and its official site is handbrake.fr. It is the tool for the moment when a 2 GB phone clip has to become a 40–100 MB MP4 for a website, Telegram or a client approval.

## What HandBrake is and who makes it

The official page describes HandBrake as an open-source tool built by volunteers that converts video from nearly any format to modern, widely supported codecs. As of December 2026 the site shows version 1.11.2 for Windows, Mac and Linux ([handbrake.fr](https://handbrake.fr/)).

One key difference: HandBrake is not an editor. It has no timeline, captions or music. It takes a finished video, changes its container and compresses it. You edit in CapCut or another editor and, if needed, pass the export through HandBrake. On editors: [CapCut AI: captions and AI video for business, Dec 2026](/en/blog/capcut-ai-for-business/) and [DaVinci Resolve explained: free vs Studio, Reels and colour](/en/blog/davinci-resolve-for-business/).

HandBrake has no AI features: the official page lists no artificial-intelligence tools. For captions, descriptions or scripts, an external assistant such as ChatGPT, Claude or Gemini is used separately.

## Where to download HandBrake safely

Only from the official site. The HandBrake documentation states that handbrake.fr is the only official download source, so installers from other sites are not official ([download and install](https://handbrake.fr/docs/en/latest/get-handbrake/download-and-install.html)). The program is free, so a page asking for payment is a warning sign. The official page does not mention interface languages, so check the interface after installing.

Steps:

1. Open handbrake.fr and download the build for your system.
2. Compare the file's SHA256 checksum with the one published on the site: `shasum -a 256` on Mac, `certutil -hashfile file SHA256` on Windows.
3. Windows needs the Microsoft .NET Desktop Runtime; the official docs link to the right version.
4. On Mac, open the disk image and drag the app into Applications.

A search for "HandBrake online" returns third-party sites unrelated to the project. Before uploading a client's video to an unknown online compressor, remember that the file goes to someone else's server.

## HandBrake settings: preset, RF, size and fps

Only four things are worth changing.

**Preset.** The list of ready settings on the left. "Fast 1080p30" covers most jobs. For a website background video, "Fast 720p30" works.

**RF (Constant Quality).** This is the quality slider, and the logic is reversed: a lower RF number means higher quality and a bigger file. For x264 and x265 the HandBrake documentation recommends roughly these values ([quality guide](https://handbrake.fr/docs/en/latest/workflow/adjust-quality.html)):

| Resolution | Recommended RF |
|---|---|
| 480p | 18–22 |
| 720p | 19–23 |
| 1080p | 20–24 |
| 4K (2160p) | 22–28 |

Practical rule: for 1080p start at RF 22, compress a 20-second sample, watch it on screen and raise to 24 if it still looks fine.

**Dimensions.** A website rarely needs anything above 1080p. Scaling 4K down to 1080p cuts the file several times over.

**Frame rate (fps).** Keep "Same as source". Stretching 30 fps to 60 does not improve quality, it only inflates the file.

## Worked example: shrinking a 4K phone clip for a website

The numbers below are an illustrative example; your file will differ.

Suppose a phone records 4K at 30 fps for 90 seconds and the file is 700 MB. You want it as a homepage background.

| Option | Settings | Approximate size |
|---|---|---|
| Original | 4K, 30 fps | 700 MB |
| For Telegram or a client | 1080p, RF 24 | ~60 MB |
| Website background | 720p, RF 26, no audio | ~12 MB |

Estimation formula: size ≈ bitrate × duration / 8. At an average bitrate of 5 Mbit/s, 5 × 90 / 8 ≈ 56 MB. At 1 Mbit/s it is about 11 MB. That is why website backgrounds drop the audio, use 720p and a higher RF: the file becomes dozens of times smaller.

Why it matters: a heavy homepage loses the visitor who came from an ad. More: [Website speed: how a slow page wastes your ad leads](/en/blog/website-speed/).

## 3 business uses in Tashkent

**1. Shrink a website background video.** Open Source → choose the file → preset "Fast 720p30" → on the Audio tab remove the track → Summary format MP4 → set a name → Start Encode. A background clip is sensible at 5–15 seconds and around 10 MB.

**2. Convert MOV to MP4.** MOV from an iPhone or camera does not open everywhere: older computers, CRMs, some sites. Choose MP4 and H.264 (x264) and it opens almost anywhere. The video is re-encoded, so quality shifts slightly: use RF 20–22.

**3. Batch queue.** Add several files with "Add to Queue" and press "Start Queue". Overnight the computer compresses 20 client videos, and with one preset the results are consistent.

## Should you compress before uploading to Instagram or YouTube

Usually not. Platforms re-encode every upload anyway. Compress hard in advance and you get double compression and a muddy picture. YouTube's help page gives recommended upload settings: MP4, H.264, moov atom at the front, about 8 Mbps for 1080p SDR at 24–30 fps and 12 Mbps at 48–60 fps ([YouTube: recommended upload encoding settings](https://support.google.com/youtube/answer/1722171)). For Reels, check the current requirements in Instagram's Help Center, since they change.

Rule: the file you upload to a platform should be good quality but not enormous (1080 × 1920, H.264, MP4). HandBrake is mainly for files that live off-platform: website, Telegram, email, client approval. Reels ideas: [Instagram Reels templates: trend templates or your own](/en/blog/instagram-reels-templates/).

## HandBrake vs editor export vs online compressors

| Criterion | HandBrake | Editor export (e.g. CapCut) | Online compressors |
|---|---|---|---|
| Price | Free, open source | Depends on the app | Usually free, with limits |
| Where the file goes | Stays on your computer | Computer or phone | Uploaded to a third-party server |
| Setting precision | RF, size, fps, queue | Simple options | Usually one slider |
| Editing | No | Yes | No |
| Large files | No problem | Depends on the app | Size limit |

For an unapproved client ad or a documentary video, a tool that runs on your own computer is better for confidentiality.

## From Level Marketing's experience: video size and results

Level Marketing is a marketing agency in Tashkent, three years in business. Our team has 25+ specialists (targeting, SMM, video, analytics), and we have managed more than $600,000 of ad budgets in Meta accounts.

Two facts matter to us when we work with video. First, we transcribed about 3,000 of our own ad videos and compared hook rate, hold rate and lead cost; our rules on how a video starts and how long it should run come from that. The practical takeaway: compression controls file size, not the effect of a video. A beautiful clip that says nothing in its first 8 seconds will not sell, even after HandBrake.

Second, we produce Reels in 48 hours and reply to a lead within 30 minutes. If a site or landing page loads slowly, that speed is wasted: a person coming from an ad does not wait and closes the tab. So the weight of videos on a page is worth compressing and testing.

Average lead cost across our ad accounts (Meta lead-form ads) depends on the niche:

| Niche | Average CPL |
|---|---|
| Electronics and tools stores | $0.39 |
| Clinics and medicine | $0.49 |
| Education | $1.59 |
| B2B and production | $1.89 |

These are ad numbers, not sales. An example of work with video content: [iTOPS case: 6 million organic views in 3 months](/en/blog/case-itops/). We can review your ad videos and site speed in a free audit: [request a free audit](/en/request/).

## Common HandBrake mistakes

- **One RF for everything.** The recommended range is 22–28 for 4K and 18–22 for 480p, so a single number does not suit every resolution.
- **Compressing a compressed file.** Quality drops each time. Keep the original and start from it.
- **Not checking audio.** On the Audio tab confirm the right tracks are selected, otherwise the clip can come out silent.
- **Variable frame rate from phones.** If a phone clip has variable fps, audio and picture can drift. Choosing "Constant framerate" at the source fps prevents that.
- **An unofficial site.** Before downloading, make sure the address is handbrake.fr.

## Questions and answers

### Is HandBrake free?

Yes, the official page presents it as free, open-source software. For licence details see the project's GitHub page.

### How do I convert MOV to MP4 in HandBrake?

Open the file, choose MP4 on the Summary tab, select H.264 (x264) on the Video tab with RF 20–22, set a file name and press Start Encode.

### Is there a HandBrake for Mac?

Yes. The Mac disk image is on handbrake.fr; drag the app into Applications to install. System requirements are on the official System requirements page.

### Do I need to compress before uploading to Instagram?

As a rule, no: the platform re-encodes it. If the file is very large, bring it down to a 1080 × 1920 MP4 and check Instagram's current requirements.

## Conclusion

HandBrake is a simple, free tool that runs on your own computer and turns a heavy clip into a 10–60 MB file for a website, Telegram or a client. Do not over-compress what you upload to social platforms, and look for a video's strength in its first seconds, not its size. If you want ad videos and site speed reviewed together, Level Marketing offers a free audit.

## More on this topic

- [CapCut AI: captions and AI video for business, Dec 2026](/en/blog/capcut-ai-for-business/)
- [DaVinci Resolve explained: free vs Studio, Reels and colour](/en/blog/davinci-resolve-for-business/)
- [Website speed: how a slow page wastes your ad leads](/en/blog/website-speed/)
