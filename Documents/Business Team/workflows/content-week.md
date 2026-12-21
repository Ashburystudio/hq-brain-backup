# Workflow: content week (Business side)

The Studio makes the content; Business decides what's made and runs release.

| When | Step | Owner | Output |
|---|---|---|---|
| Mon | Pick the week's posts from `plans/content-plan.md`, plus any approved pattern tests | 00 + 02 | `content-week` message in `outbox/` |
| Thu–Fri | Studio's `release` arrives in `inbox/` | — | — |
| Fri | One G4 packet for all the week's posts (account, platform, caption, file path, planned day) | 00 | `packets/content-YYYY-WW.md` |
| Robert's choice | Robert posts; he tells 00 what went out | Robert | Line in `log.md` |
| +7 days | Numbers into the weekly report; the clone row from the Studio's `clone-week` message | 12 | `analytics/weekly-YYYY-MM-DD.md` |

Robert works about three early shifts a week, so 00 puts everything that needs him into as few sessions as possible.
