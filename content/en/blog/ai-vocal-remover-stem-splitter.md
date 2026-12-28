---
title: AI vocal remover: separate voice and music, make a minus track
description: Separating voice and music with AI: minus tracks, karaoke and cleaning interview audio of background music. 8 steps, artefacts, copyright limits and a worked example.
date: 2026-12-12
slug: ai-vocal-remover-stem-splitter
type: article
tags: vocal remover, karaoke, stems, minus track, AI audio
key: musiqadan-ovozni-ajratish-neyroset
rubric: video
---

An AI vocal remover splits one file into layers (stems): vocals, drums, bass and the other instruments. The result is a «minus track» (music without the voice) or an a cappella (voice only). Quality depends on the source file, separation is never perfect, and a minus track of someone else's song is still that song as far as rights go.

## AI to separate music into tracks: how it works

The model looks at a «picture» of the file's frequencies and splits it by what it has learned to call a voice, a drum or a guitar. This is not mathematical subtraction but an estimate, so small defects appear. Tool types as of December 2026:

| Tool type | What it gives | When it is handy | Limit |
|---|---|---|---|
| Online splitter in a browser | 2 or 4 stems | fast, no install | file size and plan limits; the file goes to a server |
| Desktop program | stems, often better quality | confidential files, many files | needs computer power |
| «Separate voice» in a video editor | voice and background | right during the edit | usually simpler quality |
| Voice enhancer | speech only, background removed | interviews and podcasts | does not give the music back |

Products and their terms change every month. Before choosing, open the official site, check the current plan and file limit, and test the result on Uzbek speech. On speech cleaning separately: [AI audio enhancer](/en/blog/ai-audio-enhancer/).

## AI for a minus track: 8 steps and settings

Settings decide here, not prompts. Go in order.

1. **Get the source in the best quality.** WAV or a high-bitrate file; a voice note forwarded from Telegram or a 64 kbit/s file will amplify defects.
2. **Choose the number of stems.** 2 stems (vocals + the rest) suffice for a minus track and an a cappella; 4 stems (vocals, drums, bass, other) are for editing.
3. **Mono or stereo.** An interview from one microphone can be mono; keep music in stereo.
4. **Export as WAV.** Convert to MP3 as the very last step; repeated compression lowers quality.
5. **Listen on headphones.** A phone speaker hides defects; headphones reveal them.
6. **Soften the voice.** If a «floating» artefact is audible, add a low-cut filter on the vocal stem (cut below 80–100 Hz).
7. **Compare two versions.** Run the file through two tools and take the better one; quality varies from file to file.
8. **Keep the original.** Never overwrite the source with the processed file.

Use a chat assistant only for side jobs. For example: «Here are the lyrics; split them into 4-line blocks for karaoke» (timing is still set by ear). On prompts: [how to write prompts](/en/blog/how-to-write-prompts/).

## AI for making karaoke

Karaoke is a minus track plus words on screen. The path: separate the music, time the lyrics, export a video. Timing lyrics by hand takes roughly 20–30 minutes for a 3–4-minute song, so many people use ready-made karaoke files. On caption style: [karaoke captions: when they hold viewers and when they tire](/en/blog/karaoke-captions/).

## Copyright: a minus track and advertising

This is the most important part of the article. A minus track is the same song without vocals. The rights of the composer and lyricist, the performer and the owner of the recording remain. So:

- Do not put the minus track of a well-known song into an ad, a Reel or a sales video: it is an infringement and the platform may remove the video.
- Restaurant, wedding hall, club: a karaoke night with music is a public performance, and a licensing question arises. Ask the competent copyright-protection organisation what permission you need; we do not promise exact rules or sums here.
- Your own or properly licensed music is the only safe route. How to choose: [AI music in ads: licences, copyright and safe choices](/en/blog/ai-music-in-ads/); for an ad jingle: [Suno AI for business](/en/blog/suno-ai-for-business/).

The general legal frame: [AI and the law in Uzbekistan](/en/blog/ai-law-uzbekistan-business/).

## Removing background music from an interview (illustrative example)

Illustrative example: a 12-minute interview with a cafe owner was shot while the cafe's music played in the background. Goal: clean speech for a Reel.

| Step | Time | What is done | What a human checks |
|---|---|---|---|
| Prepare the file | 5 minutes | export audio from the video as WAV | is the whole track there |
| Separate (2 stems) | 10 minutes | get the vocal stem | are words cut off |
| Clean | 10 minutes | noise reduction on the speech stem | no «watery» sound |
| Back into the video | 10 minutes | replace the track in the editor | lip sync |
| Captions | 15 minutes | convert to text and edit | Uzbek words |

That is 50 minutes. Re-shooting the interview in a quiet place would take a separate day (an estimate). But the speech stem may carry a «trace» of the music (scraps of melody): then re-recording the voice in a quiet place is the cleanest fix. For captions: [how to turn audio into text](/en/blog/ai-audio-transcription/).

