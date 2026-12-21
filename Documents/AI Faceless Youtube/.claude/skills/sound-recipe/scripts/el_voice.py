#!/usr/bin/env python3
"""ElevenLabs, direct (no MCP): narration, voice library, auditions, credits and sound effects.

The API key is read from the ELEVENLABS_API_KEY environment variable, or from the file
~/.elevenlabs/api_key.txt (C:\\Users\\<you>\\.elevenlabs\\api_key.txt on Windows). Never put the key in the
project folder, a script, a log or a chat. Standard library only; ffmpeg converts narration to 48 kHz WAV.

Commands
  credits                                   characters used / left this billing period
  models                                    text-to-speech models this key can use
  voices [--query Q]                        voices already in your account (usable right away)
  search [--query Q] [--gender male|female] [--age young|middle_aged|old] [--accent american|british|...]
         [--use-case narrative_story|informative_educational|...] [--language en] [--page-size 30]
         [--out FILE.json]                  search the shared Voice Library; prints owner id + voice id + preview link
  add PUBLIC_OWNER_ID VOICE_ID "Name"       add a Voice Library voice to your account (needed before using it)
  audition TEXT_FILE OUT_DIR --voices ID[,ID...] --model MODEL [voice settings]
                                            the same passage in each voice -> OUT_DIR/<voice-name>.mp3 + index.md
  narrate SCRIPT.md NARRATION_DIR --voice ID --model MODEL [--blocks B03,B07] [--pron pronunciation.md]
          [voice settings] [--dry-run] [--max-chars N]
                                            one WAV per script block (B01.wav ...), like vs_narrate.py
  sfx "description" OUT.mp3 [--seconds 3] [--influence 0.3]
                                            a generated sound effect (gap filler only; library sounds come first)
Voice settings: --stability 0.5 --similarity 0.75 --style 0.0 --speed 1.0 --no-boost (the bible locks these).

Exit codes: 0 ok · 1 a request or block failed · 2 no key / auth or permission problem · 3 not enough credits.
"""
import argparse, csv, datetime, json, os, re, subprocess, sys, time, urllib.error, urllib.parse, urllib.request

API = os.environ.get("ELEVENLABS_API_BASE", "https://api.elevenlabs.io")
HEADER = re.compile(r"^##\s+(B\d+)\s+\[")
FIELD = re.compile(r"^(NARRATION|VISUAL|MAP|QUOTE|SOURCES):\s*(.*)$")


def api_key():
    k = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    if not k:
        p = os.path.join(os.path.expanduser("~"), ".elevenlabs", "api_key.txt")
        if os.path.exists(p):
            k = open(p, encoding="utf-8").read().strip()
    if not k:
        print("error: no ElevenLabs API key. Set ELEVENLABS_API_KEY, or save the key alone in "
              "~/.elevenlabs/api_key.txt (outside the project folder).", file=sys.stderr)
        sys.exit(2)
    return k


