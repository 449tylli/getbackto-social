"""Transforme une animation HTML en Reel MP4 1080x1920, avec de petits sons de notification.
python studio/render_reel.py studio/X.html sortie.mp4 durée "0.5,1.2:hi,..." (instants des sons)"""
import pathlib, subprocess, sys, wave
import numpy as np
from playwright.sync_api import sync_playwright
src, out, dur, cues = pathlib.Path(sys.argv[1]).resolve(), sys.argv[2], float(sys.argv[3]), sys.argv[4]
SR, FPS = 48000, 30
a = np.zeros(int(SR * dur))
for c in cues.split(","):
    t0, hi = float(c.split(":")[0]), ":hi" in c
    t = np.arange(int(SR * .5)) / SR
    for k, f in enumerate((784, 1175) if hi else (620,)):
        i = int(SR * (t0 + k * .11)); s = np.sin(2*np.pi*f*t) * np.exp(-t * (9 if hi else 22)) * np.minimum(t*400, 1) * .35
        n = min(len(s), len(a) - i); a[i:i+n] += s[:n]
with wave.open("/tmp/s.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(a, -1, 1) * 32767).astype("<i2").tobytes())
ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", str(FPS), "-i", "-",
    "-i", "/tmp/s.wav", "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "128k", "-ac", "2", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
with sync_playwright() as p:
    try: b = p.chromium.launch()
    except Exception: b = p.chromium.launch(channel="chrome")
    g = b.new_page(viewport={"width": 1080, "height": 1920}); g.goto(src.as_uri())
    g.evaluate("document.fonts.ready"); g.evaluate("document.getAnimations().forEach(a=>a.pause())")
    for i in range(int(dur * FPS)):
        g.evaluate("t=>document.getAnimations().forEach(a=>a.currentTime=t)", i * 1000 / FPS)
        ff.stdin.write(g.screenshot(type="jpeg", quality=93))
    b.close()
ff.stdin.close(); sys.exit(ff.wait())
