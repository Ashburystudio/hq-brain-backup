---
name: visual-qa-ratchet
description: Run a 3-pass Visual Hill-Climb QA Ratchet on web pages and landing pages using Chrome DevTools MCP across 10 viewports, interactive button/form click checks, zero console errors, optional gemini-decision-2 scoring, and an opposite-provider fresh-eyes copy audit.
---

# Visual QA Ratchet (`visual-qa-ratchet`)

Use before sending paid traffic to `gift_film_shop` (`G-SHOP-01`), `robert-lundberg-site` (`G-CAREER-01`), or capturing Ashbury DTC prospect audits (`G-001b`).

## 3-Pass Hill-Climb Loop
1. **Capture & Click-Test (Chrome DevTools MCP):**
   - Open target URL (start local server first if local) and check console/network for **0 errors**.
   - Test across **10 viewports** (e.g., `375x667`, `390x844`, `412x915`, `768x1024`, `1024x768`, `1280x800`, `1366x768`, `1440x900`, `1536x864`, `1920x1080`).
   - Click-test every primary CTA, quiz/form step, upload trigger, and checkout button; confirm zero horizontal overflow (`scrollWidth <= innerWidth`) and readable tap targets.
2. **Score & Fix (`>= 9.0/10` Gate):**
   - Grade each pass 1–10 (or run `gemini-decision-2` rubric) on above-the-fold clarity, mobile layout, trust/visual craft (`hallmark` standard), and conversion friction.
   - Fix every defect < 9/10 and re-capture screenshots up to 3 passes until all 10 viewports pass cleanly.
3. **Opposite-Provider Fresh-Eyes Copy Check:**
   - Have a different model family than the builder review live copy for robotic AI phrasing, broken claims, or unclear pricing.

## Hard Guardrails
- **Ashbury `P-004` Firewall:** When auditing prospect DTC sites, screenshots are **private audit evidence only**—NEVER download or modify prospect product photos to generate spec ads.
- **`G-SHOP-01` Honesty Lock:** NEVER unhide placeholder reviews or `"Featured on"` sections before real verified proof exists.
