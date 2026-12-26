---
title: What is a keyframe: animation in editing with examples
description: What is a keyframe: how it works, easing types, zoom and text animation examples, how to add one on a phone and what it means in codecs.
date: 2026-12-26
slug: what-is-a-keyframe
type: article
tags: keyframe, video editing, animation, motion
key: keyframe-nima
rubric: video
cohort: biz2
---

A keyframe is a point on the timeline where the value of a setting is fixed: the position, size or opacity of an object at that moment. You define where a change starts and ends, and the software calculates the movement between. For instance, 100% at zero seconds and 120% at three seconds give a slow zoom.

## How a keyframe works

You do not draw every frame. Between two keyframes the in-between states are calculated automatically, which is called interpolation. Illustrative count: a three-second zoom at 30 fps has 90 frames. You set two points and the software does the rest.

| Time | Scale | Set by |
|---|---|---|
| 0.0 s | 100% | you |
| 1.5 s | 110% | the software |
| 3.0 s | 120% | you |

## What can be animated

- position;
- scale;
- rotation;
- opacity;
- audio volume;
- effect strength, colour values and mask shape.

The list depends on the program. Many editors use a diamond icon next to a setting.

## Keyframe easing types

| Type | Motion | Use |
|---|---|---|
| Linear | even speed | mechanical motion, ticker |
| Ease in | slow start, speeds up | leaving the frame |
| Ease out | fast start, slows down | entering the frame |
| Ease in out | soft at both ends | camera push |
| Hold | instant jump | blinking, counter |

Real objects do not stop instantly, so eased motion looks more natural.

## Keyframe examples

**Price reveal.** At the first point the label is low and transparent; 0.3 seconds later it is in place and solid.

**Push on a product.** Scale a still photo from 100% to 110% and it comes alive.

**Ducking music.** Lower volume from 100% to 25% before speech and restore it after.

**Hiding a face.** Blur a moving object and move the mask at several points.

## Adding a keyframe on a phone

Mobile editors follow a similar pattern, though button names vary by version:

1. Select the clip or text.
2. Move to the start and tap the keyframe icon.
3. Set the value.
4. Move to the end and change it; a second point appears.
5. Play it back and adjust the spacing.

See [editing video on a phone](/en/blog/how-to-edit-video-on-a-phone/), and for deeper work [After Effects](/en/blog/after-effects-for-business/) and [motion design](/en/blog/what-is-motion-design/).

## Keyframes in codecs

In video compression a keyframe (I-frame) is a fully stored frame, and the following ones record only changes. That is why exact cuts without re-encoding are not always possible, and live-stream settings ask for a keyframe interval. It is a different thing from an animation point.

## From Level Marketing's experience: motion should explain

Level Marketing is a three-year-old marketing agency in Tashkent trusted by more than 30 brands. We studied about 3,000 of our own ad videos, transcribing them and comparing hook rate, hold rate and lead cost; our rules on openings and length come from that.

Our animation advice: each movement should answer where the viewer should look. A sliding price draws attention to the price, a push to a detail. When three things move at once the eye cannot choose. Before putting a new effect into an ad, test it next to a plain version, because a handsome animation does not necessarily make leads cheaper. Also watch the clip on a phone with the sound off before launch.

In a [free audit](/en/request/) we can look at what holds attention in your videos and what distracts.

## Briefing an editor

Instead of "make it livelier", list each movement by time. Illustrative example:

| Time | Element | Motion | Goal |
|---|---|---|---|
| 0–1 s | product | push from 100% to 115% | catch the eye |
| 2–3 s | price | slide up | let it be read |
| 8–10 s | phone number | soft fade in | call to action |

The client knows what to expect and the editor does not guess. A change can then be a single line, such as "start row three one second earlier".

## Common mistakes

- Moving everything.
- Linear motion on products and text.
- Animation so slow that viewers leave.
- No time to read moving text.
- Stray keyframes that make objects jump.

## Example: a 15-second furniture clip

Illustrative example. A kitchen ad has three photos and one short video. Seconds 0–4: a wide view with a slow push from 100% to 108%. Seconds 4–8: a horizontal move to the shelves with eased motion. Seconds 8–12: a still close-up of the hardware so viewers can look. Seconds 12–15: the price range and phone number slide up. Keyframes are used in only three places, yet the photos do not feel like a slideshow. The pause is deliberate, because constant motion tires the eye.

## Keeping points manageable

Name layers clearly, save repeated moves as presets and delete unused points, so another editor can make changes quickly.

## Questions and answers

### What if I delete a keyframe?

Motion is recalculated between the remaining ones; with one point the value stays fixed.

### How many do I need?

Two are enough for a simple move.

### Do all editors have them?

Most do, though not for every setting.

### How does it differ from a transition?

A transition is a ready effect between clips; keyframes let you control any setting yourself.

## Bottom line

Two points make one movement. Use easing and move only what should be noticed.

## More on this topic

- [What is motion design? Types, tools and use in advertising](/en/blog/what-is-motion-design/)
- [After Effects explained: price, vs Premiere, and a motion brief](/en/blog/after-effects-for-business/)
- [How to edit video on a phone: 7 steps for Reels](/en/blog/how-to-edit-video-on-a-phone/)