def call(method, path, key, body=None, query=None, accept="application/json", timeout=120, tries=3):
    url = API + path + ("?" + urllib.parse.urlencode({k: v for k, v in (query or {}).items() if v not in (None, "")}) if query else "")
    data = json.dumps(body).encode() if body is not None else None
    headers = {"xi-api-key": key, "Accept": accept}
    if data is not None:
        headers["Content-Type"] = "application/json"
    for attempt in range(1, tries + 1):
        req = urllib.request.Request(url, data=data, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read(), r.headers.get("Content-Type", "")
        except urllib.error.HTTPError as e:
            msg = e.read()[:400].decode("utf-8", "replace")
            if e.code in (429, 500, 502, 503, 504) and attempt < tries:
                time.sleep(3 * attempt)
                continue
            if e.code in (401, 403):
                print(f"error: ElevenLabs refused the request (HTTP {e.code}). The key is wrong, or it lacks the "
                      f"permission this command needs. {msg}", file=sys.stderr)
                sys.exit(2)
            raise RuntimeError(f"HTTP {e.code}: {msg}")
        except (urllib.error.URLError, OSError) as e:
            if attempt < tries:
                time.sleep(3 * attempt)
                continue
            raise RuntimeError(str(e))


def jget(path, key, query=None):
    raw, _ = call("GET", path, key, query=query)
    return json.loads(raw)


def settings(a):
    return {"stability": a.stability, "similarity_boost": a.similarity, "style": a.style,
            "use_speaker_boost": not a.no_boost, "speed": a.speed}


def tts(key, voice, model, text, a, prev="", nxt=""):
    body = {"text": text, "model_id": model, "voice_settings": settings(a)}
    if prev:
        body["previous_text"] = prev[-600:]
    if nxt:
        body["next_text"] = nxt[:600]
    audio, ctype = call("POST", f"/v1/text-to-speech/{voice}", key, body, {"output_format": a.format}, accept="audio/mpeg", timeout=300)
    if "json" in ctype or len(audio) < 1000:
        raise RuntimeError(f"not audio ({ctype}): {audio[:200]!r}")
    return audio


def credits_left(key):
    s = jget("/v1/user/subscription", key)
    used, limit = int(s.get("character_count", 0)), int(s.get("character_limit", 0))
    return used, limit, limit - used


def to_wav(mp3, wav):
    try:
        r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mp3, "-ar", "48000", "-ac", "1", wav], capture_output=True, text=True)
    except FileNotFoundError:
        return False
    return r.returncode == 0 and os.path.exists(wav)


def seconds(path):
    try:
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path], capture_output=True, text=True)
        return float(r.stdout.strip())
    except (ValueError, FileNotFoundError):
        return 0.0


def narration(script):
    out, cur, field = {}, None, None
    for line in open(script, encoding="utf-8"):
        s = line.strip()
        m = HEADER.match(s)
        if m:
            cur, field = m.group(1), None
            out[cur] = ""
            continue
        f = FIELD.match(s)
        if f:
            field = f.group(1)
            if field == "NARRATION" and cur:
                out[cur] = f.group(2).strip()
            continue
        if field == "NARRATION" and cur and s and not s.startswith("#"):
            out[cur] += " " + s
    return out


def pronunciations(path):
    pairs = []
    if not path or not os.path.exists(path):
        return pairs
    for line in open(path, encoding="utf-8"):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 3 and cells[0] and cells[0].lower() != "word" and not set(cells[0]) <= set("-: "):
            pairs.append((cells[0], cells[2]))
    return sorted(pairs, key=lambda p: -len(p[0]))


def respell(text, pairs):
    for word, t in pairs:
        text = re.sub(r"(?<!\w)" + re.escape(word) + r"(?!\w)", t, text)
    return text


def slug(s):
    return re.sub(r"[^A-Za-z0-9]+", "-", s).strip("-").lower() or "voice"


# ---------------- commands ----------------

def cmd_credits(a, key):
    used, limit, left = credits_left(key)
    print(f"characters used {used:,} of {limit:,} this period · {left:,} left")


def cmd_models(a, key):
    for m in jget("/v1/models", key):
        if m.get("can_do_text_to_speech"):
            print(f"{m.get('model_id')}\t{m.get('name')}\t{(m.get('description') or '')[:90]}")


def cmd_voices(a, key):
    d = jget("/v1/voices", key)
    for v in d.get("voices", []):
        if a.query and a.query.lower() not in json.dumps(v).lower():
            continue
        lab = v.get("labels") or {}
        print(f"{v.get('voice_id')}\t{v.get('name')}\t{v.get('category', '')}\t{lab.get('gender', '')} {lab.get('age', '')} {lab.get('accent', '')}\t{v.get('preview_url', '')}")


