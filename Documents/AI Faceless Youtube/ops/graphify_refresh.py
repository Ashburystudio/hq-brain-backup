#!/usr/bin/env python3
"""Rebuild the project knowledge graph in graphify-out/. Local only: no AI model, no tokens, no network.

Maps code (AST) and Markdown (headings, links, references between docs and scripts).
What is mapped is controlled by .graphifyignore in the project root.

Run from anywhere:   python ops/graphify_refresh.py
Takes about a minute. Safe to re-run. Exit code 0 = graph rebuilt (or another rebuild is already running).
"""
import json, os, subprocess, sys, time, collections, shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOCK = ROOT / "graphify-out" / ".refresh.lock"
MIN_COMMUNITY = 25          # keeps GRAPH_REPORT.md short; every node is still in graph.json


DROP_SECTIONS = ("Community Hubs", "Import Cycles", "Suggested Questions")


def compact_report(text):
    """Keep GRAPH_REPORT.md short enough to read at the start of a job: drop the long navigation lists."""
    head, *secs = text.split("\n## ")
    keep = [s for s in secs if not s.startswith(DROP_SECTIONS)]
    return "\n## ".join([head] + keep)


def write_index(G, out):
    """graphify-out/INDEX.md is a small map. The one-line-per-item entries (headings, scripts, functions, file
    descriptions) live in graphify-out/index/*.md shards of about 9 KB or less, so any bot on any engine can grep
    them, or read the map and then one shard, with or without the graphify command."""
    import re
    kinds = {"document": "doc", "code": "code", "rationale": "about"}
    rows = {}
    for n, d in G.nodes(data=True):
        sf, ft = d.get("source_file"), d.get("file_type")
        label = " ".join(str(d.get("label", "")).split())
        if not sf or ft not in kinds or not label:
            continue
        if ft == "code" and label.startswith("_") and not label.startswith("__"):
            continue                                   # private helpers
        m = re.match(r"L(\d+)", str(d.get("source_location", "")))
        key = (sf, int(m.group(1)) if m else 0, kinds[ft], label[:110])
        rows[key] = max(rows.get(key, 0), G.degree(n))

    MAX = 9000                                          # target shard size in bytes

    def group(sf):
        p = sf.split("/")
        if len(p) > 2 and p[0] == ".claude" and p[1] == "skills":
            return "skill-" + p[2]
        return "root" if len(p) == 1 else (p[0].lstrip(".") or "misc")

    def line(k):
        return f"{k[0]}:L{k[1]} | {k[2]} | {k[3]}\n"

    groups = {}
    for key in sorted(rows):
        groups.setdefault(group(key[0]), []).append(key)
    shards = []                                         # (file name, [keys])
    for g in sorted(groups):
        chunks, cur, size = [], [], 0
        for key in groups[g]:
            n_bytes = len(line(key).encode("utf-8"))
            if cur and ((size + n_bytes > MAX and key[0] != cur[-1][0]) or size + n_bytes > MAX * 1.6):
                chunks.append(cur)
                cur, size = [], 0                       # break at a file boundary when possible
            cur.append(key)
            size += n_bytes
        if cur:
            chunks.append(cur)
        for i, c in enumerate(chunks, 1):
            shards.append((f"{g}.md" if len(chunks) == 1 else f"{g}-{i}.md", c))

    idx = out / "index"
    idx.mkdir(exist_ok=True)
    live = {name for name, _ in shards}
    for old in idx.glob("*.md"):
        if old.name not in live:                        # stale shard from an earlier build
            try:
                old.unlink()
            except OSError:
                old.write_text("# retired shard, ignore\n", encoding="utf-8")

    maprows = []
    for name, keys in shards:
        (idx / name).write_text("".join(line(k) for k in keys), encoding="utf-8")
        files = sorted({k[0] for k in keys})
        names, seen = [], set()
        for k in sorted(keys, key=lambda k: -rows[k]):
            if k[3] == k[0].rsplit("/", 1)[-1] or k[3].lower() in seen:
                continue                                # skip bare file labels and repeats
            seen.add(k[3].lower())
            names.append(k[3][:22])
            if len(names) == 5:
                break
        first, last = files[0].rsplit("/", 1)[-1], files[-1].rsplit("/", 1)[-1]
        multi = bool(re.search(r"-\d+\.md$", name))
        span = f"{first}..{last}; " if multi and first != last else ""
        maprows.append(f"index/{name} | {len(keys)} | {span}{', '.join(names)}"[:130])

    head = ["# Project index map. Entries live in graphify-out/index/ shards (about 9 KB or less each): path:Lline | kind | name.",
            '# Find something: grep -rn -i "<word>" graphify-out/index    (PowerShell: Select-String -Pattern "<word>" graphify-out/index/*.md)',
            "# No search tool? Pick the shard below that matches your question and read only that one. Never open every shard.",
            "# Then read only the lines an entry points to. Line numbers are where a heading or function STARTS; for an exact line, grep -n the file.",
            "# Generated by ops/graphify_refresh.py; do not edit.",
            "# shard | entries | what is in it"]
    (out / "INDEX.md").write_text("\n".join(head + maprows) + "\n", encoding="utf-8")
    return len(rows), len(shards)


