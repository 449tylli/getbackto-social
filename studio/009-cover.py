"""Couverture du Reel 009 : python studio/009-cover.py dossier_bg cover.jpg"""
import base64, pathlib, sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(viewport={"width": 1080, "height": 1920})
    g.goto((pathlib.Path(__file__).parent / "009-bio-link.html").resolve().as_uri()); g.evaluate("document.fonts.ready")
    s = "data:image/jpeg;base64," + base64.b64encode((pathlib.Path(sys.argv[1]) / "0000.jpg").read_bytes()).decode()
    g.evaluate("""async s=>{seek(0);const i=document.getElementById('bg');i.src=s;await i.decode();const h=document.querySelector('.h');h.style.left='110px';h.style.top='640px';
     h.innerHTML='<span class="t">Your bio says</span><span>“DM to book”?</span><span class="g">Watch this.</span>';
     h.children[1].style.fontSize='116px';h.children[2].style.fontSize='116px';h.children[2].style.transform='rotate(-1.6deg)'}""", s)
    g.screenshot(path=sys.argv[2], type="jpeg", quality=93); b.close()
