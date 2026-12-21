#!/usr/bin/env python3
"""Record narration with VoiceStudio (local, free) — one file per script block.

Calls VoiceStudio's OpenAI-compatible endpoint POST {url}/v1/audio/speech for each block's NARRATION,
with the pronunciation respellings applied, and writes NARRATION_DIR/B01.wav, B02.wav ...
Then run build_narration.py as usual.

Usage: vs_narrate.py SCRIPT.md NARRATION_DIR --voice VOICE_PROFILE_ID [--model voxcpm2]
         [--url http://127.0.0.1:3900] [--blocks B03,B07] [--pron 09-audio/pronunciation.md]
         [--speed 1.0] [--instructions "calm, measured documentary narrator"] [--dry-run]

Licence guard: the engine must be named explicitly and must allow commercial use. VoiceStudio's default
engine (OmniVoice) and OpenAI aliases such as tts-1 (which route to the active engine) are refused,
because OmniVoice's weights are CC-BY-NC. Override only with --allow-noncommercial (never for the channel).
Env: VOICESTUDIO_URL (default url), OMNIVOICE_API_KEY (sent as a bearer key if set; loopback needs none).
Exit codes: 0 ok · 1 a block failed · 2 VoiceStudio not reachable / engine or voice missing · 3 licence refusal.
"""
import argparse, csv, datetime, json, os, re, subprocess, sys, urllib.error, urllib.request

HEADER = re.compile(r"^##\s+(B\d+)\s+\[")
FIELD = re.compile(r"^(NARRATION|VISUAL|MAP|QUOTE|SOURCES):\s*(.*)$")
NONCOMMERCIAL = ("omnivoice", "breeze", "outetts", "oute-tts", "llama-outetts")
ALIASES = ("tts-1", "tts-1-hd", "gpt-4o-mini-tts")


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
    """| Word | Say it | TTS text | rows -> [(word, tts)] longest first."""
    pairs = []
    if not path or not os.path.exists(path):
        return pairs
    for line in open(path, encoding="utf-8"):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 3 and cells[0] and cells[0].lower() != "word" and not set(cells[0]) <= set("-: "):
            pairs.append((cells[0], cells[2]))
    return sorted(pairs, key=lambda p: -len(p[0]))


def respell(text, pairs):
    for word, tts in pairs:
        text = re.sub(r"(?<!\w)" + re.escape(word) + r"(?!\w)", tts, text)
    return text


