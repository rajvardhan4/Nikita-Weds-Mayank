# Nikita Weds Mayank

The wedding invitation as a web page: tap the gate, its two doors turn open with the song, then a heart runs down a gold thread from date to date.

- `index.html`, `style.css`: the page
- `art/`: the paintings, photos and fonts
- `media/36d40897/`: the closed gate and the song used by the page, and the cards of the first version, which many paintings in `art/` were cut from
- `tools/royal/`: the working scripts that made `art/`

No build step: Vercel serves the files as they are.

## Pictures from elsewhere

- The dancers, elephant, groom, musicians and camels are drawn by `lady.py`, `royal.py`, `doli.py` and `camel.py` in `tools/royal/`.
- `art/fort.webp`: Mehrangarh Fort by Dlinemedia, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Fort_w_Jodhpurze.jpg), CC BY-SA 4.0, cropped and turned into an illustration (`tools/royal/toon.py`). This file is under the same licence.

Fonts: Berkshire Swash (titles, and a lighter cut of it for the opening names and the function headings, made by `tools/royal/thin.py`), Amita (चावड़ा), Laila (text and digits), all under the SIL Open Font License.