def cmd_search(a, key):
    q = {"page_size": a.page_size, "search": a.query, "gender": a.gender, "age": a.age, "accent": a.accent,
         "language": a.language, "use_cases": a.use_case, "sort": "trending"}
    d = jget("/v1/shared-voices", key, q)
    vs = d.get("voices", [])
    for v in vs:
        print(f"{v.get('public_owner_id')}\t{v.get('voice_id')}\t{v.get('name')}\t{v.get('gender', '')} {v.get('age', '')} {v.get('accent', '')}\t"
              f"{v.get('use_case', '')}\t{(v.get('description') or '')[:80]}\t{v.get('preview_url', '')}")
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            json.dump(vs, f, ensure_ascii=False, indent=1)
    print(f"{len(vs)} voices" + (f" -> {a.out}" if a.out else ""))


def cmd_add(a, key):
    raw, _ = call("POST", f"/v1/voices/add/{a.owner}/{a.voice}", key, {"new_name": a.name})
    print(f"added: {json.loads(raw).get('voice_id')}  ({a.name})")


def cmd_audition(a, key):
    text = open(a.text_file, encoding="utf-8").read().strip()
    voices = [v.strip() for v in a.voices.split(",") if v.strip()]
    need = len(text) * len(voices)
    used, limit, left = credits_left(key)
    print(f"audition: {len(voices)} voices × {len(text):,} characters = {need:,} (left this period: {left:,})")
    if need > left:
        print("error: not enough ElevenLabs credits for this audition", file=sys.stderr)
        sys.exit(3)
    mine = {v.get("voice_id"): v.get("name") for v in jget("/v1/voices", key).get("voices", [])}
    os.makedirs(a.out_dir, exist_ok=True)
    rows, failed = [], []
    for v in voices:
        name = mine.get(v, v)
        out = os.path.join(a.out_dir, f"{slug(name)}.mp3")
        try:
            with open(out, "wb") as f:
                f.write(tts(key, v, a.model, text, a))
            rows.append((name, v, out))
            print(f"OK    {name}: {out}")
        except RuntimeError as e:
            print(f"FAIL  {name} ({v}): {e}")
            failed.append(v)
    with open(os.path.join(a.out_dir, "index.md"), "w", encoding="utf-8") as f:
        f.write(f"# Voice audition — {datetime.date.today().isoformat()}\n\nModel `{a.model}` · settings `{json.dumps(settings(a))}`\n\n")
        f.write("| # | voice | voice id | file |\n|---|---|---|---|\n")
        for i, (n, v, o) in enumerate(rows, 1):
            f.write(f"| {i} | {n} | `{v}` | {os.path.basename(o)} |\n")
    sys.exit(1 if failed else 0)


def cmd_narrate(a, key):
    blocks = narration(a.script)
    only = [b.strip() for b in a.blocks.split(",") if b.strip()]
    missing = [b for b in only if b not in blocks]
    if missing:
        sys.exit(f"error: blocks not in the script: {', '.join(missing)}")
    pairs = pronunciations(a.pron)
    order = [b for b, t in blocks.items() if t.strip()]
    texts = {b: respell(blocks[b], pairs) for b in order}
    todo = [b for b in order if not only or b in only]
    need = sum(len(texts[b]) for b in todo)
    if a.dry_run:
        for b in todo:
            print(f"{b}: {texts[b]}")
        print(f"dry run: {len(todo)} blocks, {need:,} characters, model {a.model}, voice {a.voice}")
        return
    used, limit, left = credits_left(key)
    print(f"{len(todo)} blocks · {need:,} characters · {left:,} left this period")
    if need > left or (a.max_chars and need > a.max_chars):
        print(f"error: {need:,} characters exceeds {'the credits left' if need > left else '--max-chars'}; stop and report", file=sys.stderr)
        sys.exit(3)
    os.makedirs(a.narration_dir, exist_ok=True)
    log = os.path.join(a.narration_dir, "el_log.csv")
    new = not os.path.exists(log)
    failed = []
    with open(log, "a", newline="", encoding="utf-8") as lf:
        w = csv.writer(lf)
        if new:
            w.writerow(["date", "block", "model", "voice", "settings", "chars", "words", "seconds", "expected_s", "flag", "file"])
        for b in todo:
            i = order.index(b)
            prev = texts[order[i - 1]] if i > 0 else ""
            nxt = texts[order[i + 1]] if i + 1 < len(order) else ""
            mp3 = os.path.join(a.narration_dir, f"{b}.mp3")
            wav = os.path.join(a.narration_dir, f"{b}.wav")
            try:
                with open(mp3, "wb") as f:
                    f.write(tts(key, a.voice, a.model, texts[b], a, prev, nxt))
            except RuntimeError as e:
                print(f"FAILED {b}: {e}")
                failed.append(b)
                continue
            out = wav if to_wav(mp3, wav) else mp3
            if out == mp3:
                print(f"WARN {b}: ffmpeg missing or failed; kept MP3 (build_narration needs WAV)")
            words = len(blocks[b].split())
            got, exp = seconds(out), words / 150 * 60
            flag = "" if not got or abs(got - exp) <= 0.15 * exp else ("SLOW" if got > exp else "FAST")
            w.writerow([datetime.date.today().isoformat(), b, a.model, a.voice, json.dumps(settings(a)), len(texts[b]), words,
                        f"{got:.2f}", f"{exp:.2f}", flag, out])
            print(f"{b}: {got:.2f}s (expected {exp:.2f}s){' ' + flag if flag else ''}")
    if failed:
        print(f"failed blocks: {', '.join(failed)}")
        sys.exit(1)


