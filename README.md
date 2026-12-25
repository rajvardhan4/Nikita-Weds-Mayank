# Nikita Weds Mayank

Wedding invitation website. Tap the gate to open it, then scroll: the invitation video moves with the scroll and its song plays along.

Plain HTML, CSS and JavaScript, with no build step. To try it on a computer, double-click `index.html`. On Vercel, import this repository and press Deploy; no settings are needed.

## Changing the video

The site shows pictures taken from the video. To use a new video (needs Python with Pillow and numpy, and ffmpeg):

```
python tools/build.py "path/to/video.mp4"
```

If the new video has different timings, update the scene times at the top of `tools/build.py`. The words for screen readers and the link preview are in `index.html`.
