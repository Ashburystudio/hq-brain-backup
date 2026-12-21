#!/usr/bin/env python3
"""Private local Director Review Board server for Content Factory films.

Serves cut videos with HTTP Range support (`-1f`/`+1f` frame-accurate scrubbing),
timeline comment pins, "Comment at m:ss.s", and Like / Needs work / Dislike verdicts
saved locally to `<project_dir>/review/notes.json`. Python 3.10+ stdlib only.

Usage:
  py ops/review_board.py <project_dir> [--host 127.0.0.1] [--port 8765] [--lan]
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import socket
import uuid
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import unquote, urlparse

VALID_VERDICTS = {"like", "needs_work", "dislike", ""}

HTML_PAGE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Director Review Board</title>
<style>
  :root {
    --bg: #0c0e12; --card: #151922; --panel: #1c222e; --border: #2a3244;
    --text: #eef2f8; --muted: #93a0b8; --accent: #5ea1ff;
    --good: #2ecc71; --warn: #f5a623; --bad: #e74c3c;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    background: var(--bg); color: var(--text); line-height: 1.45;
  }
  header {
    padding: 16px 20px; border-bottom: 1px solid var(--border);
    display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 10px;
    background: #101319; position: sticky; top: 0; z-index: 20;
  }
  header h1 { margin: 0; font-size: 1.15rem; letter-spacing: 0.02em; }
  .sub { color: var(--muted); font-size: 0.85rem; }
  main { max-width: 1040px; margin: 20px auto; padding: 0 14px 60px; display: grid; gap: 22px; }
  .cut-card {
    background: var(--card); border: 1px solid var(--border); border-radius: 12px;
    overflow: hidden; box-shadow: 0 8px 28px rgba(0,0,0,0.35);
  }
  .cut-head {
    padding: 14px 18px; border-bottom: 1px solid var(--border);
    display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 10px;
  }
  .cut-title { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; }
  .badge {
    background: var(--panel); border: 1px solid var(--border); border-radius: 6px;
    padding: 3px 9px; font-size: 0.8rem; font-weight: 600;
  }
  .verdicts { display: flex; gap: 6px; flex-wrap: wrap; }
  button {
    background: var(--panel); color: var(--text); border: 1px solid var(--border);
    border-radius: 7px; padding: 7px 11px; font-size: 0.85rem; cursor: pointer;
    transition: border-color .15s, background .15s;
  }
  button:hover { border-color: var(--accent); }
  button.primary { background: #1e4b8f; border-color: #3f7de0; font-weight: 600; }
  button.v-like.active { background: rgba(46,204,113,0.18); border-color: var(--good); color: #9cf5be; }
  button.v-needs_work.active { background: rgba(245,166,35,0.2); border-color: var(--warn); color: #ffd48a; }
  button.v-dislike.active { background: rgba(231,76,60,0.2); border-color: var(--bad); color: #ffaaa1; }
  .notes-grid {
    padding: 12px 18px; display: grid; gap: 8px; background: #12161f;
    border-bottom: 1px solid var(--border); font-size: 0.88rem;
  }
  .unchecked {
    background: rgba(245,166,35,0.1); border-left: 3px solid var(--warn);
    padding: 6px 10px; border-radius: 4px; color: #ffe0a8;
  }
  .player-wrap { padding: 14px 18px; display: grid; gap: 10px; }
  video { width: 100%; max-height: 62vh; background: #000; border-radius: 8px; display: block; }
  .timeline {
    position: relative; height: 18px; background: var(--panel); border-radius: 9px;
    border: 1px solid var(--border); cursor: pointer;
  }
  .pin {
    position: absolute; top: 2px; width: 10px; height: 12px; margin-left: -5px;
    border-radius: 3px; background: var(--warn); border: 1px solid #000; cursor: pointer;
  }
  .pin.resolved { background: var(--good); opacity: 0.7; }
  .controls {
    display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 8px;
  }
  .ctrl-group { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; }
  .tc-readout { font-family: ui-monospace, Consolas, monospace; font-size: 0.9rem; padding: 0 6px; }
  .shot-pill { font-size: 0.8rem; color: var(--accent); background: rgba(94,161,255,0.1); padding: 4px 8px; border-radius: 6px; }
  .composer {
    margin-top: 4px; padding: 12px; background: var(--panel); border: 1px solid var(--border);
    border-radius: 8px; display: grid; gap: 8px;
  }
  .composer-top { display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px; }
  textarea {
    width: 100%; min-height: 62px; background: #0e1218; color: var(--text);
    border: 1px solid var(--border); border-radius: 7px; padding: 9px; font: inherit; resize: vertical;
  }
  .comments { padding: 0 18px 18px; display: grid; gap: 8px; }
  .comment-item {
    display: grid; grid-template-columns: auto 1fr auto; gap: 10px; align-items: start;
    background: var(--panel); border: 1px solid var(--border); border-radius: 8px; padding: 10px 12px;
  }
  .comment-item.resolved { opacity: 0.62; }
  .tc-btn { font-family: ui-monospace, Consolas, monospace; color: var(--accent); font-weight: 700; }
  .meta-line { font-size: 0.78rem; color: var(--muted); margin-top: 3px; }
  .empty { text-align: center; color: var(--muted); padding: 40px 20px; border: 1px dashed var(--border); border-radius: 12px; }
</style>
</head>
<body>
<header>
  <div>
    <h1 id="project-title">Director Review Board</h1>
    <div class="sub">Shortcuts: Space (Play/Pause) · , (-1f) · . (+1f) · Use phone keyboard mic for voice notes</div>
  </div>
  <button onclick="loadState()">Refresh Cuts</button>
</header>
<main id="board"><div class="empty">Loading cuts...</div></main>

<script>
let STATE = { title: "Director Review Board", cuts: [], comments: [] };
let ACTIVE_VIDEO = null;
const SpeechRec = window.SpeechRecognition || window.webkitSpeechRecognition || null;

function fmtTC(sec) {
  const s = Math.max(0, Number(sec) || 0);
  const m = Math.floor(s / 60);
  const r = (s - m * 60).toFixed(1).padStart(4, "0");
  return `${m}:${r}`;
}

function findSegment(segments, frame) {
  if (!segments || !segments.length) return null;
  for (const seg of segments) {
    if (frame >= seg.timeline_start_frame && frame < seg.timeline_end_frame) return seg;
  }
  return segments[segments.length - 1];
}

async function postJSON(url, payload) {
  const res = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  if (!res.ok) throw new Error(await res.text());
  return res.json();
}

async function loadState() {
  const res = await fetch("/api/state");
  STATE = await res.json();
  document.getElementById("project-title").textContent = `${STATE.title} — Review Board`;
  renderBoard();
}

function renderBoard() {
  const board = document.getElementById("board");
  board.innerHTML = "";
  if (!STATE.cuts.length) {
    board.innerHTML = `<div class="empty">No rendered cuts yet. Run <code>py ops/edl_render.py render &lt;project_dir&gt; --cut v01</code>.</div>`;
    return;
  }

  for (const cut of STATE.cuts) {
    const fps = Number(cut.fps || 24);
    const cutComments = STATE.comments.filter(c => c.cut_id === cut.cut_id);
    const card = document.createElement("section");
    card.className = "cut-card";
    card.innerHTML = `
      <div class="cut-head">
        <div class="cut-title">
          <strong>Cut ${cut.cut_id}</strong>
          <span class="badge">${fmtTC(cut.total_duration_s)} · ${fps} fps · ${cut.total_frames}f</span>
          <span class="sub">${cut.created_at || ""}</span>
        </div>
        <div class="verdicts">
          ${["like", "needs_work", "dislike"].map(v => {
            const label = v === "like" ? "Like" : v === "needs_work" ? "Needs work" : "Dislike";
            const active = cut.verdict === v ? "active" : "";
            return `<button class="v-${v} ${active}" data-verdict="${v}">${label}</button>`;
          }).join("")}
        </div>
      </div>
      <div class="notes-grid">
        <div><strong>What changed:</strong> ${escapeHtml(cut.note || "No changelog note.")}</div>
        ${cut.unchecked ? `<div class="unchecked"><strong>What I did not check:</strong> ${escapeHtml(cut.unchecked)}</div>` : ""}
      </div>
      <div class="player-wrap">
        <video controls preload="metadata" playsinline src="/cuts/${encodeURIComponent(cut.video)}"></video>
        <div class="timeline" title="Click timeline to seek"></div>
        <div class="controls">
          <div class="ctrl-group">
            <button data-act="play">Play / Pause</button>
            <button data-act="s-1">-1s</button>
            <button data-act="f-1">-1f</button>
            <button data-act="f+1">+1f</button>
            <button data-act="s+1">+1s</button>
            <span class="tc-readout">0:00.0 (f0)</span>
          </div>
          <div class="ctrl-group">
            <span class="shot-pill">—</span>
            <button class="primary" data-act="pin">Comment at 0:00.0</button>
          </div>
        </div>
        <div class="composer">
          <div class="composer-top">
            <span class="sub">Target: <strong class="comp-tc">0:00.0 (f0)</strong></span>
            <div class="ctrl-group">
              ${SpeechRec ? `<button type="button" data-act="dictate">Dictate</button>` : ""}
              <button type="button" class="primary" data-act="submit">Save Note</button>
            </div>
          </div>
          <textarea placeholder="Describe what needs fixing at this exact frame..."></textarea>
        </div>
      </div>
      <div class="comments"></div>
    `;

    const video = card.querySelector("video");
    const tcReadout = card.querySelector(".tc-readout");
    const shotPill = card.querySelector(".shot-pill");
    const pinBtn = card.querySelector('[data-act="pin"]');
    const compTc = card.querySelector(".comp-tc");
    const textarea = card.querySelector("textarea");
    const timeline = card.querySelector(".timeline");
    const commentsBox = card.querySelector(".comments");

    let pinnedTime = 0;
    let pinnedFrame = 0;

    function syncReadout(lockPin = false) {
      const t = video.currentTime || 0;
      const f = Math.max(0, Math.round(t * fps));
      const tc = fmtTC(t);
      tcReadout.textContent = `${tc} (f${f})`;
      pinBtn.textContent = `Comment at ${tc}`;
      const seg = findSegment(cut.segments, f);
      if (seg) {
        const srcOff = f - seg.timeline_start_frame;
        shotPill.textContent = `${seg.id} · ${seg.label} (src f${seg.source_start_frame + srcOff})`;
      }
      if (lockPin) {
        pinnedTime = t;
        pinnedFrame = f;
        compTc.textContent = `${tc} (f${f})`;
      }
    }

    video.addEventListener("play", () => { ACTIVE_VIDEO = { video, fps }; });
    video.addEventListener("click", () => { ACTIVE_VIDEO = { video, fps }; });
    video.addEventListener("timeupdate", () => syncReadout(false));
    video.addEventListener("seeked", () => syncReadout(false));
    video.addEventListener("loadedmetadata", () => syncReadout(true));

    card.querySelectorAll("[data-verdict]").forEach(btn => {
      btn.addEventListener("click", async () => {
        const next = cut.verdict === btn.dataset.verdict ? "" : btn.dataset.verdict;
        await postJSON("/api/verdict", { cut_id: cut.cut_id, verdict: next });
        await loadState();
      });
    });

    card.querySelector('[data-act="play"]').addEventListener("click", () => {
      ACTIVE_VIDEO = { video, fps };
      if (video.paused) video.play(); else video.pause();
    });
    card.querySelector('[data-act="f-1"]').addEventListener("click", () => {
      video.pause();
      video.currentTime = Math.max(0, (video.currentTime || 0) - 1 / fps);
      syncReadout(true);
    });
    card.querySelector('[data-act="f+1"]').addEventListener("click", () => {
      video.pause();
      video.currentTime = Math.min(video.duration || 9999, (video.currentTime || 0) + 1 / fps);
      syncReadout(true);
    });
    card.querySelector('[data-act="s-1"]').addEventListener("click", () => {
      video.currentTime = Math.max(0, (video.currentTime || 0) - 1);
      syncReadout(true);
    });
    card.querySelector('[data-act="s+1"]').addEventListener("click", () => {
      video.currentTime = Math.min(video.duration || 9999, (video.currentTime || 0) + 1);
      syncReadout(true);
    });
    pinBtn.addEventListener("click", () => {
      video.pause();
      syncReadout(true);
      textarea.focus();
    });

    const dictBtn = card.querySelector('[data-act="dictate"]');
    if (dictBtn && SpeechRec) {
      dictBtn.addEventListener("click", () => {
        video.pause();
        syncReadout(true);
        const rec = new SpeechRec();
        rec.lang = "en-US";
        dictBtn.textContent = "Listening...";
        rec.onresult = ev => {
          const text = ev.results[0][0].transcript;
          textarea.value = (textarea.value ? textarea.value + " " : "") + text;
        };
        rec.onend = () => { dictBtn.textContent = "Dictate"; };
        rec.onerror = () => { dictBtn.textContent = "Dictate"; };
        rec.start();
      });
    }

    card.querySelector('[data-act="submit"]').addEventListener("click", async () => {
      const text = textarea.value.trim();
      if (!text) return;
      await postJSON("/api/comments", {
        cut_id: cut.cut_id,
        time_s: Number(pinnedTime.toFixed(3)),
        frame: pinnedFrame,
        text,
      });
      await loadState();
    });

    timeline.addEventListener("click", ev => {
      if (ev.target.classList.contains("pin")) return;
      const rect = timeline.getBoundingClientRect();
      const ratio = Math.min(1, Math.max(0, (ev.clientX - rect.left) / rect.width));
      video.pause();
      video.currentTime = ratio * (cut.total_duration_s || video.duration || 0);
      syncReadout(true);
    });

    const dur = Math.max(0.1, Number(cut.total_duration_s || 1));
    for (const c of cutComments) {
      const pct = Math.min(99, Math.max(1, (Number(c.time_s) / dur) * 100));
      const pin = document.createElement("div");
      pin.className = `pin ${c.resolved ? "resolved" : ""}`;
      pin.style.left = `${pct}%`;
      pin.title = `${c.timecode}: ${c.text}`;
      pin.addEventListener("click", ev => {
        ev.stopPropagation();
        video.pause();
        video.currentTime = Number(c.time_s);
        syncReadout(true);
      });
      timeline.appendChild(pin);

      const seg = findSegment(cut.segments, Number(c.frame || 0));
      const mapHint = seg
        ? `${seg.id} (${seg.label}) · ${seg.source_take} @ f${seg.source_start_frame + Math.max(0, Number(c.frame || 0) - seg.timeline_start_frame)}`
        : "";
      const row = document.createElement("div");
      row.className = `comment-item ${c.resolved ? "resolved" : ""}`;
      row.innerHTML = `
        <button class="tc-btn">${escapeHtml(c.timecode)}</button>
        <div>
          <div>${escapeHtml(c.text)}</div>
          <div class="meta-line">${escapeHtml(mapHint)} · f${c.frame}</div>
        </div>
        <label class="sub"><input type="checkbox" ${c.resolved ? "checked" : ""}> Fixed</label>
      `;
      row.querySelector(".tc-btn").addEventListener("click", () => {
        video.pause();
        video.currentTime = Number(c.time_s);
        syncReadout(true);
        video.scrollIntoView({ behavior: "smooth", block: "center" });
      });
      row.querySelector("input").addEventListener("change", async ev => {
        await postJSON("/api/comments/resolve", { comment_id: c.id, resolved: ev.target.checked });
        await loadState();
      });
      commentsBox.appendChild(row);
    }

    board.appendChild(card);
  }
}

function escapeHtml(str) {
  return String(str).replace(/[&<>"']/g, ch => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", "\"": "&quot;", "'": "&#39;"
  }[ch]));
}

document.addEventListener("keydown", ev => {
  const tag = (ev.target && ev.target.tagName) || "";
  if (tag === "TEXTAREA" || tag === "INPUT" || !ACTIVE_VIDEO) return;
  const { video, fps } = ACTIVE_VIDEO;
  if (ev.code === "Space") {
    ev.preventDefault();
    if (video.paused) video.play(); else video.pause();
  } else if (ev.key === ",") {
    ev.preventDefault();
    video.pause();
    video.currentTime = Math.max(0, (video.currentTime || 0) - 1 / fps);
  } else if (ev.key === ".") {
    ev.preventDefault();
    video.pause();
    video.currentTime = Math.min(video.duration || 9999, (video.currentTime || 0) + 1 / fps);
  }
});

loadState();
</script>
</body>
</html>
"""