def find_graphify_python():
    """Return an interpreter that can import graphify (None if it is already importable here)."""
    try:
        import graphify  # noqa: F401
        return None
    except ImportError:
        pass
    cands = []
    exe = shutil.which("graphify")
    if exe:
        base = Path(exe).resolve().parent
        cands += [base.parent / "Scripts" / "python.exe", base.parent / "bin" / "python", base / "python.exe"]
    try:
        d = subprocess.run(["uv", "tool", "dir"], capture_output=True, text=True, timeout=20).stdout.strip()
        if d:
            cands += [Path(d) / "graphifyy" / "Scripts" / "python.exe", Path(d) / "graphifyy" / "bin" / "python"]
    except Exception:
        pass
    appdata = os.environ.get("APPDATA")
    if appdata:
        cands.append(Path(appdata) / "uv" / "tools" / "graphifyy" / "Scripts" / "python.exe")
    cands.append(Path.home() / ".local" / "share" / "uv" / "tools" / "graphifyy" / "bin" / "python")
    for c in cands:
        if c.is_file():
            return str(c)
    sys.exit('graphify is not installed. Run once:  uv tool install "graphifyy[pdf]"   then re-run this script.')


def main():
    py = find_graphify_python()
    if py:                                    # re-run under graphify's own interpreter
        sys.exit(subprocess.call([py, str(Path(__file__).resolve())] + sys.argv[1:]))

    os.chdir(ROOT)
    (ROOT / "graphify-out").mkdir(exist_ok=True)
    if LOCK.exists() and LOCK.read_text(errors="ignore").startswith("running") and time.time() - LOCK.stat().st_mtime < 600:
        print("Another graph refresh is running (started less than 10 minutes ago); skipping.")
        return 0
    LOCK.write_text("running " + str(os.getpid()))
    t0 = time.time()
    try:
        from graphify.detect import detect
        from graphify.extract import extract
        from graphify.build import build_from_json
        from graphify.cluster import cluster, score_all
        from graphify.analyze import god_nodes, surprising_connections, suggest_questions
        from graphify.report import generate
        from graphify.export import to_json
        from graphify.paths import out_path
        from graphify.watch import _read_build_excludes, _read_build_gitignore

        det = detect(ROOT, extra_excludes=_read_build_excludes(out_path()), gitignore=_read_build_gitignore(out_path()))
        f = det["files"]
        paths = [Path(p) for p in f.get("code", [])] + \
                [Path(p) for p in f.get("document", []) if str(p).lower().endswith((".md", ".mdx"))]
        print(f"Mapping {len(paths)} files (code + Markdown)...")
        ext = extract(paths, cache_root=ROOT, root=ROOT)
        G = build_from_json(ext, root=str(ROOT), directed=False)
        if G.number_of_nodes() == 0:
            print("ERROR: extraction produced an empty graph; leaving the existing graph untouched.")
            return 1
        comms = cluster(G)
        coh = score_all(G, comms)

        labels = {}                           # readable names without an AI model: folder + best-connected node
        for cid, members in comms.items():
            dirs = collections.Counter()
            for n in members:
                sf = str(G.nodes[n].get("source_file", "") or "")
                parts = sf.split("/")
                if parts[0] == ".claude" and len(parts) > 2:
                    dirs["skill:" + parts[2]] += 1
                elif len(parts) > 1:
                    dirs[parts[0]] += 1
                elif sf:
                    dirs["(root)"] += 1
            top_dir = dirs.most_common(1)[0][0] if dirs else "misc"
            top_node = max(members, key=lambda n: G.degree(n))
            labels[cid] = f"{top_dir} - {G.nodes[top_node].get('label', top_node)}"[:70]

        gods = god_nodes(G)
        surprises = surprising_connections(G, comms)
        questions = suggest_questions(G, comms, labels)
        out = ROOT / "graphify-out"
        to_json(G, comms, str(out / "graph.json"), force=True)      # full rebuild, so shrinking is legitimate
        report = generate(G, comms, coh, labels, gods, surprises, det, {"input": 0, "output": 0}, str(ROOT),
                          suggested_questions=questions, min_community_size=MIN_COMMUNITY)
        report = compact_report(report)
        (out / "GRAPH_REPORT.md").write_text(report, encoding="utf-8")
        (out / ".graphify_analysis.json").write_text(json.dumps({
            "communities": {str(k): v for k, v in comms.items()}, "cohesion": {str(k): v for k, v in coh.items()},
            "gods": gods, "surprises": surprises, "questions": questions}, indent=2, ensure_ascii=False), encoding="utf-8")
        (out / ".graphify_labels.json").write_text(json.dumps({str(k): v for k, v in labels.items()}, indent=2), encoding="utf-8")
        (out / ".graphify_root").write_text(str(ROOT), encoding="utf-8")
        n_index, n_shards = write_index(G, out)
        try:                                   # keep the clickable graph.html (for you, not the bots) in step with graph.json
            subprocess.run([sys.executable, "-m", "graphify", "export", "html", "--graph", str(out / "graph.json")],
                           capture_output=True, timeout=120, cwd=str(ROOT))
        except Exception as e:
            print("graph.html not refreshed:", e)
        print(f"Done in {time.time()-t0:.0f}s: {G.number_of_nodes()} nodes, {G.number_of_edges()} edges, "
              f"{len(comms)} communities. Report: graphify-out/GRAPH_REPORT.md ({len(report)//1024} KB); "
              f"index: graphify-out/INDEX.md map + {n_shards} shards ({n_index} entries)")
        return 0
    finally:
        try:
            LOCK.write_text("done")          # marked done instead of deleted, so it also works where deleting is blocked
        except OSError:
            pass


if __name__ == "__main__":
    sys.exit(main())
