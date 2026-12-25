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
QUALITY = 58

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
# Scene starts, used to load the video in viewing order.
SCENES = [5.4, 11.2, 18.2, 24.8, 30.7, 36.9]


def read_frames(video):
    """Yield every frame of the video, scaled to W x H."""
    cmd = ["ffmpeg", "-v", "error", "-i", video, "-t", str(SCROLL[-1][1] + 0.05),
           "-vf", f"scale={W}:{H}:flags=lanczos",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    size = W * H * 3
    with subprocess.Popen(cmd, stdout=subprocess.PIPE, bufsize=size) as p:
        while len(buf := p.stdout.read(size)) == size:
            yield np.frombuffer(buf, np.uint8).reshape(H, W, 3)


def encode(frame):
    out = io.BytesIO()
    Image.fromarray(frame).save(out, "WEBP", quality=QUALITY, method=5)
    return out.getvalue()


def pick(n, frame, last, moved):
    """Keep more frames where the picture changes, fewer where it is still."""
    t = n / FPS
    if last is None or n == round(GATE[1] * FPS) or n == round(SCROLL[-1][1] * FPS):
        return True
    if t < GATE[1]:                   # doors swinging, then the garden scene
        return n - last >= (2 if t < 3.0 else 3)
    return (moved > 3.2 and n - last >= 2) or n - last >= 6


def pack(name, ids, data):
    blob = b"".join(data[i] for i in ids)
    file = f"{name}-{hashlib.sha256(blob).hexdigest()[:8]}.bin"
    (MEDIA / file).write_bytes(blob)
    return {"src": f"media/{file}", "items": [[i, len(data[i])] for i in ids]}


def still(video, t, box, size, path, **kw):
    x, y, w, h = box
    png = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", video, "-frames:v", "1",
                          "-vf", f"crop={w}:{h}:{x}:{y}", "-f", "image2pipe", "-c:v", "png", "-"],
                         check=True, stdout=subprocess.PIPE).stdout
    Image.open(io.BytesIO(png)).convert("RGB").resize(size, Image.LANCZOS).save(path, **kw)


def main(video):
    MEDIA.mkdir(exist_ok=True)
    for old in MEDIA.glob("*.bin"):
        old.unlink()

    first, end = round(GATE[0] * FPS), round(SCROLL[-1][1] * FPS)
    times, jobs, last, prev, moved = [], [], None, None, 0.0
    with ThreadPoolExecutor(max(2, (os.cpu_count() or 4) - 2)) as pool:
        for n, frame in enumerate(read_frames(video)):
            if n < first:
                continue
            if n > end:
                break
            small = frame[::8, ::8].astype(np.int16)
            if prev is not None:
                moved += float(np.abs(small - prev).mean())
            prev = small
            if pick(n, frame, last, moved):
                times.append(n / FPS)
                jobs.append(pool.submit(encode, frame.copy()))
                last, moved = n, 0.0
        data = [j.result() for j in jobs]

    gate = next(i for i, t in enumerate(times) if t >= GATE[1] - 1e-6)
    coarse = list(range(gate + 6, len(times), 6))
    # Every 4th gate picture first, so the doors can open even on a slow phone network.
    order = sorted(range(gate + 1), key=lambda i: (0 if i % 4 == 0 or i == gate else 1 if i % 2 == 0 else 2, i))
    packs = [pack("gate", order, data), pack("preview", coarse, data)]
    for k, start in enumerate(SCENES):
        stop = SCENES[k + 1] if k + 1 < len(SCENES) else 1e9
        ids = [i for i, t in enumerate(times) if i > gate and start <= t < stop and i not in coarse]
        packs.append(pack(f"scene{k + 1}", ids, data))

    (MEDIA / "manifest.json").write_text(json.dumps({
        "w": W, "h": H, "gate": gate, "times": [round(t, 3) for t in times],
        "scroll": SCROLL, "packs": packs}, separators=(",", ":")))
    (MEDIA / "poster.webp").write_bytes(data[0])

    # The song from the video.
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-vn", "-c:a", "aac", "-b:a", "128k",
                    "-map_metadata", "-1", "-movflags", "+faststart", str(MEDIA / "song.m4a")], check=True)
    still(video, 10.6, (0, 355, 1512, 1512), (1080, 1080), ROOT / "og.jpg", quality=82, optimize=True)
    still(video, 0.5, (476, 785, 580, 580), (180, 180), ROOT / "icon.png")

    total = sum(map(len, data)) / 1e6
    print(f"{len(times)} frames ({gate + 1} gate), {total:.1f} MB")
    for p in packs:
        print(f"  {p['src']}: {len(p['items'])} frames, {sum(s for _, s in p['items']) / 1e6:.2f} MB")


if __name__ == "__main__":
    main(sys.argv[1])