def cmd_sfx(a, key):
    body = {"text": a.description, "prompt_influence": a.influence}
    if a.seconds:
        body["duration_seconds"] = a.seconds
    audio, ctype = call("POST", "/v1/sound-generation", key, body, accept="audio/mpeg")
    if "json" in ctype or len(audio) < 500:
        print(f"FAIL not audio: {audio[:200]!r}")
        sys.exit(1)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with open(a.out, "wb") as f:
        f.write(audio)
    print(f"OK    {a.out}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    def voice_opts(p):
        p.add_argument("--stability", type=float, default=0.5)
        p.add_argument("--similarity", type=float, default=0.75)
        p.add_argument("--style", type=float, default=0.0)
        p.add_argument("--speed", type=float, default=1.0)
        p.add_argument("--no-boost", action="store_true")
        p.add_argument("--format", default="mp3_44100_128", help="output_format (higher ones need a higher plan)")

    sub.add_parser("credits")
    sub.add_parser("models")
    p = sub.add_parser("voices"); p.add_argument("--query", default="")
    p = sub.add_parser("search")
    for o in ("query", "gender", "age", "accent", "use_case", "out"):
        p.add_argument("--" + o.replace("_", "-"), dest=o, default="")
    p.add_argument("--language", default="en"); p.add_argument("--page-size", type=int, default=30)
    p = sub.add_parser("add"); p.add_argument("owner"); p.add_argument("voice"); p.add_argument("name")
    p = sub.add_parser("audition"); p.add_argument("text_file"); p.add_argument("out_dir")
    p.add_argument("--voices", required=True); p.add_argument("--model", required=True); voice_opts(p)
    p = sub.add_parser("narrate"); p.add_argument("script"); p.add_argument("narration_dir")
    p.add_argument("--voice", required=True); p.add_argument("--model", required=True)
    p.add_argument("--blocks", default=""); p.add_argument("--pron", default="")
    p.add_argument("--dry-run", action="store_true"); p.add_argument("--max-chars", type=int, default=0); voice_opts(p)
    p = sub.add_parser("sfx"); p.add_argument("description"); p.add_argument("out")
    p.add_argument("--seconds", type=float, default=0); p.add_argument("--influence", type=float, default=0.3)
    a = ap.parse_args()

    if a.cmd == "narrate" and a.dry_run:
        cmd_narrate(a, "")
        return
    key = api_key()
    try:
        {"credits": cmd_credits, "models": cmd_models, "voices": cmd_voices, "search": cmd_search, "add": cmd_add,
         "audition": cmd_audition, "narrate": cmd_narrate, "sfx": cmd_sfx}[a.cmd](a, key)
    except RuntimeError as e:
        print(f"FAIL {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
