# Cockpit Rules (`00_Cockpit/CONTEXT.md`)

Read this file when reviewing goals, running daily briefings, writing post-mortems, or triaging proposals.

---

## 1. Daily Briefing & Scan Flow
1. Run `py C:\Users\Bots\Documents\HQ\ops\hq_digest.py` first (0 AI tokens) to refresh `daily_snapshot.md` and `dashboard_data.js`.
2. Read `daily_snapshot.md`, `goals_active.md`, and `01_Knowledge/00_inbox/` (any new notes).
3. Surface:
   - Top 3 active priorities tied to Robert's goals.
   - Any new Scout findings (`AI Radar`, `Cinema Lab`, `Viral Lab`, `Game Theory`) that directly accelerate an active goal.
   - Any cross-month connections between new inbox notes and `01_Knowledge/concepts/`.
4. Write concrete improvement ideas into `inbox_proposals.md` under **Pending Proposals**. Never apply changes to production bots, skills, or schedules without Robert's explicit `"Approve P-XXX"` (or `"confirmed"`).

## 2. Goal Tracking & Post-Mortems
- Keep `goals_active.md` and `goals_tracker.csv` in sync whenever a goal is added, updated, or completed.
- When a goal finishes, stalls, or misses its target:
  1. Move it from `goals_active.md` to `goals_completed.md` (if done) and update `goals_tracker.csv`.
  2. Create a dated file in `post_mortems/YYYY-MM-DD-<slug>.md` using `post_mortems/_TEMPLATE.md`.
  3. Extract 1–3 durable rules into `01_Knowledge/lessons_learned.md`.

## 3. Proposal Approval Protocol
- Pending items carry IDs (`P-001`, `P-002`, ...).
- When Robert says `"Approve P-001"`, execute that exact change, move it to the **Approved / Applied** section with the date, and log any rule learned.
- When Robert rejects a proposal, move it to **Archived / Rejected** with the one-line reason so the Head Agent does not re-propose the same idea.