def utc_now_iso() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()


def format_timecode(seconds: float) -> str:
    s = max(0.0, float(seconds))
    mins = int(s // 60)
    rem = s - (mins * 60)
    return f"{mins}:{rem:04.1f}"


def atomic_write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def detect_lan_ip() -> str:
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("8.8.8.8", 80))
            return s.getsockname()[0]
    except OSError:
        return "127.0.0.1"


class ReviewBoardServer(ThreadingHTTPServer):
    def __init__(self, server_address: tuple[str, int], project_dir: Path) -> None:
        self.project_dir = project_dir.resolve()
        self.review_dir = self.project_dir / "review"
        self.cuts_dir = self.review_dir / "cuts"
        self.notes_path = self.review_dir / "notes.json"
        self.cuts_dir.mkdir(parents=True, exist_ok=True)
        super().__init__(server_address, ReviewBoardHandler)

    def load_notes(self) -> dict[str, Any]:
        if self.notes_path.exists():
            data = json.loads(self.notes_path.read_text(encoding="utf-8"))
        else:
            data = {"title": self.project_dir.name, "cuts": {}, "comments": []}
        data.setdefault("title", self.project_dir.name)
        data.setdefault("cuts", {})
        data.setdefault("comments", [])
        return data

    def build_state_payload(self) -> dict[str, Any]:
        notes = self.load_notes()
        cuts_list: list[dict[str, Any]] = []
        for cid, meta in notes["cuts"].items():
            entry = dict(meta)
            entry.setdefault("cut_id", cid)
            mpath = (self.cuts_dir / meta.get("manifest", f"cut_{cid}.manifest.json")).resolve()
            if mpath.parent == self.cuts_dir.resolve() and mpath.exists():
                manifest = json.loads(mpath.read_text(encoding="utf-8"))
                entry["segments"] = manifest.get("segments", [])
            else:
                entry["segments"] = []
            cuts_list.append(entry)

        cuts_list.sort(key=lambda x: x.get("created_at", ""), reverse=True)
        return {
            "title": notes["title"],
            "cuts": cuts_list,
            "comments": notes["comments"],
        }


