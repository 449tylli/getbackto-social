"""Couverture du Reel 004 : python studio/004-cover.py dossier_bg cover.jpg   (l'accroche et le premier appel)"""
import base64, pathlib, sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(viewport={"width": 1080, "height": 1920})
    g.goto((pathlib.Path(__file__).parent / "004-four-calls.html").resolve().as_uri()); g.evaluate("document.fonts.ready")
    s = "data:image/jpeg;base64," + base64.b64encode((pathlib.Path(sys.argv[1]) / "0040.jpg").read_bytes()).decode()
    g.evaluate("""async s=>{document.body.classList.add('cover');seek(1.5);const i=document.getElementById('bg');i.src=s;await i.decode();i.style.filter='none';document.querySelectorAll('.q,.k').forEach(q=>q.style.opacity=0);
     document.getElementById('phone').style.transform='none';document.getElementById('pause').style.opacity=0;const h=document.querySelector('.h');h.style.opacity=1;
     [...h.children].forEach((x,k)=>{x.style.opacity=1;x.style.transform='rotate('+(x.className=='g'?-1.6:0)+'deg)'})}""", s)
    g.screenshot(path=sys.argv[2], type="jpeg", quality=93); b.close()
