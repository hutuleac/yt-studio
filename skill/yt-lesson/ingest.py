#!/usr/bin/env python3
"""Fetch and clean a batch of shorts in one pass.

    python3 ingest.py <url|id> [<url|id> ...]
    python3 ingest.py --channel https://www.youtube.com/@mattpocockuk/shorts --limit 20
    python3 ingest.py --list   https://www.youtube.com/@mattpocockuk/shorts --limit 40
    python3 ingest.py <url> --cookies-from-browser chrome

--cookies-from-browser gets past YouTube's "confirm you're not a bot" block by signing requests
as the browser's owner. It is off unless passed.

Writes `<id>.txt` (cleaned) and `<id>.en.srt` (raw) into --out, default ./_ingest, and prints
one `id | duration | channel | title | words` line per video so you can see what you got
before reading anything.

--list only prints what is on a channel, downloading nothing. Use it to pick before you fetch.

Batch ingestion is the whole point: extracting a note is cheap, fetching twenty transcripts by
hand is not.
"""
import argparse
import json
import pathlib
import re
import subprocess
import sys

CLEAN = pathlib.Path(__file__).parent / "clean_transcript.py"


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def vid(u):
    """Accept a full URL or a bare id."""
    m = re.search(r"(?:shorts/|watch\?v=|youtu\.be/)([\w-]{6,})", u)
    return m.group(1) if m else u.strip()


def ytdlp(browser, *args):
    # A signed-in request can offer no video format at all, and only captions are needed. Signed
    # out, the same flag would turn the bot block into a warning, so it goes with the cookies.
    cookies = ["--cookies-from-browser", browser, "--ignore-no-formats-error"] if browser else []
    return run(["yt-dlp", *cookies, *args])


def why(r):
    """yt-dlp's own last error, so a bot block is not reported as a missing video."""
    errors = [ln for ln in r.stderr.splitlines() if ln.startswith("ERROR:")]
    if not errors:
        return "no metadata (private, removed, or region-locked)"
    hint = " (retry with --cookies-from-browser)" if "not a bot" in errors[-1] else ""
    return errors[-1] + hint


def listing(url, limit, browser=None):
    r = ytdlp(browser, "--flat-playlist", "--dump-json", "--playlist-end", str(limit), url)
    out = []
    for line in r.stdout.splitlines():
        try:
            d = json.loads(line)
        except json.JSONDecodeError:
            continue
        out.append((d.get("id"), d.get("duration") or 0, d.get("title") or ""))
    return out


def fetch(v, outdir, browser=None):
    meta = ytdlp(browser, "--skip-download", "--print",
                 "%(id)s\t%(duration)s\t%(channel)s\t%(title)s",
                 f"https://www.youtube.com/watch?v={v}")
    parts = (meta.stdout.strip().splitlines() or [""])[-1].split("\t")
    if len(parts) < 4:
        return None, f"{v}: {why(meta)}"

    # English auto-captions often exist only as `en-orig` (the raw ASR track) while `en` 429s,
    # and a failed track aborts the whole call before --convert-subs runs. One call per track.
    srt = outdir / f"{v}.en.srt"
    for lang in ("en", "en-orig"):
        sub = ytdlp(browser, "--skip-download",
                    "--write-auto-sub", "--sub-lang", lang, "--convert-subs", "srt", "--no-warnings",
                    f"https://www.youtube.com/watch?v={v}", "-o", str(outdir / "%(id)s.%(ext)s"))
        got = outdir / f"{v}.{lang}.srt"
        if got.exists():
            got.rename(srt)
            break
    if not srt.exists():
        return None, f"{v}: no English captions ({sub.returncode})"

    run([sys.executable, str(CLEAN), str(srt)])
    txt = outdir / f"{v}.en.txt"
    if not txt.exists():
        return None, f"{v}: transcript cleaning produced nothing"
    words = len(txt.read_text(encoding="utf-8").split())
    return (parts[0], parts[1], parts[2], parts[3], words), None


def main():
    ap = argparse.ArgumentParser(add_help=True)
    ap.add_argument("urls", nargs="*")
    ap.add_argument("--channel", help="fetch every short from a channel shorts URL")
    ap.add_argument("--list", dest="listonly", help="print a channel's shorts, download nothing")
    ap.add_argument("--limit", type=int, default=20)
    ap.add_argument("--out", default="_ingest")
    ap.add_argument("--cookies-from-browser", dest="browser", help="e.g. chrome, to pass the bot block")
    a = ap.parse_args()

    if a.listonly:
        # --flat-playlist does not carry durations, so don't print a misleading 0s.
        for i, (v, _dur, title) in enumerate(listing(a.listonly, a.limit, a.browser), 1):
            print(f"{i:3}. {v}  {title}")
        return 0

    outdir = pathlib.Path(a.out)
    outdir.mkdir(parents=True, exist_ok=True)

    targets = [vid(u) for u in a.urls]
    if a.channel:
        targets += [v for v, _, _ in listing(a.channel, a.limit, a.browser)]
    if not targets:
        return ap.print_help() or 2

    ok, bad = [], []
    for v in dict.fromkeys(targets):  # de-dupe, keep order
        row, err = fetch(v, outdir, a.browser)
        (bad if err else ok).append(err or row)

    print(f"\n{len(ok)} fetched into {outdir}/\n")
    for r in ok:
        print(f"  {r[0]}  {r[1]:>4}s  {r[2]}  |  {r[3][:58]}  ({r[4]} words)")
    if bad:
        print(f"\n{len(bad)} skipped:")
        for b in bad:
            print(f"  {b}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