class ReviewBoardHandler(BaseHTTPRequestHandler):
    server: ReviewBoardServer

    def log_message(self, format: str, *args: Any) -> None:  # noqa: A002
        return

    def send_json(self, status: int, payload: Any) -> None:
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def read_json_body(self) -> dict[str, Any]:
        length = int(self.headers.get("Content-Length", "0") or 0)
        if length <= 0 or length > 1_048_576:
            raise ValueError("Invalid request body size.")
        raw = self.rfile.read(length)
        data = json.loads(raw.decode("utf-8"))
        if not isinstance(data, dict):
            raise ValueError("JSON payload must be an object.")
        return data

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        path = parsed.path

        if path == "/":
            body = HTML_PAGE.encode("utf-8")
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        if path == "/api/state":
            self.send_json(HTTPStatus.OK, self.server.build_state_payload())
            return

        if path.startswith("/cuts/"):
            self.serve_cut_file(unquote(path[len("/cuts/"):]))
            return

        self.send_json(HTTPStatus.NOT_FOUND, {"error": "Not found"})

    def serve_cut_file(self, filename: str) -> None:
        if not filename or "/" in filename or "\\" in filename or ".." in filename:
            self.send_json(HTTPStatus.FORBIDDEN, {"error": "Forbidden path"})
            return

        cuts_root = self.server.cuts_dir.resolve()
        target = (cuts_root / filename).resolve()
        if target.parent != cuts_root or not target.is_file():
            self.send_json(HTTPStatus.NOT_FOUND, {"error": "Cut file not found"})
            return

        file_size = target.stat().st_size
        ctype = "video/mp4" if target.suffix.lower() == ".mp4" else "application/octet-stream"
        range_hdr = self.headers.get("Range")

        start, end = 0, file_size - 1
        status = HTTPStatus.OK

        if range_hdr and range_hdr.startswith("bytes="):
            m = re.match(r"bytes=(\d*)-(\d*)", range_hdr.strip())
            if not m or (m.group(1) == "" and m.group(2) == ""):
                self.send_response(HTTPStatus.REQUESTED_RANGE_NOT_SATISFIABLE)
                self.send_header("Content-Range", f"bytes */{file_size}")
                self.end_headers()
                return
            if m.group(1) == "":
                suffix_len = int(m.group(2))
                start = max(0, file_size - suffix_len)
            else:
                start = int(m.group(1))
                if m.group(2) != "":
                    end = min(file_size - 1, int(m.group(2)))
            if start > end or start >= file_size:
                self.send_response(HTTPStatus.REQUESTED_RANGE_NOT_SATISFIABLE)
                self.send_header("Content-Range", f"bytes */{file_size}")
                self.end_headers()
                return
            status = HTTPStatus.PARTIAL_CONTENT

        length = (end - start) + 1
        try:
            self.send_response(status)
            self.send_header("Content-Type", ctype)
            self.send_header("Accept-Ranges", "bytes")
            self.send_header("Content-Length", str(length))
            if status == HTTPStatus.PARTIAL_CONTENT:
                self.send_header("Content-Range", f"bytes {start}-{end}/{file_size}")
            self.end_headers()

            with target.open("rb") as fh:
                fh.seek(start)
                remaining = length
                while remaining > 0:
                    chunk = fh.read(min(65536, remaining))
                    if not chunk:
                        break
                    self.wfile.write(chunk)
                    remaining -= len(chunk)
        except (BrokenPipeError, ConnectionResetError):
            return

    def do_POST(self) -> None:
        path = urlparse(self.path).path
        try:
            body = self.read_json_body()
        except Exception as exc:  # noqa: BLE001
            self.send_json(HTTPStatus.BAD_REQUEST, {"error": str(exc)})
            return

        notes = self.server.load_notes()

        if path == "/api/comments":
            cut_id = str(body.get("cut_id", "")).strip()
            text = str(body.get("text", "")).strip()
            if not cut_id or not text:
                self.send_json(HTTPStatus.BAD_REQUEST, {"error": "cut_id and text are required."})
                return
            time_s = max(0.0, float(body.get("time_s", 0.0)))
            frame = max(0, int(body.get("frame", 0)))
            comment = {
                "id": f"c_{uuid.uuid4().hex[:8]}",
                "cut_id": cut_id,
                "time_s": round(time_s, 3),
                "timecode": format_timecode(time_s),
                "frame": frame,
                "text": text,
                "created_at": utc_now_iso(),
                "resolved": False,
            }
            notes["comments"].append(comment)
            atomic_write_json(self.server.notes_path, notes)
            self.send_json(HTTPStatus.CREATED, comment)
            return

        if path == "/api/comments/resolve":
            cid = str(body.get("comment_id", "")).strip()
            for c in notes["comments"]:
                if c.get("id") == cid:
                    c["resolved"] = bool(body["resolved"]) if "resolved" in body else not bool(c.get("resolved"))
                    atomic_write_json(self.server.notes_path, notes)
                    self.send_json(HTTPStatus.OK, c)
                    return
            self.send_json(HTTPStatus.NOT_FOUND, {"error": "Comment not found."})
            return

        if path == "/api/verdict":
            cut_id = str(body.get("cut_id", "")).strip()
            verdict = str(body.get("verdict", "")).strip()
            if verdict not in VALID_VERDICTS:
                self.send_json(HTTPStatus.BAD_REQUEST, {"error": "Invalid verdict."})
                return
            cut_entry = notes["cuts"].setdefault(cut_id, {"cut_id": cut_id})
            cut_entry["verdict"] = verdict
            atomic_write_json(self.server.notes_path, notes)
            self.send_json(HTTPStatus.OK, {"cut_id": cut_id, "verdict": verdict})
            return

        self.send_json(HTTPStatus.NOT_FOUND, {"error": "Not found"})


def main() -> None:
    parser = argparse.ArgumentParser(description="Start the local private Director Review Board.")
    parser.add_argument("project_dir", help="Production project directory containing review/.")
    parser.add_argument("--host", default="127.0.0.1", help="Bind host (default 127.0.0.1).")
    parser.add_argument("--port", type=int, default=8765, help="Port (default 8765).")
    parser.add_argument("--lan", action="store_true", help="Bind 0.0.0.0 for phone access over home Wi-Fi / Tailscale.")
    args = parser.parse_args()

    host = "0.0.0.0" if args.lan else args.host
    pdir = Path(args.project_dir).resolve()
    srv = ReviewBoardServer((host, args.port), pdir)

    print(f"Review Board running for: {pdir}")
    print(f"  Local URL: http://127.0.0.1:{args.port}/")
    if args.lan:
        lan_ip = detect_lan_ip()
        print(f"  LAN URL:   http://{lan_ip}:{args.port}/  (or use your private Tailscale IP)")
    print("Press Ctrl+C to stop.")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        srv.server_close()


if __name__ == "__main__":
    main()
