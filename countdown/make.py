"""Countdown picture for a day:  python make.py 2026-12-25   (no date: today)"""
import datetime as dt, functools, http.server, sys, threading
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
day = dt.date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else dt.date.today()
days = (dt.date(2027, 1, 25) - day).days

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=HERE))
threading.Thread(target=server.serve_forever, daemon=True).start()
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome")
    page = b.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=2)
    page.goto(f"http://127.0.0.1:{server.server_port}/card.html?days={days}", wait_until="networkidle")
    page.evaluate("document.fonts.ready")
    fonts = page.evaluate("['Rozha One','Pinyon Script','Cinzel'].map(f => document.fonts.check(`40px '${f}'`)).join()")
    shot = HERE / "shot.png"
    page.screenshot(path=shot)
    b.close()
name = HERE / f"{days}-days-to-go.jpg"
Image.open(shot).convert("RGB").save(name, quality=93, subsampling=0, optimize=True)
shot.unlink()
print(name.name, "days:", days, "fonts loaded:", fonts, f"{name.stat().st_size/1e6:.1f} MB")
