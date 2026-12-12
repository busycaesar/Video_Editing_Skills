#!/usr/bin/env python3
"""Sample a frame every few seconds and tile them with timestamps, to map where the screen is
shared and where only the camera is shown.

    python3 scripts/contact_sheet.py VIDEO --every 5 --out work/layout.jpg

Writes one or more sheets (layout.jpg, layout-2.jpg, ...) of 6 x 8 labelled thumbnails.
Needs ffmpeg and Pillow.
"""
import argparse, json, os, subprocess, sys, tempfile

try:
    from PIL import Image, ImageDraw
except ImportError:
    sys.exit("Needs Pillow: pip install pillow")


def stamp(t):
    m, s = divmod(int(t), 60)
    return f"{m}:{s:02d}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--every", type=float, default=5.0)
    ap.add_argument("--start", type=float, default=0.0)
    ap.add_argument("--end", type=float, default=None)
    ap.add_argument("--out", default="work/layout.jpg")
    a = ap.parse_args()
    dur = float(json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                           "-of", "json", a.video], capture_output=True, text=True).stdout)
                ["format"]["duration"])
    end = min(dur, a.end or dur)
    tw, th, cols, rows = 320, 180, 6, 8
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{a.start:.3f}", "-to", f"{end:.3f}", "-i", a.video,
                        "-vf", f"fps=1/{a.every},scale={tw}:{th}", os.path.join(tmp, "f%05d.jpg")], check=True)
        frames = sorted(f for f in os.listdir(tmp) if f.endswith(".jpg"))
        os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
        base, ext = os.path.splitext(a.out)
        per = cols * rows
        for page in range(0, len(frames), per):
            sheet = Image.new("RGB", (cols * tw, rows * (th + 18)), "#111111")
            d = ImageDraw.Draw(sheet)
            for k, name in enumerate(frames[page:page + per]):
                t = a.start + (page + k) * a.every
                x, y = (k % cols) * tw, (k // cols) * (th + 18)
                sheet.paste(Image.open(os.path.join(tmp, name)), (x, y + 18))
                d.text((x + 4, y + 3), f"{stamp(t)}  ({t:.0f} s)", fill=(230, 230, 230))
            path = a.out if page == 0 else f"{base}-{page // per + 1}{ext}"
            sheet.save(path, quality=80)
            print(path)


if __name__ == "__main__":
    main()
