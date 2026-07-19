#!/usr/bin/env python3
"""Chunked TTS: text file -> single mp3 via edge-tts + ffmpeg.

Long texts hang edge-tts, so we chunk (~450 chars, on line boundaries),
synthesize each chunk with retries, then losslessly concat.

  python3 synth_vo.py --voice zh-HK-WanLungNeural --rate +20% \
      --infile vo_text.txt --out final.mp3

Requires: pip install edge-tts; ffmpeg/ffprobe on PATH.
"""
import argparse, subprocess, sys, tempfile, time
from pathlib import Path


def chunk_text(text, max_chars):
    chunks, cur = [], ""
    for ln in text.splitlines():
        if len(cur) + len(ln) > max_chars and cur:
            chunks.append(cur)
            cur = ln
        else:
            cur = f"{cur}\n{ln}" if cur else ln
    if cur:
        chunks.append(cur)
    return chunks


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--voice", required=True)
    ap.add_argument("--rate", default="+0%", help="e.g. +20%% for 1.2x")
    ap.add_argument("--infile", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--chunk-chars", type=int, default=450)
    a = ap.parse_args()

    chunks = chunk_text(Path(a.infile).read_text(), a.chunk_chars)
    with tempfile.TemporaryDirectory() as tds:
        td = Path(tds)
        for i, c in enumerate(chunks):
            src, mp3 = td / f"{i:03d}.txt", td / f"{i:03d}.mp3"
            src.write_text(c)
            for _ in range(3):
                r = subprocess.run(
                    ["edge-tts", "--voice", a.voice, f"--rate={a.rate}",
                     "--file", str(src), "--write-media", str(mp3)])
                if r.returncode == 0 and mp3.exists() and mp3.stat().st_size > 0:
                    break
                time.sleep(2)
            else:
                sys.exit(f"chunk {i} failed after 3 attempts")
            print(f"[{i + 1}/{len(chunks)}] ok")
        lst = td / "list.txt"
        lst.write_text("".join(f"file '{td}/{i:03d}.mp3'\n"
                               for i in range(len(chunks))))
        subprocess.run(
            ["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
             "-i", str(lst), "-c", "copy", a.out], check=True)
    dur = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", a.out], capture_output=True, text=True).stdout.strip()
    print(f"done: {a.out} ({float(dur) / 60:.1f} min)")


if __name__ == "__main__":
    main()