A simple check: take a 20-second excerpt of the finished file and listen in three places: headphones, the phone speaker and the computer speaker. If speech is clear everywhere and there is no «watery» sound, apply the same settings to the remaining 12 minutes. If the excerpt comes out badly, change the source file and the number of stems first, then try again.

## From Level Marketing's experience: sound is half of what holds a video

We are a marketing agency in Tashkent: 3 years, 25+ specialists, 200+ projects. We transcribed about 3,000 of our own ad videos and compared hook rate, hold rate and lead cost; our rules on hooks and video length grew from that analysis. In an ad video the viewer decides in the first seconds, so sound has to be checked separately from the picture.

What follows for you:

- In the first 3 seconds speech must be clearly audible. Keep background music below the voice (as a guide, about 15–20 dB lower), or the viewer hears noise instead of meaning.
- Listen to the video on a phone speaker, muted and unmuted: some viewers watch Reels without sound, so captions matter as much as the voice.
- A music separator is a rescue tool, not a plan: before shooting, switch the room music off instead of playing a finished song in the background.

We produce Reels within 48 hours, so sound control on set saves time: rework hours come out of team time, not the ad budget. A practical organic video example: [iTOPS case: 6 million organic views in 3 months](/en/blog/case-itops/). If you want to review your videos together, [request a free audit](/en/request/).

## File format and size: which to choose

| Format | Quality | Size (3 minutes, approx.) | When |
|---|---|---|---|
| WAV | uncompressed | about 30 MB | separation and editing |
| MP3 320 kbit/s | good | about 7 MB | a finished file, sending |
| MP3 128 kbit/s | medium | about 3 MB | listening only |
| Telegram voice note | low | very small | unfit for separation |

Rule: feed WAV to the separator, make MP3 for sending.

## What AI gets wrong

- **A vocal «tail».** Echo (reverb) stays with the vocal and is audible in the minus track, or the vocal stem keeps scraps of music.
- **Backing vocals and duets.** Backing vocals sometimes slip into the music.
- **A compressed source.** A file from a messenger is already compressed; separation degrades it further.
- **Voice likeness.** Swapping or cloning a voice is another topic; on the risks of using someone's voice without consent: [deepfake fraud](/en/blog/deepfake-fraud-business/).
- **Hallucinations.** A chat assistant can invent lyrics, an author or the phrase «this song is free to use»; take the author and the licence only from an official source ([AI hallucinations](/en/blog/ai-hallucinations/)).

## Privacy: where the file goes

Online splitters upload the file to a server. Before sending a client agreement, an internal meeting recording or an interview to a third-party service, read its terms. For closed recordings a desktop program is better. Rules: [AI and data privacy](/en/blog/ai-data-privacy/).

## Step, tool and check: the overall table

| Step | Tool type | What a human checks |
|---|---|---|
| Collect the source | phone or microphone, WAV | volume, noise |
| Separate | stem splitter | is the vocal clean, no trace of music |
| Clean the speech | voice enhancer | naturalness, «watery» sound |
| Text and captions | speech recognition + editor | Uzbek words, names |
| Final mix | video editor | balance of music and speech |
| Rights | licence document | music owner and permission |

## When to hire a specialist

- Clean recording is critical for an ad or TV: a sound engineer.
- You want to perform a song officially: written permission from a lawyer or a copyright organisation.
- Multi-day interviews or a podcast series: an engineer sets up the process once, then you carry on.
- If background music is constantly audible on set: reorganising the recording is cheaper than cleaning with a separator.

## Questions and answers

### How do I make a minus track from a song?
Upload the file to a stem splitter, choose the 2-stem mode and keep the part without vocals. Defects are possible; quality depends on the source and the tool type.

### Can I make karaoke with AI?
Technically yes: a minus track plus timed lyrics. But performing in a public place (restaurant, wedding hall) raises the question of music rights: find out the permission first.

### Can I remove background music from an interview?
Partly. You can isolate the speech stem and reduce noise, but sometimes a trace of the music remains. The cleanest fix is a re-recording.

### Can I use a minus track in advertising?
Do not use someone else's song without permission. For ads, take your own music or music with the right licence.

## Conclusion

Separating music and voice is a useful rescue tool, not magic, and it does not settle the rights question. Use it to clean speech in interviews and videos, and for karaoke and minus tracks clarify the licence first. Start with one video: run it through the steps in this article, listen on a phone and on headphones, and only then process the rest. If sound quality affects your ad results, use Level Marketing's free audit.

## More on this topic

- [AI audio enhancer: remove noise, echo and level a voice](/en/blog/ai-audio-enhancer/)
- [AI music in ads: licences, copyright and safe choices](/en/blog/ai-music-in-ads/)
- [Karaoke captions: when they hold viewers and when they tire](/en/blog/karaoke-captions/)
