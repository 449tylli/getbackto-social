"""Couverture du Reel 011 : python studio/011-cover.py dossier_bg cover.jpg"""
import base64, pathlib, sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(viewport={"width": 1080, "height": 1920})
    g.goto((pathlib.Path(__file__).parent / "011-made-up-study.html").resolve().as_uri()); g.evaluate("document.fonts.ready")
    s = "data:image/jpeg;base64," + base64.b64encode((pathlib.Path(sys.argv[1]) / "0010.jpg").read_bytes()).decode()
    # la courbe entière, avec le titre du début, descendu dans la zone visible de la grille
    g.evaluate("""async s=>{seek(11.6);document.getElementById('star').style.opacity=0;const i=document.getElementById('bg');i.src=s;await i.decode();i.style.height='2010px';i.style.top='20px';document.body.style.background='#FBFBFA';
      const h=[...document.querySelectorAll('.h')];h.forEach((x,k)=>x.style.opacity=k?0:1);h[0].style.top='280px';h[0].querySelectorAll('span').forEach((x,k)=>{x.style.opacity=1;x.style.transform=k==2?'rotate(-1.6deg)':'none'});
      document.querySelectorAll('#g,.ax,.tk,.em').forEach(x=>x.style.marginTop=(parseFloat(getComputedStyle(x).marginTop)+85)+'px')}""", s)
    g.screenshot(path=sys.argv[2], type="jpeg", quality=93); b.close()
