---
title: Audacity review: free audio editor, noise reduction settings
description: What Audacity is, where to download it safely, noise reduction settings for a Reels voice-over, an export table and a neutral comparison with Adobe Podcast and Descript.
date: 2026-12-13
slug: audacity-for-business
type: article
tags: audacity, audio editor, noise reduction, podcast, free software
key: audacity-biznes-uchun
rubric: video
---

Audacity is a free, open-source program for recording and editing audio. According to the official audacityteam.org site it is available for Windows, macOS and Linux and "will always be free". Businesses use it to clean a voice-over for Reels, cut a podcast and even out loudness.

## What Audacity is and who makes it

Audacity is an audio editor that has been around for many years. The official site credits Muse Group and contributors; the source code is open, so you can read it or build it yourself. The download page does not name the licence, so check the legal texts on the site for commercial-use terms.

Audacity is not a video editor. It handles sound only: it cuts, cleans and levels. You assemble the video elsewhere, prepare the audio here and take it back.

## Audacity download: where it is safe

Download the program only from the official audacityteam.org site. The download page (as of December 2026) lists version 4.0.2: x86_64 and ARM64 installers for Windows, universal, Apple Silicon and Intel builds for macOS, and AppImages for Linux. You can download through MuseHub or directly from the site.

Searches such as "audacity download", "audacity download for windows 10" or "audacity download free" can surface ads and fake sites. Rules:

- check that the address bar says audacityteam.org (do not trust addresses that differ by one letter);
- do not download "crack", "portable" or "free premium" installers: the program is already free;
- the file type should match: .exe or .msi on Windows, .dmg on macOS;
- scan the file with an antivirus before installing.

About "audacity online": the official site offers desktop versions only. Sites that present themselves as "Audacity online" are not official.

## Audacity in other languages

For people searching "audacity in Russian" or Uzbek: the official download page does not list interface languages, so check the language in Preferences after installing. What matters more: the interface language does not affect audio processing; Uzbek speech is edited exactly like Russian or English.

## Audacity and AI: what is confirmed

Audacity's core tools (noise reduction, compressor, normalisation) are not AI, just ordinary signal processing. The official blog has a June 2025 post about OpenVINO-based AI plugins: music separation, noise suppression, transcription and more. The headline says "now available" while the text says "coming" for macOS, so check the blog and MuseHub for the current status and do not promise anything.

If you need transcription or smarter cleaning, use an external service next to Audacity; such options are covered in the article on an [AI audio enhancer](/en/blog/ai-audio-enhancer/).

## 3 business uses

### 1. Cleaning a voice for Reels

A voice recorded on a phone often carries air-conditioner hum, street noise or room echo. In Audacity you remove the noise, export WAV and drop it into your edit ([CapCut](/en/blog/capcut-ai-for-business/) or [DaVinci Resolve](/en/blog/davinci-resolve-for-business/)).

### 2. Cutting a podcast

Open the interview, select what is not needed and delete it, shorten pauses. For a long recording, [Descript](/en/blog/descript-for-business/) with text-based editing may be handier; Audacity is free and works offline. Ideas for getting clips from a podcast: [AI for podcasts](/en/blog/ai-for-podcasts/).

### 3. Levelling loudness

If voices in one video sound at different volumes, viewers either turn down the sound or leave. Normalisation brings all pieces to one level. A commonly cited target for speech is around −16 LUFS; it is a practical guideline, not a hard platform requirement, so check the recommendation of the platform you publish to.

## Noise reduction in Audacity: step by step

According to the official manual (manual.audacityteam.org) the order is:

1. Select a stretch with only noise: at least 2048 samples (about 0.05 seconds at 44,100 Hz); longer is better. So it helps to leave 3–5 seconds of silence at the start of a recording.
2. Open Effect > Noise Reduction and click **Get Noise Profile**. The profile is not saved when you close the program.
3. Select the whole recording.
4. Open Effect > Noise Reduction again and set the values; check with Preview.
5. Choose **Reduce** and click OK.

What the settings mean (from the manual):

| Setting | Default | What it does | Rule |
|---|---|---|---|
| Noise reduction (dB) | 6 | how much the noise is turned down | the lowest acceptable value; higher damages the voice |
| Sensitivity | 6.00 (scale 0–24) | how much of the sound counts as noise | higher removes more, but may remove wanted sound |
| Frequency smoothing (bands) | 6 | spreads the reduction to neighbouring frequencies | if "tinkly" artefacts remain, try 1 to 6 |

A practical route: defaults first, then raise dB in steps of 3–4, listening each time. If the voice sounds "underwater", you overdid it.

