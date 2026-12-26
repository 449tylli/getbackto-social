"""Couverture du Reel 003 : python studio/003-cover.py dossier_bg cover.jpg"""
import base64, pathlib, sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(viewport={"width": 1080, "height": 1920})
    g.goto((pathlib.Path(__file__).parent / "003-no-show.html").resolve().as_uri()); g.evaluate("document.fonts.ready")
    s = "data:image/jpeg;base64," + base64.b64encode((pathlib.Path(sys.argv[1]) / "0020.jpg").read_bytes()).decode()
    g.evaluate("async s=>{document.body.classList.add('cover');const h=document.querySelector('h1');h.style.fontSize='116px';seek(0);const i=document.getElementById('bg');i.src=s;await i.decode()}", s)
    g.screenshot(path=sys.argv[2], type="jpeg", quality=93); b.close()
