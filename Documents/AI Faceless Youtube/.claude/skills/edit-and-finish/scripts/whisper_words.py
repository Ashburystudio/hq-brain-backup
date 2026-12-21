#!/usr/bin/env python3
"""Word-level caption timing: Whisper hears when each word is said; the script supplies the spelling.

Transcribes the narration with Whisper (word timestamps), aligns Whisper's words to the script's
NARRATION words, and writes words.json: every script word with its start/end. Names, numbers and
punctuation are always the script's (Whisper only provides the timing). Words Whisper missed or misheard
get times interpolated between their matched neighbours inside the block's recorded span (timing.json).

Usage: whisper_words.py SCRIPT.md TIMING.json AUDIO --out words.json
         [--engine auto|voicestudio|faster-whisper|file] [--transcript verbose.json]
         [--url http://127.0.0.1:3900] [--model large-v3] [--language en]
Engines: voicestudio = VoiceStudio's /v1/audio/transcriptions (set its speech-recognition engine to a
Whisper model, e.g. faster-whisper large-v3); faster-whisper = local Python package (pip install
faster-whisper); file = an existing OpenAI-style verbose_json transcript. auto tries VoiceStudio, then
faster-whisper. Exit 1 if fewer than 60% of script words matched (check the audio is this script's).
"""
import argparse, difflib, json, os, re, sys, urllib.error, urllib.request, uuid

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_srt import narration  # noqa: E402


def norm(w):
    return re.sub(r"[^0-9a-zà-öø-ÿ]", "", w.lower())


def from_verbose(d):
    if isinstance(d, dict) and d.get("words"):
        return [(w.get("word", w.get("text", "")), float(w["start"]), float(w["end"])) for w in d["words"]]
    out = []
    for seg in (d.get("segments") or []) if isinstance(d, dict) else []:
        for w in seg.get("words") or []:
            out.append((w.get("word", w.get("text", "")), float(w["start"]), float(w["end"])))
    return out


def via_voicestudio(audio, url, language):
    boundary = uuid.uuid4().hex
    fields = [("model", "whisper-1"), ("response_format", "verbose_json"), ("timestamp_granularities[]", "word")]
    if language:
        fields.append(("language", language))
    body = b""
    for k, v in fields:
        body += f"--{boundary}\r\nContent-Disposition: form-data; name=\"{k}\"\r\n\r\n{v}\r\n".encode()
    body += (f"--{boundary}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"{os.path.basename(audio)}\"\r\n"
             f"Content-Type: application/octet-stream\r\n\r\n").encode() + open(audio, "rb").read() + f"\r\n--{boundary}--\r\n".encode()
    headers = {"Content-Type": f"multipart/form-data; boundary={boundary}"}
    if os.environ.get("OMNIVOICE_API_KEY"):
        headers["Authorization"] = "Bearer " + os.environ["OMNIVOICE_API_KEY"]
    req = urllib.request.Request(url.rstrip("/") + "/v1/audio/transcriptions", data=body, headers=headers)
    with urllib.request.urlopen(req, timeout=1800) as r:
        return from_verbose(json.loads(r.read()))


def via_faster_whisper(audio, model, language):
    from faster_whisper import WhisperModel  # pip install faster-whisper
    m = WhisperModel(model, device="auto", compute_type="auto")
    segs, _ = m.transcribe(audio, word_timestamps=True, language=language or None, vad_filter=False)
    return [(w.word, float(w.start), float(w.end)) for s in segs for w in (s.words or [])]


def align(script_words, heard):
    """script_words: [(text, block, block_start, block_end)]; heard: [(word, start, end)]."""
    s_norm = [norm(w[0]) for w in script_words]
    h_norm = [norm(w[0]) for w in heard]
    times = [None] * len(script_words)
    sm = difflib.SequenceMatcher(None, s_norm, h_norm, autojunk=False)
    for blk in sm.get_matching_blocks():
        for k in range(blk.size):
            i, j = blk.a + k, blk.b + k
            _, _, b0, b1 = script_words[i]
            st, en = heard[j][1], heard[j][2]
            if s_norm[i] and b0 - 0.5 <= st <= b1 + 0.5:  # a match far outside its block is a false match
                times[i] = (st, en)
    out = []
    i = 0
    while i < len(script_words):
        if times[i]:
            out.append(times[i]); i += 1; continue
        j = i
        blk = script_words[i][1]
        while j < len(script_words) and not times[j] and script_words[j][1] == blk:
            j += 1
        left = out[-1][1] if out and script_words[i - 1][1] == blk else script_words[i][2]
        right = times[j][0] if j < len(script_words) and times[j] and script_words[j][1] == blk else script_words[i][3]
        right = max(right, left + 0.05 * (j - i))
        chars = [max(1, len(script_words[k][0])) for k in range(i, j)]
        tot, t = sum(chars), left
        for c in chars:
            d = (right - left) * c / tot
            out.append((t, t + d)); t += d
        i = j
    return out, sum(1 for t in times if t) / max(1, len(times))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("script"); ap.add_argument("timing"); ap.add_argument("audio")
    ap.add_argument("--out", required=True)
    ap.add_argument("--engine", default="auto", choices=["auto", "voicestudio", "faster-whisper", "file"])
    ap.add_argument("--transcript")
    ap.add_argument("--url", default=os.environ.get("VOICESTUDIO_URL", "http://127.0.0.1:3900"))
    ap.add_argument("--model", default="large-v3")
    ap.add_argument("--language", default="en")
    a = ap.parse_args()

    narr = narration(a.script)
    tm = json.load(open(a.timing, encoding="utf-8"))
    script_words = []
    for b in tm["blocks"]:
        for w in narr.get(b["block"], "").split():
            script_words.append((w, b["block"], float(b["start"]), float(b["end"])))
    if not script_words:
        sys.exit("error: no narration found in the script")

    heard, source = None, a.engine
    if a.engine == "file" or a.transcript:
        heard, source = from_verbose(json.load(open(a.transcript, encoding="utf-8"))), "file"
    if heard is None and a.engine in ("auto", "voicestudio"):
        try:
            heard, source = via_voicestudio(a.audio, a.url, a.language), "voicestudio"
        except (urllib.error.URLError, OSError, ValueError, KeyError) as e:
            if a.engine == "voicestudio":
                sys.exit(f"error: VoiceStudio transcription failed: {e}")
            print(f"VoiceStudio not available ({e}); trying faster-whisper")
    if heard is None:
        try:
            heard, source = via_faster_whisper(a.audio, a.model, a.language), "faster-whisper"
        except ImportError:
            sys.exit("error: no Whisper available: open VoiceStudio, or `pip install faster-whisper`")
    if not heard:
        sys.exit("error: Whisper returned no words (silent audio?)")

    times, ratio = align(script_words, heard)
    words = [{"text": w[0], "block": w[1], "start": round(t[0], 3), "end": round(t[1], 3)} for w, t in zip(script_words, times)]
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump({"source": source, "match_ratio": round(ratio, 3), "words": words}, f, ensure_ascii=False, indent=1)
    print(f"wrote {a.out}: {len(words)} words, {ratio:.0%} matched to Whisper ({source})")
    if ratio < 0.6:
        print("WARN under 60% matched: wrong audio, or heavy respellings; captions fall back to interpolated timing")
        sys.exit(1)


if __name__ == "__main__":
    main()
