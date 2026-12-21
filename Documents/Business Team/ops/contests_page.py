#!/usr/bin/env python3
"""Rebuild market/radar/contests.html from contests.csv: a plain page Robert opens in his browser (no Excel needed).
Usage (from the team folder): python ops/contests_page.py   Run it after the radar updates or purges contests.csv."""
import csv, datetime, html, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC, OUT = ROOT / "market/radar/contests.csv", ROOT / "market/radar/contests.html"


def link(s):
    return re.sub(r'(https?://[^\s)]+)', r'<a href="\1" target="_blank">\1</a>', html.escape(s))


def build():
    rows = list(csv.DictReader(open(SRC, newline="", encoding="utf-8")))
    rows.sort(key=lambda r: (r["deadline"] or "9999"))
    e = lambda k, r, d="": html.escape(r[k] or d)
    tr = "".join(
        f"<tr><td><b>{e('contest', r)}</b><br><small>{e('organizer', r)}</small></td><td>{e('deadline', r, 'not known yet')}</td>"
        f"<td>{e('top_prize', r, '?')}</td><td>{e('cash_pool', r)}</td><td>{e('tool_lock', r)}</td><td>{link(r['link'])}</td>"
        f"<td><small>{e('flags', r)}</small></td></tr>" for r in rows)
    OUT.write_text(
        '<!DOCTYPE html><html><head><meta charset="utf-8"><title>Open cash contests</title><style>'
        'body{font-family:system-ui,sans-serif;background:#111;color:#ddd;margin:24px}table{border-collapse:collapse;width:100%}'
        'td,th{border-bottom:1px solid #333;padding:8px;vertical-align:top;text-align:left}th{color:#c9a86a}'
        'a{color:#8ab4f8;word-break:break-all}small{color:#999}</style></head><body><h2>Open cash contests</h2>'
        f'<p><small>From contests.csv, rebuilt {datetime.date.today().isoformat()}. Sorted by deadline. Prizes in USD.</small></p>'
        '<table><tr><th>Contest</th><th>Deadline</th><th>Top prize</th><th>Pool</th><th>Tools</th><th>Link</th><th>Notes</th></tr>'
        f'{tr}</table></body></html>', encoding="utf-8")
    return len(rows)


if __name__ == "__main__":
    n = build()
    assert OUT.exists() and OUT.read_text(encoding="utf-8").count("<tr><td>") == n, "page does not match csv"
    print(f"contests_page: {n} contests -> {OUT.relative_to(ROOT)}")
