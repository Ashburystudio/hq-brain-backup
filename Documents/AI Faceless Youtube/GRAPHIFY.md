# Graphify map of this project

A local knowledge graph of the project, built so the bots look things up instead of re-reading files. It lives in `graphify-out/`. Building and refreshing it uses no AI model and no tokens, and it works the same whichever LLM a bot runs on.

## How each engine gets the rules

The rules are written once, in `AGENTS.md`. The other files only point at it, so the copies can't drift apart.

| Engine | Reads | Notes |
|---|---|---|
| Codex, and most other agent CLIs | `AGENTS.md` | |
| Claude Code | `CLAUDE.md`, which imports `AGENTS.md` | Newer versions also fall back to `AGENTS.md` when `CLAUDE.md` is missing, but the import works on every version |
| Grok | `CLAUDE.md` and `AGENTS.md` | Each file is under Grok's documented 10,000-character cap |
| Gemini CLI | `GEMINI.md`, which imports `AGENTS.md` | |
| Anything else, or a bot that doesn't start in this folder | MausBot's shared instructions | Paste the line below |

**One line for MausBot's shared instructions** (the channel's setting, so it reaches every bot whatever its engine):

> Before you search or open files in the project folder, follow the "Graph first" section of AGENTS.md in that folder (read it now if it isn't already in your context).

A bot on an engine that can't read files can't use the graph, but it can't touch the project folder either.

## Two ways to look things up

- **`graphify-out/index/` plus the `INDEX.md` map, for any engine.** One line per heading, script, function and file description, as `path:Lline | kind | name`, split into small shard files (about 9 KB or less each). A bot greps the shards and gets back a few lines (about 100 tokens). A bot with no search tool reads the small `INDEX.md` map and then only the one shard that fits, a few thousand tokens at most instead of the whole index. A lookup is meant to take 2 to 3 tool calls in total, because every call can mean an approval click for you.
- **The `graphify` command, for bots that can run commands.** `query`, `explain`, `section` and `path` answer relationship questions and print single Markdown sections. About 1,000 to 2,000 tokens per lookup.

## What is mapped

- Code (Python, TypeScript) through its structure, and Markdown through its headings, links and references to scripts. About 1,170 nodes from 144 files.
- **Not mapped, on purpose** (see `.graphifyignore`): `episodes/`, `ops/`, `mcp-results/` (rewritten constantly, so the graph would be stale at once, and ops config may hold ids); `topics/` and `analytics/` (YouTube API data must be purged after 30 days by `yt_purge.py`, and a graph would keep a copy it can't reach); media files and `_to_delete/`; the ffmpeg-skill scripts (about 330,000 words that drowned everything else; its SKILL.md and references are mapped).
- **Not understood by the graph:** relationships written in plain sentences, such as "the Writer hands off to the Script Critic" or the "Skills to load" lists in the bot files. That needs graphify's AI pass over the documents, which could not run when this was built. The graph finds where things are; the bots still read the real file to learn what it says.

## Keeping it current

Run `python ops/graphify_refresh.py` (or `py`) from the project folder after changing a script, a skill, a bot file, the README or a bible file. About a minute, no tokens, safe to repeat. It rebuilds the graph, the report and `INDEX.md`. The Showrunner should run it after each approved bible change and when skills are updated. As a backstop, a Windows scheduled task in the Bots account ("Graphify weekly refresh", running `ops/graphify_weekly.cmd`) also runs it every Sunday at 3:00 AM, or at the next sign-in if the PC was off; the last run's output is in `ops/logs/graphify-refresh-last.txt`.

Don't use `graphify update` for this: it works, but it rewrites the report at full length (about 30 KB instead of 4 KB), which costs every bot tokens at the start of each job.

To change what is mapped, edit `.graphifyignore` and run the refresh.

## The Researcher's own graphs

The `original-research` skill builds a separate graph of each episode's source pile. Keep doing that, but from inside the pile's folder (`cd episodes/<ep>/03-sources`), so its output lands in `03-sources/graphify-out/`. Run from the project root, it would overwrite this project graph.

## Needs

`graphify` installed (`uv tool install "graphifyy[pdf]"`, from README step 7) and Python 3.10+ to refresh. The refresh script finds graphify's own Python by itself. Without graphify, bots can still use `GRAPH_REPORT.md` and the index, which are plain text.

## Taking it out

Delete the block between the markers in `AGENTS.md`, then `CLAUDE.md`, `GEMINI.md`, `graphify-out/`, `.graphifyignore`, `ops/graphify_refresh.py` and this file. Remove the line from MausBot's shared instructions if you added it.
