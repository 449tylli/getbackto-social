"""Couverture du Reel 007 : python studio/007-cover.py dossier_bg cover.jpg   (la lampe allumée, minuteur et titre au centre)"""
import base64, pathlib, sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    try: b = p.chromium.launch()
    except Exception: b = p.chromium.launch(channel="chrome")
    g = b.new_page(viewport={"width": 1080, "height": 1920})
    g.goto((pathlib.Path(__file__).parent / "007-lamp.html").resolve().as_uri(), wait_until="load")
    src = "data:image/jpeg;base64," + base64.b64encode((pathlib.Path(sys.argv[1]) / "0045.jpg").read_bytes()).decode()
    g.evaluate("""async s=>{await document.fonts.ready;seek(.1);const i=document.getElementById('bg');i.src=s;await i.decode();
     const m=document.getElementById('tm');m.style.top='420px';m.style.left='110px';const h=document.querySelector('.h');h.style.bottom='600px';h.style.left='110px';[...h.children].forEach((x,k)=>x.style.fontSize=['86px','78px'][k])}""", src)
    g.screenshot(path=sys.argv[2], type="jpeg", quality=93); b.close()
