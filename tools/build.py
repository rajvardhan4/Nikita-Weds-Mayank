"""Turn the invitation video into the files the website uses.

    python tools/build.py "path/to/video.mp4"

Needs ffmpeg on PATH, plus Pillow and numpy. Writes media/<hash>/, og.jpg and
icon.png, and points index.html at the new folder. If the video changes, check
the times below.
"""
import hashlib
import io
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
MEDIA = ROOT / "media"
SOURCE = (1512, 2688)
WIDTHS = (1080, 720)

# The gate, from closed to fully open. It plays once, after the tap.
GATE = (1.1, 5.4)
# One picture per section, at the moment everything on it is readable.
CARDS = {
    "gate": GATE[0],
    "welcome": GATE[1],
    "names": 10.5,
    "haldi": 15.0,
    "mayra": 23.6,
    "sangeet": 28.6,
    "baraat": 35.0,
    "pratibhoj": 41.0,
}
# Where each section's animation starts; it ends on the picture above.
CLIPS = {"names": 6.05, "haldi": 11.8, "mayra": 18.88, "sangeet": 25.48, "baraat": 31.3, "pratibhoj": 37.68}
# Birds fly past where the Google Maps button sits. They are gone from the
# middle value of many moments: (section, top, bottom, from, to).
CLEAR = ("pratibhoj", 0.745, 0.88, 38.8, 42.8)


def ffmpeg(*args):
    return subprocess.run(["ffmpeg", "-v", "error", *map(str, args)], check=True, stdout=subprocess.PIPE).stdout


def frame(video, t):
    png = ffmpeg("-ss", t, "-i", video, "-frames:v", 1, "-f", "image2pipe", "-c:v", "png", "-")
    return Image.open(io.BytesIO(png)).convert("RGB")


def clear(video, card):
    _, top, bottom, start, end = CLEAR
    w, y = SOURCE[0], round(SOURCE[1] * top)
    h = round(SOURCE[1] * bottom) - y
    raw = ffmpeg("-ss", start, "-to", end, "-i", video, "-vf", f"crop={w}:{h}:0:{y},fps=5",
                 "-f", "rawvideo", "-pix_fmt", "rgb24", "-")
    strip = np.median(np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3), axis=0)
    card.paste(Image.fromarray(strip.astype(np.uint8)), (0, y))


def make_card(video, name, folder):
    card = frame(video, CARDS[name])
    if name == CLEAR[0]:
        clear(video, card)
    for w in WIDTHS:
        card.resize((w, w * 16 // 9), Image.LANCZOS).save(folder / f"{name}-{w}.webp", quality=74, method=6)


def make_clip(video, name, start, end, folder):
    ffmpeg("-y", "-ss", start, "-to", end, "-i", video, "-an",
           "-vf", "hqdn3d=2:1.5:3:3,scale=720:1280:flags=lanczos", "-c:v", "libx264", "-preset", "slow",
           "-crf", 29, "-profile:v", "high", "-pix_fmt", "yuv420p", "-map_metadata", -1,
           "-movflags", "+faststart", folder / f"{name}.mp4")
    if name in CLIPS:
        frame(video, start).resize((720, 1280), Image.LANCZOS).save(folder / f"{name}-start.webp", quality=70, method=6)


def make_song(video, folder):
    ffmpeg("-y", "-i", video, "-vn", "-c:a", "aac", "-b:a", "128k", "-map_metadata", -1,
           "-movflags", "+faststart", folder / "song.m4a")


def main(video):
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        with ThreadPoolExecutor(4) as pool:
            jobs = [pool.submit(make_clip, video, "gate", *GATE, tmp), pool.submit(make_song, video, tmp)]
            jobs += [pool.submit(make_clip, video, name, start, CARDS[name], tmp) for name, start in CLIPS.items()]
            jobs += [pool.submit(make_card, video, name, tmp) for name in CARDS]
            for job in jobs:
                job.result()
        files = sorted(tmp.iterdir())
        # A folder named after its contents, so browsers can cache the files for good.
        name = hashlib.sha256(b"".join(f.read_bytes() for f in files)).hexdigest()[:8]
        MEDIA.mkdir(exist_ok=True)
        for old in MEDIA.iterdir():
            if old.is_dir() and re.fullmatch("[0-9a-f]{8}", old.name):
                shutil.rmtree(old)
        shutil.copytree(tmp, MEDIA / name)

    page = ROOT / "index.html"
    html = re.sub(r"media/[0-9a-f]{8}/", f"media/{name}/", page.read_text(encoding="utf8"))
    page.write_text(html, encoding="utf8", newline="\n")

    frame(video, 10.6).crop((0, 355, 1512, 1867)).resize((1080, 1080), Image.LANCZOS).save(
        ROOT / "og.jpg", quality=82, optimize=True)
    frame(video, 0.5).crop((476, 785, 1056, 1365)).resize((180, 180), Image.LANCZOS).save(ROOT / "icon.png")

    for f in sorted((MEDIA / name).iterdir()):
        print(f"{f.stat().st_size / 1000:6.0f} KB  media/{name}/{f.name}")


if __name__ == "__main__":
    main(sys.argv[1])
