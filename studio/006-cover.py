"""Couverture du Reel 006 : python studio/006-cover.py cover.jpg   (la page entière, avec tous les dégâts entourés)"""
import pathlib, sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    try: b = p.chromium.launch()
    except Exception: b = p.chromium.launch(channel="chrome")
    g = b.new_page(viewport={"width": 1080, "height": 1920})
    g.goto((pathlib.Path(__file__).parent / "006-paper-diary.html").resolve().as_uri(), wait_until="load")
    g.evaluate("""async()=>{await document.fonts.ready;seek(1.95);const c=document.getElementById('world').style.transform;seek(9.49);document.getElementById('world').style.transform=c;
     const h=document.querySelectorAll('.h');h.forEach((x,i)=>{x.style.opacity=i?0:1});[...h[0].children].forEach(x=>{x.style.opacity=1;x.style.transform='rotate('+(x.className=='g'?-1.6:0)+'deg)'})}""")
    g.screenshot(path=sys.argv[1], type="jpeg", quality=93); b.close()
