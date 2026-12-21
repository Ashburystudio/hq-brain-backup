<!-- graphify:start -->
## Graph first (saves tokens)

`graphify-out/` is a map of this project (bot files, skills, bible, scripts). Use it before you search or open files.

1. At the start of a job, read the first 60 lines of `graphify-out/GRAPH_REPORT.md`. Never open `graph.json` or `graph.html`.
2. To find something, don't scan the folder or open files to look. Use these, in this order:
   - Search the index shards: `grep -rn -i "<word>" graphify-out/index` (PowerShell: `Select-String -Pattern "<word>" graphify-out/index/*.md`). Each line is `path:Lline | kind | name`. No search tool? Read the small map `graphify-out/INDEX.md`, then only the one shard that fits your question. Never read every shard.
   - If you can run commands: `graphify query "<question>" --budget 1500` (where something lives), `graphify explain "<name>"` (a skill, script or section, with headings and line numbers), `graphify section "<heading>"` (prints one section of a Markdown file; if it says Ambiguous, rerun with a listed `id:`), `graphify path "<A>" "<B>"` (how two things connect).
3. Read only what the index or graph pointed to. They say where to look; they are not a source of facts, and INFERRED links are guesses. To confirm something before you quote or rely on it, run one `grep -n` (or Select-String) on that file. That also gives the exact line: index lines only show where a heading or function starts, so never quote a line number from memory. Open a whole file only to edit it or to follow its logic.
   Keep tool calls low. Every file read or command can cost the owner an approval click. A where-is question takes 3 calls or fewer: one search of the index, one `grep -n` in the file it points to, then answer. Don't sweep folders, open files "to be safe", or re-read what you already have.
4. If graphify isn't installed, or two lookups in a row find nothing, use the report and the index shards with a targeted search, note it in your progress file, and move on.
5. If you changed a script, skill, bot file, README or bible file, run `python ops/graphify_refresh.py` (or `py`) before you report done (about a minute, no AI tokens). Rebuild only that way: `graphify update` rewrites the report at full length. Never edit `graphify-out/` by hand. If you can't run commands, say in your progress file that the graph is stale.
6. Never run the graphify tool on another folder from the project root; `cd` into that folder first (the Researcher's source-pile graphs belong in `episodes/<ep>/03-sources/graphify-out/`). Running it from the root overwrites this graph.

Not in the graph, so use the paths in your brief: `episodes/`, `ops/`, `topics/`, `analytics/`, `mcp-results/`, media files, and the ffmpeg-skill scripts (use its SKILL.md and references).
<!-- graphify:end -->