def request(url, data=None, key=None, timeout=60):
    headers = {"Content-Type": "application/json"} if data is not None else {}
    if key:
        headers["Authorization"] = f"Bearer {key}"
    req = urllib.request.Request(url, data=json.dumps(data).encode() if data is not None else None, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read(), r.headers.get("Content-Type", "")


def seconds(path):
    try:
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                           capture_output=True, text=True)
        return float(r.stdout.strip())
    except (ValueError, FileNotFoundError):
        return 0.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("script")
    ap.add_argument("narration_dir")
    ap.add_argument("--voice", required=True, help="VoiceStudio voice profile id (from the bible)")
    ap.add_argument("--model", default="voxcpm2", help="engine id; must allow commercial use")
    ap.add_argument("--url", default=os.environ.get("VOICESTUDIO_URL", "http://127.0.0.1:3900"))
    ap.add_argument("--blocks", default="")
    ap.add_argument("--pron", default="")
    ap.add_argument("--speed", type=float, default=1.0)
    ap.add_argument("--instructions", default="")
    ap.add_argument("--timeout", type=int, default=900, help="seconds per block (CPU synthesis is slow)")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--allow-noncommercial", action="store_true")
    a = ap.parse_args()

    m = a.model.lower()
    if m in ALIASES and not a.allow_noncommercial:
        print(f"refused (licence): '{a.model}' routes to whatever engine is active, which defaults to OmniVoice "
              f"(non-commercial). Name the engine, e.g. --model voxcpm2.", file=sys.stderr)
        sys.exit(3)
    if any(x in m for x in NONCOMMERCIAL) and not a.allow_noncommercial:
        print(f"refused (licence): engine '{a.model}' has non-commercial weights; a monetized channel can't use it. "
              f"Use voxcpm2 (Apache-2.0) or another engine the bible lists as commercial-OK.", file=sys.stderr)
        sys.exit(3)

    blocks = narration(a.script)
    only = [b.strip() for b in a.blocks.split(",") if b.strip()]
    todo = [(b, t) for b, t in blocks.items() if t.strip() and (not only or b in only)]
    missing = [b for b in only if b not in blocks]
    if missing:
        sys.exit(f"error: blocks not in the script: {', '.join(missing)}")
    pairs = pronunciations(a.pron)
    key = os.environ.get("OMNIVOICE_API_KEY")
    base = a.url.rstrip("/")

    if a.dry_run:
        for b, t in todo:
            print(f"{b}: {respell(t, pairs)}")
        print(f"dry run: {len(todo)} blocks, model {a.model}, voice {a.voice}, {len(pairs)} respellings")
        return

    try:
        models, _ = request(f"{base}/v1/models", key=key, timeout=15)
        ids = [x.get("id") for x in json.loads(models).get("data", [])]
    except (urllib.error.URLError, OSError, ValueError) as e:
        print(f"error: VoiceStudio is not reachable at {base} ({e}). Open the VoiceStudio app, or fall back to "
              f"ElevenLabs on Higgsfield (see sound-recipe section 2).", file=sys.stderr)
        sys.exit(2)
    if a.model not in ids:
        print(f"error: engine '{a.model}' is not installed in VoiceStudio. Installed: {', '.join(i for i in ids if i)}. "
              f"Install it in Model Catalogue (VoxCPM2: pip install \"voxcpm>=2.0.3\" in VoiceStudio's Python).", file=sys.stderr)
        sys.exit(2)
    try:
        voices, _ = request(f"{base}/v1/audio/voices", key=key, timeout=15)
        vlist = json.loads(voices)
        vlist = vlist.get("data", vlist.get("voices", [])) if isinstance(vlist, dict) else vlist
        known = {str(v.get("voice_id") or v.get("id")) for v in vlist} | {str(v.get("name", "")).lower() for v in vlist}
        if a.voice not in known and a.voice.lower() not in known:
            print(f"error: voice '{a.voice}' not found in VoiceStudio (bible voice profile id expected).", file=sys.stderr)
            sys.exit(2)
    except (urllib.error.URLError, OSError, ValueError, AttributeError):
        print("WARN could not list voices; continuing with the given id")

    os.makedirs(a.narration_dir, exist_ok=True)
    log = os.path.join(a.narration_dir, "vs_log.csv")
    new = not os.path.exists(log)
    failed = []
    with open(log, "a", newline="", encoding="utf-8") as lf:
        w = csv.writer(lf)
        if new:
            w.writerow(["date", "block", "model", "voice", "speed", "words", "seconds", "expected_s", "flag", "file"])
        for b, text in todo:
            body = {"model": a.model, "voice": a.voice, "input": respell(text, pairs), "response_format": "wav", "speed": a.speed}
            if a.instructions:
                body["instructions"] = a.instructions
            out = os.path.join(a.narration_dir, f"{b}.wav")
            try:
                audio, ctype = request(f"{base}/v1/audio/speech", body, key=key, timeout=a.timeout)
            except urllib.error.HTTPError as e:
                print(f"FAILED {b}: HTTP {e.code} {e.read()[:300]!r}")
                failed.append(b)
                continue
            except (urllib.error.URLError, OSError) as e:
                print(f"FAILED {b}: {e}")
                failed.append(b)
                continue
            if "json" in ctype or audio[:4] != b"RIFF":
                print(f"FAILED {b}: not WAV audio ({ctype}): {audio[:200]!r}")
                failed.append(b)
                continue
            with open(out, "wb") as f:
                f.write(audio)
            words = len(text.split())
            got, exp = seconds(out), words / 150 * 60
            flag = "" if not got or abs(got - exp) <= 0.15 * exp else ("SLOW" if got > exp else "FAST")
            w.writerow([datetime.date.today().isoformat(), b, a.model, a.voice, a.speed, words, f"{got:.2f}", f"{exp:.2f}", flag, out])
            print(f"{b}: {got:.2f}s (expected {exp:.2f}s){' ' + flag if flag else ''}")
    if failed:
        print(f"failed blocks: {', '.join(failed)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
