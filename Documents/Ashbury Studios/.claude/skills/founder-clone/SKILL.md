---
name: founder-clone
description: Robert's disclosed AI clone: consent, persona, episodes, autonomy ladder, measurement.
---

# Founder clone

The clone exists to prove a service: a founder's clone grows an audience while the founder spends his time elsewhere. Every rule below protects that proof. A clone that is hidden, inaccurate, or unmeasured proves nothing.

## 1. Setup (once, before the first post)
Robert's `clone/` folder already has starting versions of these files. For a client clone, copy them from `templates/` into `clone/clients/<client>/` (client clone data stays in this folder, never in the Business folder).

| File | What it holds | Who fills it |
|---|---|---|
| `consent.md` | Whose likeness and voice, what uses are allowed, where models live, who can use them, how to revoke | Robert signs off |
| `persona-bible.md` | How Robert talks, what he believes about film and craft, topics allowed and off-limits, phrases he uses and never uses | 14 drafts from Robert's own words; Robert confirms |
| `examples-bank.md` | Real quotes and recordings of Robert, each with date and source. The clone's opinions must trace to these | 14 adds; Robert approves each batch |
| `assets.md` | Voice model ID, likeness reference set, look locks (wardrobe, light, framing), where each file is stored | 14 |
| `measurement.md` | Baseline and weekly numbers (§6); the weekly row goes to Business as a `clone-week` message | 14 |
| `autonomy.md` | Current autonomy level (§5) and the date it changed | Robert sets it |

**Capture list for Robert (one session):** 3–5 minutes of clean voice reading plus 3 minutes of free talk about a film he loves; 20–40 photos and a short video of his face in the brand light (one key light, dark background, per brief §4); answers to the persona interview in `templates/persona-interview.md`.

Voice: build it in ElevenLabs from Robert's own recordings, using the voice-verification step if his plan has one. Likeness: build it in Higgsfield (character or AI-influencer tools) from the reference set. Record both IDs in `assets.md`. Never export or share either model.

## 2. Disclosure (non-negotiable)
- Bio first line: the account is run by Robert's AI clone. Draft: `Robert's AI clone. Cinematic films for luxury brands.` (Then `Founder, Ashbury Studio` · `Winner, Higgsfield Halloween contest` · `↓ Latest film`; 150 characters max.)
- Pinned post: "Why my clone runs this account": what it does, what Robert still does, what's being measured.
- Every post: the platform's AI-content label on, and one plain line in the caption, for example "Made by my AI clone. Directed and approved by me."
- When someone asks "is this real?", the answer is: "It's my AI clone. I approve everything it posts."
- Check each platform's current AI-label rules when posting (they change). 10 Social Producer records the label setting in each `post.md`.

## 3. What the clone says
- Opinions trace to `examples-bank.md`. No source, no opinion. Put the question in the weekly packet instead.
- Voice: Robert's, not a hype host. The brand voice rules still apply: declarative, specific, no banned words, no emoji.
- **Allowed:** film craft, light, AI filmmaking methods, Ashbury's own work, building the studio and the clone itself, honest failures.
- **Off-limits:** politics, religion, health, money or investing advice, other people's private lives, criticism of named competitors or creators, client work or client names, anything about Robert's family or private life unless he writes it himself.

## 4. Episode workflow (weekly; fits `workflows/content-week.md`)
1. **Plan** (Mon): 3 episodes from `plans/content-plan.md` §3, with 00.
2. **Script** in the persona voice, 20–60 seconds. Each line that states a view cites its examples-bank entry in a comment.
3. **Produce:** voice from the voice model, picture from the likeness model in the brand light, b-roll from Ashbury's films. Anchor clean AI audio with visible **audio-logic framing** (clean lapel/DJI mic or tight framing justifying studio-grade audio), lock a **3-part prompt** (`Scene & Camera` + `Swappable Dialogue` + `Fixed Rules: one take, no jump cuts`), apply `50/25/25` ref-first discipline (scrap weak stills early), use **ALL-CAPS target words** for vocal emphasis, and **pad fixed `4/6/8/10s` model duration gaps with throwaway end-filler** trimmed in post. Log takes and credits against the weekly clone cap.
4. **Package:** 10 adds caption, disclosure line, cover, alt text, platform versions.
5. **Check:** brand_check `--surface personal`; 13 QA runs the clone checks (persona accuracy, disclosure, off-limits topics).
6. **Approve:** one G4 packet a week. Robert's approval session is timed (this is the proof metric).
7. **After posting:** 14 drafts replies to comments worth answering; Robert sends them (Level 0–1).

## 5. Autonomy ladder
Robert moves the clone up one level at a time, in `autonomy.md`. Only Robert changes it. Any off-limits slip or disclosure miss drops it one level.

| Level | The clone… | Robert… | Move up when |
|---|---|---|---|
| 0 | Drafts everything | Reviews each post and reply | 4 weeks, zero QA hard fails |
| 1 | Produces the week as one batch | Approves the batch in one session, sends replies | 4 more weeks, approval session under 30 min |
| 2 | Batch + replies to simple comments from an approved reply bank | Spot-checks; posts the batch or schedules it in the platform's own scheduler | Robert decides |
| 3 | Same, scheduled automatically through a tool Robert connects | Weekly review only | Only after a written check of that tool's permissions |

No level lets a bot post directly from this folder unless Robert connects a scheduling tool for it and records it in `bible/decisions.md`.

## 6. Measurement (the case study)
**Baseline before launch:** Robert's hours per week on social media (his estimate, labeled), current followers per platform, **90-day median views, saves, and shares** (never outlier-skewed averages).

**Weekly row in `clone/measurement.md`:** date, posts, Robert's approval minutes (timed), Robert's other social minutes, followers, views, saves, shares, profile visits, link clicks, inquiries (and how many from brands), credits spent, QA hard fails.
- **Rolling Medians, Hypotheses & Sandbagged Reach:** Track **rolling 90-day medians** + a **Top-10% Structural Hypothesis log** (recording only decision-changing metrics), and tag `20% BOF` buyer posts as **Sandbagged Reach** so expected low views never trigger premature kills.

**Day 30, 60, 90:** 15 writes a summary (Business's Finance bot adds the business numbers): growth, time saved against the baseline, cost per post, what worked, what didn't. Report sample sizes. Never claim the clone caused an inquiry unless the person said so.

## 7. For client clone projects (later, D-007)
The same files per client in `clone/clients/<client>/` (Studio folder only), with written consent covering permitted uses, platforms, duration, approvals, revocation, and prohibited uses. The client keeps control of their likeness. Nothing in Robert's clone transfers to a client's.
