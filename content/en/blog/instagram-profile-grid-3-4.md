---
title: Instagram 3:4 profile grid: sizes, crops and safe zones
description: The Instagram profile grid is now vertical: 3:4 crops, post and Reels sizes, safe zone maths, adapting old square posts and getting the Reels cover crop right.
date: 2026-12-01
slug: instagram-profile-grid-3-4
type: article
tags: instagram, profile grid, design, smm
key: instagram-setka-3-4
rubric: smm
---

For years an Instagram profile was a grid of squares, and designers built everything around it. Since early 2025 the grid has used vertical rectangles, and many businesses found their cover text cut off and logos pushed out of frame. This guide explains how the new grid crops, which sizes to prepare, how to calculate the safe zone, and how to adapt old content.

## What changed

In January 2025 Instagram head Adam Mosseri explained the move from a square grid to a vertical one: the square grid dated from the time the app only accepted square photos, while today most uploads are vertical and cropping them to squares is harsh ([Engadget](https://www.engadget.com/social-media/instagrams-experimental-profile-grid-has-rectangular-images-instead-of-squares-160007086.html)). In practice grid thumbnails are shown at 3:4 — the ratio most guides give. But Instagram rarely publishes these sizes in official documentation, so before building a new template, check with one test post on your own profile.

Two things need to be kept apart:

- **The grid view (thumbnail)** — the small image a profile visitor sees. It is 3:4.
- **The post itself** — the full frame in the feed or when the post is opened. It can be 4:5, 1:1, landscape, or 9:16 for Reels.

The Instagram Help Centre also explains that a photo with an unsupported ratio is cropped on upload ([Instagram Help](https://help.instagram.com/1631821640426723)). So when the post ratio and the grid ratio differ, part of the image is not visible in the grid.

## Sizes and crop maths

The table shows how much each main format loses in a 3:4 grid. The calculation is simple geometry: the grid takes the centre of the frame.

| Post format | Recommended size | What the grid crops |
|---|---|---|
| 3:4 portrait photo | 1080×1440 | Nothing, fully visible |
| 4:5 portrait photo | 1080×1350 | About 34 px on each side (~3% per side) |
| 1:1 square | 1080×1080 | 135 px on each side (12.5% per side) |
| 9:16 Reel | 1080×1920 | 240 px at top and bottom (12.5% per side) |
| 1.91:1 landscape | 1080×566 | Most of the sides, ~39% of the frame remains |

One important limit: Meta’s developer documentation says the image aspect ratio must be within a 4:5 to 1.91:1 range ([Meta for Developers](https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-user/media)). That means some third-party scheduling tools may not accept a 3:4 photo. If so, prepare 4:5 — it shows almost entirely in the grid.

## Safe zone: where text and logos should sit

The safe zone is the part of the frame that is always visible — in the grid, in the feed and in Reels. You do not need to calculate it per format; a general rule is enough:

- **For a 4:5 post:** keep important text at least 60 px in from the left and right edges.
- **For a square post:** 135 px on each side is hidden in the grid, so keep text within the central 810 px width.
- **For a Reels cover:** the grid only shows the central 1080×1440 area, so 240 px at the top and bottom are cropped. On top of that, when a Reel is opened, the caption, buttons and text cover the bottom. The safe place for a headline is below the top third of the frame but above the middle.

A practical trick: in your design tool, put two guides on a 1080×1920 canvas at 240 px and 1680 px. Everything between them is visible in the grid.

## Adapting old content

A business with hundreds of square posts does not need to redo everything. Profile visitors see the first 9–12 images, so put your effort there.

1. **Check pinned posts.** They sit in the first row and get the most views. If the cover text is cut, make a new 3:4 version.
2. **Review the last 12 posts.** List the ones where text or a product falls off the edge.
3. **Replace Reels covers.** In many cases you can change how a Reel looks in the profile grid by editing it; the menu name depends on the version, so look for cover or crop settings inside Edit.
4. **Do not delete old posts.** They carry comments, saves and search history. If they really spoil the profile, archiving is enough.
5. **Check whether you can reorder.** Some accounts now have a manual grid reorder option: press and hold a post and look at the menu. If you do not have it, pin the important posts.

How the first 9 posts “sell” a profile is covered in [An Instagram profile that sells](/en/blog/instagram-profile-that-sells/).

## Worked example: a cafe profile

*Illustrative example.* A cafe in Chilanzar has 180 posts, 140 of them square, with dish names written along the left edge of each cover. In the new grid, 7 of the first 12 images have the text cut in half.

What the cafe does:

| Task | Volume | Time |
|---|---|---|
| New 3:4 covers for 3 pinned posts | 3 | 1.5 hours |
| Replacing 5 Reels covers | 5 | 1 hour |
| A new template (3:4, safe zone marked) | 1 | 2 hours |
| Old square posts | 140 | Left untouched |

That is about 4.5 hours of work. For a month the cafe tracks profile visits and taps on the bio link. For example, if it used to get 22 link taps per 1,000 profile visits and reaches 28 after cleaning up the grid, that is a 27% increase. Before drawing conclusions, check that ads and seasonality did not change that month — otherwise the growth may come from something else.

## Workflow for new content

Use this checklist for every new post:

| Question | Right answer |
|---|---|
| What is the canvas size? | Photo 1080×1440 or 1080×1350, Reel 1080×1920 |
| Is the headline in the safe zone? | Yes, away from the edges; for Reels between 240 and 1680 |
| Where is the logo? | Not in a corner; near the centre or not at all |
| Does it fit the neighbouring posts in the grid? | Colours and font in one style |
| Can the cover text be read in 3 seconds? | 3–6 words, large font |

Consistent use of colours, fonts and logos is covered in [Visual identity: the minimum a small business needs](/en/blog/visual-identity-for-small-business/). Carousel covers are a separate topic: the first slide is also cropped to 3:4 in the grid, so the hook on your [carousel](/en/blog/instagram-carousel-posts/) cover must sit in the safe zone too.

## Common mistakes

- **Text along the edge.** Templates made for the square grid are still in use, and the text gets cut.
- **Puzzle grids.** Splitting one large image into 3, 6 or 9 tiles shifts with every new post in a vertical grid. Make each post understandable on its own instead.
- **A logo in the bottom corner.** On a Reels cover it is often cropped or hidden under buttons.
- **Deleting all old posts.** The profile looks fresher, but the value built up in search and saves is lost.
- **Designing only for the grid.** Most people see a post in the feed or in Reels, not on your profile. The grid is a secondary view; the content itself comes first.

## Questions and answers

### Should every post be 3:4?

Not necessarily. 4:5 shows almost fully in the grid and works with third-party scheduling tools. Choose 3:4 for photos you publish directly from the app.

### Can I change a Reels cover after publishing?

In many accounts, the Reels edit menu lets you change the cover or the profile crop. This depends on the app version, so check yours. The video itself cannot be replaced after publishing.

### Does grid design affect sales?

Not directly, but it is the first impression for someone visiting your profile for the first time. Cut-off text and a messy grid signal “this page is neglected”. Measure the effect through profile visits and link taps.

### Do scheduled posts break the sizes?

The app’s own scheduler works like normal publishing. Third-party tools may reject 3:4 because of API limits. More in our guide to [scheduling Instagram posts](/en/blog/schedule-instagram-posts/). For showing other people’s content on your profile, see [Instagram reposts](/en/blog/instagram-reposts/).

## Conclusion

The vertical grid is not a one-off problem; it is the new standard. Move your templates to 3:4 or 4:5, mark the safe zone, refresh pinned posts and the last 12 images, and leave the old archive alone. If you want to know what first impression your profile makes and why customers are not tapping your link, book a free audit with Level Marketing — we will review the profile and give specific recommendations.

## More on this topic

- [An Instagram profile that sells: bio, highlights and the first 9 posts](/en/blog/instagram-profile-that-sells/)
- [Visual identity: the minimum a small business needs](/en/blog/visual-identity-for-small-business/)
- [Instagram carousel posts: cover hook, slide structure and CTA](/en/blog/instagram-carousel-posts/)
