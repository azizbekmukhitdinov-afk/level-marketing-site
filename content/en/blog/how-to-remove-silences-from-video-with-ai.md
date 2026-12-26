---
title: How to remove silences from video with AI: three ways
description: How to remove silences from video with AI: text-based editing, an ffmpeg command, sensible settings, a time-saving calculation and a checklist for review.
date: 2026-12-27
slug: how-to-remove-silences-from-video-with-ai
type: article
tags: video editing, silence removal, AI tools, Descript
key: uzun-videodan-keraksiz-pauzalarni-ai-bilan-kesish
rubric: smm
cohort: biz3
---

How to remove silences from video with AI: software either transcribes the speech or measures loudness, finds pauses longer than your limit and shortens them. The safest setting is to keep a short breath instead of deleting every gap completely, and then to listen to the whole result before publishing.

## Two ways to detect pauses

One relies on the transcript, the other on volume.

| Method | How it works | Good for | Weak point |
|---|---|---|---|
| Text-based (Descript and similar) | Finds gaps between words | Interviews, podcasts | Depends on speech recognition |
| Loudness-based (ffmpeg and similar) | Treats anything below a decibel level as silence | Clean recordings | Confused by noise |

## Steps in Descript

According to [Descript's help page](https://help.descript.com/script-editing/shorten-word-gaps), you choose Shorten word gaps in the AI Tools panel, set which gaps count (more than or between) and a new length such as 200 milliseconds, then press Shorten or Shorten all. The page notes that this feature uses AI credits. If you work in another editor, check its official help for text-based editing or silence detection.

## Finding silence with ffmpeg

The free [silencedetect filter](https://ffmpeg.org/ffmpeg-filters.html#silencedetect) reports where the pauses are and does not change the file:

`ffmpeg -i interview.mp4 -af silencedetect=noise=-35dB:d=0.7 -f null -`

Here −35 dB is the silence threshold and 0.7 is the shortest pause in seconds. You build the cut list from the reported times. An AI assistant can adapt the command to your file.

## How much shorter will it get

Estimate the effect first. Illustrative example: a 20-minute recording has 90 long pauses averaging 1.8 seconds. Keeping 0.3 seconds in each removes 90 × 1.5 = 135 seconds, leaving 17 minutes 45 seconds. So cleaning pauses alone will not turn a long talk into a Reel; you then need to select by meaning. See [Content repurposing: a week of posts from one long video](/en/blog/content-repurposing/).

## Checklist after automatic cutting

1. Are the first and last sounds of words still there?
2. Do the jumps in the frame distract? Cover the joint with b-roll if needed.
3. Did deliberate pauses survive, for example before a price or after a question?
4. Do captions match the new duration?
5. Does the background music break?

Read about visible cuts in [What is a jump cut: meaning, examples and when to use](/en/blog/what-is-a-jump-cut/) and about covering them in [How to choose b-roll for talking videos with AI: method](/en/blog/how-to-choose-b-roll-for-talking-videos-with-ai/).

## From Level Marketing's experience: pace matters, speech should stay alive

Level Marketing is a three-year-old marketing agency in Tashkent trusted by more than 30 brands. We transcribed about 3,000 of our own ad videos and compared openings, retention and lead cost, so we judge editing by numbers.

Our advice is to treat silence removal as a tool, not a goal. Make two versions from one recording, one tight and one calmer, and show them to the same audience. When a doctor, teacher or lawyer is speaking, very dense cutting may feel rushed, and only your own metrics can tell. Examples of personal brand work are on the page [Personal brand cases: lawyers, doctors and experts](/en/blog/case-personal-brand/). To go through your videos together, [apply for a free audit](/en/request/).

Save settings per speaker, because one common threshold rarely suits both a fast and a thoughtful talker.

## Settings for different formats

One threshold does not fit every clip. The table below is a starting point, not a standard; test it on your own recording and adjust.

| Video type | What counts as a pause | How much to keep | Watch for |
|---|---|---|---|
| Sales Reel | 0.4–0.6 s | 0.1–0.2 s | The opening must be immediate |
| Expert answer | 0.7–1 s | 0.3 s | The speaker should still sound thoughtful |
| Lesson or webinar | 1.5 s and longer | 0.5 s | Time to read the screen |
| Customer testimonial | 1 s | 0.3–0.4 s | Keep the emotion |

In a lesson a pause is often useful: the viewer reads the slide or takes notes. Do not press "remove all" on educational content without watching.

## Reducing pauses while shooting

Fixing a problem on set is cheaper than cutting it later. Do not memorise the text; keep three or four anchor sentences next to the camera. Record each section separately so a mistake costs only that section. Clap after a slip: the audio track shows a sharp peak and you find the spot in seconds. Keep the microphone close and switch off fans and air conditioning, because software separates silence better on clean sound. [How to write a Reels script with AI: prompt, sample](/en/blog/how-to-write-a-reels-script-with-ai/) helps with the script.

## Working with large files

Split an hour-long recording by topic before processing: a bad cut is easier to find and redoing one part is faster. Keep three versions: original, cleaned and final. Before uploading to an online service, make sure no customer names, phone numbers or internal reports are visible or audible.

## Two speakers

In a podcast or interview with two microphones, do not remove pauses from each track separately, or sound and picture will drift. Synchronise the tracks and cut them together. When one person speaks and the other keeps saying "yes", the software treats it as speech and sees no pause, so review such places by hand. Keep the short silence between question and answer so viewers can take in the question.

## Questions and answers

### What pause length should I cut?

There is no fixed rule. Start by reviewing gaps longer than 0.7 seconds and adjust to the speaker.

### Does it work on noisy audio?

Loudness detection will struggle. Clean the sound first or use text-based editing.

### Will AI remove filler words too?

Some tools detect fillers separately, but test that feature on your own Uzbek or Russian recording.

## Conclusion

Keep a copy, let AI find the pauses, leave a short breath and listen through. Then trim by meaning. To assess what your video ads bring back, get a [free audit](/en/request/).

## More on this topic

- [What is a jump cut: meaning, examples and when to use](/en/blog/what-is-a-jump-cut/)
- [How to choose b-roll for talking videos with AI: method](/en/blog/how-to-choose-b-roll-for-talking-videos-with-ai/)
- [How to edit video on a phone: 7 steps for Reels](/en/blog/how-to-edit-video-on-a-phone/)