## Export settings

Audacity saves audio as WAV, MP3, FLAC and other formats. An uncompressed format is handy for returning to a video edit.

| Goal | Format | Note |
|---|---|---|
| Return to the video edit | WAV 16-bit, 44.1 or 48 kHz | same rate as the video is best; uncompressed |
| Send via Telegram/WhatsApp | MP3 (128–192 kbit/s, illustrative advice) | small size |
| Podcast archive | FLAC or WAV | no quality loss |
| Long-term storage | WAV | easier to edit later |

Note: re-saving MP3 repeatedly lowers quality, so keep the original as WAV or an Audacity project.

## Audacity, Adobe Podcast, Descript and DaVinci Fairlight

A comparison by criteria, not a ranking:

| Criterion | Audacity | Adobe Podcast | Descript | DaVinci Fairlight |
|---|---|---|---|---|
| Type | Audio editor (installed) | Browser audio service | Text-based editing | Audio page of a video editor |
| Price | Free (official site) | Check the official page | Check the official page | Inside Resolve |
| Way of working | Manual, full control | Fast, few settings | Via text | Together with video |
| Pick it when | Free, offline, fine control | Quick cleanup | Editing a conversation | Audio and video in one place |

Prices and limits change fast; open each service's official page.

## From Level Marketing's experience: sound decides whether a video is watched

Level Marketing is a Tashkent agency with 25+ specialists (targeting, SMM, video, analytics); 30+ brands trust us and we have run more than 200 projects. We work with video daily, and sound needs its own attention.

We transcribed about 3,000 of our own ad videos and compared hook rate, hold rate and cost per lead; our rules on hooks and video length come from that analysis. A practical takeaway applies to Audacity too: noise or an empty pause in the first 3 seconds loses the viewer, so start cleaning at the beginning of the track.

Another rule: poor sound lowers trust, because people hear the service before they judge the picture. Before spending ad budget on a video, test a 15-second sample against the list above; it costs nothing. A second tip: record the sound properly on set and far fewer fixes are needed later. Microphone close to the mouth, a closed room, 5 seconds of silence at the start of the recording (exactly what the noise profile needs).

We produce Reels in 48 hours and answer a new lead within 30 minutes, because speed decides in sales. For public video results see the [iTOPS case](/en/blog/case-itops/): 6 million organic views in 3 months, and the [AutoRobot case](/en/blog/case-autorobot/) on the organic growth of a car detailing studio.

If your videos are watched but leads do not come, we will find where the result leaks: [request a free audit](/en/request/).

## Limits and privacy

Audacity runs on your computer, so recordings are not uploaded to a cloud (unlike online services). But it does not edit video and does not promise "studio sound in one click". Cleaning does not always rescue a very noisy recording either: improving the source recording is the cheapest route.

If you install AI plugins they download extra models; on corporate computers ask your IT person before installing.

## Illustrative example: audio for a 90-second Reels

Illustrative example (numbers for demonstration): a 90-second recording with 4 seconds of silence at the start. Steps: select the 4 seconds and take the profile; select everything; Reduce at 6 dB; listen; if noise remains, raise to 9 dB; then Loudness Normalization; export WAV 48 kHz. About 5–7 minutes in total.

If you publish 20 such videos a month, that is roughly 2 hours. To save time, write the steps (profile, 6 dB, normalisation, export) on one sheet and repeat them in the same order.

## Questions and answers

### Is Audacity free for commercial use?

The official site calls the program free and open source. The licence name is not shown on the download page, so read the terms in the site's legal texts.

### Where do I download Audacity?

Only from audacityteam.org (or through the official MuseHub). Beware of "crack" files on third-party sites.

### Does Audacity work on a phone?

The official site lists only Windows, macOS and Linux versions. No official phone version appears on the page.

### Does Audacity turn speech into text in Uzbek?

Not confirmed. The blog post on AI plugins mentions transcription, but no language list was found in the material read. Use a separate transcription service and check the result.

## Conclusion

Audacity is a dependable way to clean and cut audio at no cost. Download it from the official site, leave silence at the start of recordings, tune noise reduction from 6 dB and return the sound to the edit as WAV. If you need help turning video into sales, ask Level Marketing for a free audit.

## More on this topic

- [AI audio enhancer: remove noise, echo and level a voice](/en/blog/ai-audio-enhancer/)
- [Descript review: edit video by editing text, prices, limits](/en/blog/descript-for-business/)
- [AI for podcasts: from topic to clips, 1 episode = 12 pieces](/en/blog/ai-for-podcasts/)
