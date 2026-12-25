# Nikita Weds Mayank

The wedding invitation as a web page: tap the gate, its two doors turn open with the song, then a heart runs down a gold thread from date to date.

- `index.html`, `style.css`: the page
- `art/`: the paintings, photos and fonts
- `media/36d40897/`: the closed gate and the song used by the page, and the cards of the first version, which many paintings in `art/` were cut from
- `tools/royal/`: the working scripts that made `art/`

No build step: Vercel serves the files as they are.

## Pictures from elsewhere

- The dancers, elephant, groom, musicians and camels are drawn by `tools/royal/lady.py` and `royal.py`.
- `art/fort.webp`: Mehrangarh Fort by Dlinemedia, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Fort_w_Jodhpurze.jpg), CC BY-SA 4.0, cropped and turned into an illustration (`tools/royal/toon.py`). This file is under the same licence.
- `art/fort-close.webp`: the palace of Mehrangarh by Deboshree ritambhara, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Full_view_of_Mehrangarh_Fort.JPG), CC BY-SA 3.0, cropped and lightly painted (`tools/royal/toon_close.py`). This file is under the same licence.

Fonts: Berkshire Swash (titles), Amita (चावड़ा), Laila (text and digits), all under the SIL Open Font License.
