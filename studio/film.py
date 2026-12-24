"""Filme une page HTML par-dessus de vrais plans (images bg/0000.jpg...) et ajoute le son.
film.py page.html dossier_bg sortie.mp4 durée son.wav   |   film.py page.html dossier_bg planche.jpg stills 1.2,4.6"""
import base64, pathlib, subprocess, sys
from playwright.sync_api import sync_playwright
page, bg, out = pathlib.Path(sys.argv[1]).resolve(), pathlib.Path(sys.argv[2]), sys.argv[3]
stills = sys.argv[4] == "stills"
times = [float(x) for x in sys.argv[5].split(",")] if stills else [i / 30 for i in range(int(float(sys.argv[4]) * 30))]
if not stills:
    ff = subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-c:v","mjpeg","-framerate","30","-i","-","-i",sys.argv[5],
     "-vf","scale=out_color_matrix=bt709:out_range=tv,format=yuv420p","-c:v","libx264","-crf","19","-preset","veryfast","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",
     "-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart",out], stdin=subprocess.PIPE)
with sync_playwright() as p:
    try: b = p.chromium.launch()
    except Exception: b = p.chromium.launch(channel="chrome")
    g = b.new_page(viewport={"width":1080,"height":1920}); g.goto(page.as_uri()); g.evaluate("document.fonts.ready"); g.evaluate("document.getAnimations().forEach(a=>a.pause())")
    for n, t in enumerate(times):
        f = bg / f"{round(t*30):04d}.jpg"
        src = "data:image/jpeg;base64," + base64.b64encode(f.read_bytes()).decode() if f.exists() else ""
        g.evaluate("async([t,s])=>{document.getAnimations().forEach(a=>a.currentTime=t*1000);window.seek&&seek(t);const i=document.getElementById('bg');i.style.visibility=s?'visible':'hidden';if(s){i.src=s;await i.decode()}}", [t, src])
        shot = g.screenshot(type="jpeg", quality=92)
        if stills: pathlib.Path(f"/tmp/st_{n:02d}.jpg").write_bytes(shot)
        else: ff.stdin.write(shot)
    b.close()
if stills: subprocess.run(["ffmpeg","-y","-loglevel","error","-i","/tmp/st_%02d.jpg","-frames:v","1","-vf",f"scale=360:-1,tile={len(times)}x1",out], check=True)
else: ff.stdin.close(); sys.exit(ff.wait())
