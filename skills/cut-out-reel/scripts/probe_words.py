#!/usr/bin/env python3
"""Find exactly where words, fillers and stray sounds sit inside short stretches of a video, to
place exact_cut boundaries. Re-transcribes each stretch on its own with word timings and a
filler-friendly prompt, which catches "uh", false starts and word tails that a whole-file
transcript misses or mistimes.

    python3 scripts/probe_words.py VIDEO 74.5-78.5 238.5-242 --terms "KerasHub, DevFest"

Prints each stretch as word@start-end in the video's own time. Run it on the source to place
cuts, or on the finished reel to check a join. Needs ffmpeg and faster-whisper
(pip install faster-whisper, or: uv run --with faster-whisper python scripts/probe_words.py ...).
"""
import argparse, subprocess, sys

FILLER_PROMPT = "Umm, let me think, like, hmm... Uh, okay, so, um, here's what I, uh, mean."


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("spans", nargs="+", help="START-END in seconds, e.g. 74.5-78.5")
    ap.add_argument("--terms", default="", help="names to spell right")
    ap.add_argument("--model", default="small.en")
    a = ap.parse_args()
    try:
        import numpy as np
        from faster_whisper import WhisperModel
    except ImportError:
        sys.exit("Needs faster-whisper: pip install faster-whisper")
    model = WhisperModel(a.model, device="cpu", compute_type="int8")
    prompt = FILLER_PROMPT + (" " + a.terms if a.terms else "")
    for span in a.spans:
        start, end = (float(x) for x in span.split("-"))
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(start), "-t", str(end - start), "-i", a.video,
                              "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
        audio = np.frombuffer(raw, dtype=np.float32)  # raw samples: avoids PyAV version issues
        segs, _ = model.transcribe(audio, word_timestamps=True, initial_prompt=prompt, vad_filter=False)
        print(f"--- {start:g}-{end:g}")
        print(" ".join(f"{w.word.strip()}@{w.start + start:.2f}-{w.end + start:.2f}" for s in segs for w in s.words))


if __name__ == "__main__":
    main()
