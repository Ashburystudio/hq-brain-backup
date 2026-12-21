---
name: ashbury-brand
description: Ashbury brand rules and the brand_check script. Use before writing or reviewing any Ashbury copy, post, script, or visual plan.
---

# Ashbury brand

The full rules live in `bible/ashbury-brief.md`. This skill tells you which part to read and gives the checks that catch most mistakes. Don't copy the brief into your outputs; point to the section.

## Read the section for your task
| Task | Brief section |
|---|---|
| Any copy (posts, outreach, scripts, site) | §5 Voice, §5 Never |
| Shots, frames, edit, grade | §5 On screen, §3 The idea |
| Sound | §5 Sound |
| Decks, proposals, title cards, site | §5 Color, Logo, Type, Website |
| Accounts and posting | §4 Public presence |

## The one test
Can the decision be explained by **one light in the dark**? If not, cut it.

## Ten checks that catch most breaks
1. "AI" appears **once**, plainly, in the headline or first line, then never again on that surface. Exceptions: a process page, or an answer to someone asking how a film was made. If asked, the answer is yes, immediately, followed by how it was directed.
2. None of the banned words: stunning, elevate, unleash, next-level, game-changing, AI-powered, revolutionary, cutting-edge.
3. Short, declarative, specific. Concrete numbers: shots, seconds, days. Good: "A thirty-second film for the Meridian GMT. Eleven shots. One light."
4. One accent per surface. The light (`#8CF0A6`) is a point: logo dot, playing film, active item, focus ring. Never a fill, heading, border, gradient, or glow.
5. No brass, gold, cream, brown, pure white, purple or blue gradients, glassmorphism, particles, robots, neural meshes, sparkles.
6. Type: Instrument Serif (display, sentence case), Jost (text and labels), IBM Plex Mono (metadata only). No other faces. No uppercase body copy.
7. On screen: one motivated light per shot, slow weighted movement, straight cuts timed to sound, fade to `ground` (#000000) over 12–20 frames.
8. Captions: Jost 500, sentence case, no box, no stroke, no colored words, no word-by-word bounce, two lines max, about 32 characters a line, at least 1.2 seconds on screen.
9. No emoji in captions or on Ashbury surfaces. No tool tags on Ashbury-account or client work.
10. The Higgsfield Halloween contest: "winner," never "first place."

## Run the checker
Before every handoff of copy (Markdown or text):
```
python .claude/skills/ashbury-brand/scripts/brand_check.py <file> [--surface ashbury|personal|client|internal] [--allow-ai]
```
- `--surface ashbury` (default) or `client`: strictest. Tool names and "made with" lines fail.
- `--surface personal`: the clone-run personal account. One "Made with ..." stack line is allowed, and "AI" may appear more than once because the clone label requires it (D-001).
- `--surface internal`: packets and plans; only banned words and false-award wording are checked.
- `--allow-ai`: process pages and "how was this made" answers.

FAIL lines must be fixed. WARN lines need a reason in your handoff if you keep them. The script checks wording only. It can't judge taste, light, or truth; 13 QA does that.
