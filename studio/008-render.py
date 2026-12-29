"""Carrousel 008 : python studio/008-render.py dossier_bg dossier_sortie   (photos pink, pastel, chrome, linen, blue, shelves, salon .jpg : voir SOURCES.md)"""
import pathlib, sys
from playwright.sync_api import sync_playwright
bg, out = pathlib.Path(sys.argv[1]).resolve().as_uri(), pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(args=["--allow-file-access-from-files"]); g = b.new_page(viewport={"width": 1080, "height": 1350})
    g.goto((pathlib.Path(__file__).parent / "008-red-flags.html").resolve().as_uri() + "?bg=" + bg); g.evaluate("document.fonts.ready"); g.wait_for_timeout(500)
    g.evaluate("Promise.all([...document.images].map(i=>i.decode()))")
    for i in range(1, 8):
        g.locator(f"#s{i}").screenshot(path=str(out / f"{i:02}.jpg"), type="jpeg", quality=93)
    b.close()
