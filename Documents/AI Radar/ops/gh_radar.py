#!/usr/bin/env python3
"""Discover fast-rising AI repositories on GitHub via the public REST API (no cloning).

Reads optional GITHUB_TOKEN from env (increases rate limit from 60 to 5000 req/hr; never prints token).

Usage:
  python ops/gh_radar.py "mcp server" [--days 14] [--min-stars 100] [--limit 15] [--json]
  python ops/gh_radar.py --self-test
Stdlib only.
"""
import argparse
import datetime
import json
import os
import sys
import urllib.parse
import urllib.request

API = "https://api.github.com/search/repositories"


def github_get(url, token="", fixture=None):
    if fixture is not None:
        return fixture
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "AIRadarBot/1.0",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def search_repos(query, days=14, min_stars=100, limit=15, token="", fixture=None, today_date=None):
    ref = today_date or datetime.date.today()
    since = (ref - datetime.timedelta(days=days)).isoformat()
    q = f"{query} created:>={since} stars:>={min_stars} archived:false fork:false"
    params = urllib.parse.urlencode({"q": q, "sort": "stars", "order": "desc", "per_page": min(limit, 50)})
    data = github_get(f"{API}?{params}", token=token, fixture=fixture)
    rows = []
    for it in data.get("items", [])[:limit]:
        if it.get("archived") or it.get("fork"):
            continue
        lic = (it.get("license") or {}).get("spdx_id") or "NONE"
        rows.append({
            "full_name": it.get("full_name", ""),
            "stars": int(it.get("stargazers_count", 0)),
            "language": it.get("language") or "—",
            "license": lic,
            "created": (it.get("created_at") or "")[:10],
            "pushed": (it.get("pushed_at") or "")[:10],
            "description": (it.get("description") or "").replace("|", "/").strip(),
            "url": it.get("html_url", ""),
            "retrieved": ref.isoformat(),
        })
    return rows


def format_markdown(rows):
    lines = [
        "| Repo | Stars | Lang | License | Created | Pushed | Description | URL |",
        "|---|---:|---|---|---|---|---|---|",
    ]
    for r in rows:
        lines.append(
            f"| {r['full_name']} | {r['stars']:,} | {r['language']} | {r['license']} | "
            f"{r['created']} | {r['pushed']} | {r['description']} | {r['url']} |"
        )
    return "\n".join(lines)


def self_test():
    today = datetime.date(2026, 12, 9)
    fixture = {
        "items": [
            {
                "full_name": "example/mcp-research-helper",
                "stargazers_count": 1420,
                "language": "Python",
                "license": {"spdx_id": "MIT"},
                "created_at": "2026-12-01T10:00:00Z",
                "pushed_at": "2026-12-08T18:00:00Z",
                "description": "Read-only MCP server for structured doc search",
                "html_url": "https://github.com/example/mcp-research-helper",
                "archived": False,
                "fork": False,
            },
            {
                "full_name": "example/archived-noise",
                "stargazers_count": 9000,
                "language": "Python",
                "license": {"spdx_id": "MIT"},
                "created_at": "2026-12-02T10:00:00Z",
                "pushed_at": "2026-12-03T10:00:00Z",
                "description": "Should be excluded",
                "html_url": "https://github.com/example/archived-noise",
                "archived": True,
                "fork": False,
            },
        ]
    }
    rows = search_repos("mcp server", days=14, min_stars=100, limit=15, fixture=fixture, today_date=today)
    assert len(rows) == 1, f"expected 1 active repo, got {len(rows)}"
    assert rows[0]["full_name"] == "example/mcp-research-helper"
    assert rows[0]["license"] == "MIT"
    md = format_markdown(rows)
    assert "example/mcp-research-helper" in md and "1,420" in md
    print("gh_radar self-test: OK (1 active repo returned, archived excluded, markdown table valid)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("query", nargs="?", help="GitHub search query")
    ap.add_argument("--days", type=int, default=14)
    ap.add_argument("--min-stars", type=int, default=100)
    ap.add_argument("--limit", type=int, default=15)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        self_test()
        return
    if not a.query:
        ap.error("pass a query or --self-test")
    token = (os.environ.get("GITHUB_TOKEN") or "").strip()
    rows = search_repos(a.query, days=a.days, min_stars=a.min_stars, limit=a.limit, token=token)
    if a.json:
        print(json.dumps(rows, indent=2, ensure_ascii=False))
        return
    print(format_markdown(rows))


if __name__ == "__main__":
    main()
