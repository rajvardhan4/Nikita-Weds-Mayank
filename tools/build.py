"""Turn the invitation video into the files the website uses.

    python tools/build.py "path/to/video.mp4"

Needs ffmpeg on PATH, plus Pillow and numpy. Writes everything in media/,
and og.jpg and icon.png. If the video's timings change, update GATE and
SCROLL below.
"""
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
MEDIA = ROOT / "media"
FPS = 30
W, H = 810, 1440
QUALITY = 38      # looks the same as higher settings on this artwork, at far fewer bytes

# The gate plays by itself after the tap: closed at the first time, open at the last.
GATE = (1.1, 5.4)
# The rest follows the scroll: (from, to, how many screen heights of scrolling).
# Scene changes are short, readable parts are long.
SCROLL = [
    (5.4, 6.5, 0.50),    # -> names
    (6.5, 10.1, 1.20),   # parents' names appear, elephants walk in
    (10.1, 11.2, 0.50),
    (11.2, 12.3, 0.50),  # -> Haldi
    (12.3, 18.2, 0.90),
    (18.2, 19.4, 0.50),  # -> Mayra
    (19.4, 24.8, 1.00),
    (24.8, 26.1, 0.55),  # -> Sangeet
    (26.1, 30.7, 0.80),
    (30.7, 31.9, 0.50),  # -> Baraat Swaagat
    (31.9, 36.9, 1.20),
    (36.9, 38.3, 0.60),  # -> Pratibhoj
    (38.3, 42.9, 1.00),
]
# When the venue is readable, so the Google Maps button can appear.
MAPS_FROM = 38.5


def read_frames(video):
    """Yield every frame of the video, scaled to W x H."""
    cmd = ["ffmpeg", "-v", "error", "-i", video, "-t", str(SCROLL[-1][1] + 0.05),
           "-vf", f"hqdn3d=2:1.5:4:4,scale={W}:{H}:flags=lanczos",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    size = W * H * 3
    with subprocess.Popen(cmd, stdout=subprocess.PIPE, bufsize=size) as p:
        while len(buf := p.stdout.read(size)) == size:
            yield np.frombuffer(buf, np.uint8).reshape(H, W, 3)


def encode(frame):
    out = io.BytesIO()
    Image.fromarray(frame).save(out, "WEBP", quality=QUALITY, method=5)
    return out.getvalue()


def choose(small, first, end):
    """Pick the fewest pictures that still tell the whole story.

    The website blends neighbouring pictures, so one can be dropped whenever a
    blend of its neighbours looks the same: still scenes and fades need few,
    walking elephants need many.
    """
    def error(k, j, m):
        mix = (m - k) / (j - k)
        diff = np.abs(small[k] * (1 - mix) + small[j] * mix - small[m]).mean(2)
        h, w = diff.shape
        return diff.reshape(h // 8, 8, w // 8, 8).mean((1, 3)).max()

    gate_end = round(GATE[1] * FPS)
    keep, k = [first], first
    while k < end:
        stop = gate_end if k < gate_end else end
        least = 2 if k < 3.0 * FPS else 5 if k < gate_end else 4   # swinging doors need the most
        j = min(k + least, stop)
        while j < stop and j - k < 30:
            between = sorted({int(x) for x in np.linspace(k + 1, j, 7)})
            if any(error(k, j + 1, m) > 12 for m in between):
                break
            j += 1
        keep.append(j)
        k = j
    return keep


def still(video, t, box, size, path, **kw):
    x, y, w, h = box
    png = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", video, "-frames:v", "1",
                          "-vf", f"crop={w}:{h}:{x}:{y}", "-f", "image2pipe", "-c:v", "png", "-"],
                         check=True, stdout=subprocess.PIPE).stdout
    Image.open(io.BytesIO(png)).convert("RGB").resize(size, Image.LANCZOS).save(path, **kw)


def main(video):
    MEDIA.mkdir(exist_ok=True)
    first, end = round(GATE[0] * FPS), round(SCROLL[-1][1] * FPS)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-t", str(SCROLL[-1][1] + 0.05),
                          "-vf", "scale=136:240:flags=area", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         check=True, stdout=subprocess.PIPE).stdout
    keep = choose(np.frombuffer(raw, np.uint8).reshape(-1, 240, 136, 3).astype(np.float32), first, end)
    times, wanted = [n / FPS for n in keep], set(keep)
    with ThreadPoolExecutor(max(2, (os.cpu_count() or 4) - 2)) as pool:
        jobs = [pool.submit(encode, frame.copy())
                for n, frame in enumerate(read_frames(video)) if n in wanted]
        data = [j.result() for j in jobs]

    gate = next(i for i, t in enumerate(times) if t >= GATE[1] - 1e-6)

    # A folder named after its contents, so browsers can cache the pictures for good.
    name = hashlib.sha256(b"".join(data)).hexdigest()[:8]
    for old in MEDIA.iterdir():
        if old.is_dir() and re.fullmatch("[0-9a-f]{8}", old.name):
            shutil.rmtree(old)
    (MEDIA / name).mkdir()
    for i, d in enumerate(data):
        (MEDIA / name / f"{i}.webp").write_bytes(d)
    (MEDIA / "poster.webp").write_bytes(data[0])
    # A script, not JSON, so the page also works when index.html is opened straight from a folder.
    film = {"dir": f"media/{name}", "gate": gate, "times": [round(t, 3) for t in times],
            "scroll": SCROLL, "mapsFrom": MAPS_FROM}
    (MEDIA / "film.js").write_text("window.FILM = " + json.dumps(film, separators=(",", ":")) + ";\n")

    # The song from the video.
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-vn", "-c:a", "aac", "-b:a", "128k",
                    "-map_metadata", "-1", "-movflags", "+faststart", str(MEDIA / "song.m4a")], check=True)
    still(video, 10.6, (0, 355, 1512, 1512), (1080, 1080), ROOT / "og.jpg", quality=82, optimize=True)
    still(video, 0.5, (476, 785, 580, 580), (180, 180), ROOT / "icon.png")

    size = [sum(map(len, part)) / 1e6 for part in (data[:gate + 1], data[gate + 1:])]
    print(f"gate: {gate + 1} pictures, {size[0]:.1f} MB; scroll: {len(data) - gate - 1} pictures, {size[1]:.1f} MB")


if __name__ == "__main__":
    main(sys.argv[1])
