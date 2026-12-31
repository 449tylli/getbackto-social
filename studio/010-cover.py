"""Couverture du Reel 010 : python studio/010-cover.py dossier_bg cover.jpg"""
import base64, pathlib, sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(viewport={"width": 1080, "height": 1920})
    g.goto((pathlib.Path(__file__).parent / "010-who-knows.html").resolve().as_uri()); g.evaluate("document.fonts.ready")
    s = "data:image/jpeg;base64," + base64.b64encode((pathlib.Path(sys.argv[1]) / "0000.jpg").read_bytes()).decode()
    g.evaluate("async s=>{seek(0);const i=document.getElementById('bg');i.src=s;await i.decode();i.style.top='-60px';i.style.height='1980px';document.querySelector('.h').style.top='1010px'}", s)
    g.screenshot(path=sys.argv[2], type="jpeg", quality=93); b.close()
