# Nikita Weds Mayank

The wedding invitation as a web page: tap the gate, it opens with the song, then scroll down through the functions.

- `index.html`: the page, its text (as picture descriptions) and its small script
- `style.css`: the look
- `media/`: the gate video, one picture and one short animation per section, and the song, all made from the invitation video
- `tools/build.py`: makes `media/` again from a new video: `python tools/build.py "path/to/video.mp4"`

No build step: Vercel serves the files as they are.
