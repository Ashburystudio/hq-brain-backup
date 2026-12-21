---
name: social-content
description: Post types, captions, covers, alt text, per-platform versions, disclosure for both accounts.
---

# Social content

Strategy and calendar: `plans/content-plan.md` (Business owns it; Studio keeps a read-only copy). Weekly process: `workflows/content-week.md`.

## Accounts
| Account | Job | Who makes it | Rules |
|---|---|---|---|
| **Ashbury Studio** | Polished portfolio and client work. Sells the result | 10, from finished films | No tool tags. "AI" only in the bio line. Brand voice in full |
| **Personal** (`Robert Lastname \| Ashbury Studio`) | Run by Robert's AI clone, disclosed. Grows the audience and proves the clone service | 14 makes episodes, 10 packages | Clone disclosure on every post (founder-clone §2). One stack line allowed |
| Meme account | — | Not this team (D-006) | — |

## Post types
| Type | Length | Account | Notes |
|---|---|---|---|
| Film | 15–30 s cut | Both (different captions) | Composed per ratio, never cropped |
| Breakdown | 20–45 s | Personal | Film-development skill structure |
| One Light study | 8–15 s | Both | No VO; title card `Study 07. Brushed steel.` |
| Clone episode | 20–60 s | Personal | Clone talks craft, decisions, building the studio |
| Carousel | 5–8 frames | Both | Style frames → final; one line per frame |

## Captions
- Ashbury account: one to three short lines. The object, the length, the light. Example: "The Meridian GMT. Thirty seconds. One light."
- Personal account: up to 5 short lines, in the clone's persona voice, then the disclosure line, then the stack line. Example ending: "Made by my AI clone. Directed and approved by me. / Made with Higgsfield, ElevenLabs, DaVinci Resolve."
- No emoji, no hashtag walls (0–3 hashtags, specific ones only), no engagement bait, no banned words.
- Run `brand_check.py` with the right `--surface`.

## Each post folder (`content/YYYY-WW/<post-slug>/`, in the Studio folder)
`post.md` (`templates/post.md`): account, platforms, caption per platform, cover frame (timecode or file), alt text, AI-label setting, files, planned day. Finals sit next to it.

## Per platform
Adapt, don't copy:
- **Instagram (primary):** Reels 9:16 for reach, 4:5 for the grid. Cover frame chosen so the grid reads as a dark, consistent set.
- **TikTok:** 9:16, the strongest first two seconds (the point of light entering works as a hook).
- **YouTube Shorts:** 9:16. Title is a plain statement ("One light on a steel watch").
- **LinkedIn:** for the Ashbury account and outreach credibility. 4:5 or 2.39 hero with a 3-line caption aimed at brand marketers (what the film does for a launch).

## Cover frames and alt text
Cover: a frame where the light is on the object, no text unless it's a title card. Alt text: what's in the frame, plainly ("A steel watch in darkness, lit by one shaft of light from the left").

## Disclosure and labels
Turn on each platform's AI-content label for realistic AI footage, and always on clone posts. Rules change; check the platform's current setting when packaging and record it in `post.md`.
