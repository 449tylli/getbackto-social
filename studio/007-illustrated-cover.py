"""Couverture du Reel 007 illustré : python studio/007-illustrated-cover.py cover.jpg"""
import pathlib, sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    try: b = p.chromium.launch()
    except Exception: b = p.chromium.launch(channel="chrome")
    g = b.new_page(viewport={"width": 1080, "height": 1920})
    g.goto((pathlib.Path(__file__).parent / "007-illustrated.html").resolve().as_uri(), wait_until="load")
    g.evaluate("""async()=>{await document.fonts.ready;seek(1.05);document.getElementById('bg').style.display='none';const m=document.getElementById('tm');m.style.top='270px';m.style.left='110px';m.querySelector('b').textContent='0:30';document.getElementById('lt').textContent='30';
     const h=document.querySelector('.h');h.style.bottom='420px';h.style.left='110px';[...h.children].forEach((x,k)=>x.style.fontSize=['86px','78px'][k])}""")
    g.screenshot(path=sys.argv[1], type="jpeg", quality=93); b.close()
