"""Images de fond du Reel 003, plein écran : python studio/003-frames.py dossier_clips dossier_photos dossier_bg
Clips Pixabay nommés <id>.mp4 ; photos Unsplash knit.jpg, blue.jpg, hearts.jpg (voir SOURCES.md)"""
import pathlib, shutil, subprocess, sys
src, ph, out = map(pathlib.Path, sys.argv[1:4]); out.mkdir(parents=True, exist_ok=True)
B = 60 / 128  # un temps de musique
# id, premier temps, dernier temps, départ dans le clip, vitesse, centre x, retouche (recadrage 9:16 sur toute la hauteur)
CUTS = [
 (150872, 0, 4, 1.6, 1, .46, "eq=brightness=.03:gamma=1.15"),
 (156317, 4, 7, 4.0, 1.4, .46, "eq=gamma=1.12"),
 (111928, 7, 10, 3, 1, .24, "eq=gamma=1.1:saturation=1.15"),
 (108132, 10, 13, 23.2, 1.5, .5, "eq=gamma=1.15"),
 (142997, 13, 17, 10.1, 1, .5, "hue=h=14,eq=gamma=1.12:saturation=.9"),
 (15305, 17, 20, 2, 1, .62, "eq=gamma=1.08"),
 (174005, 28, 31, 3.2, 1.2, .5, "eq=gamma=1.05")]
# photo, premier temps, dernier temps, zoom début, zoom fin, centre x, centre y
PHOTOS = [("knit", 22, 28, 1.0, 1.06, .62, .5), ("blue", 31, 32.5, 1.08, 1.13, .47, 1), ("hearts", 32.5, 36, 1.16, 1.1, .45, 1)]
f = lambda beat: round(beat * B * 30)
for i, a, b, at, sp, cx, fx in CUTS:
    n, t = f(b) - f(a), out / "tmp"; t.mkdir(exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(at), "-i", str(src / f"{i}.mp4"), "-vf",
                    f"setpts=(PTS-STARTPTS)/{sp},fps=30,crop=w='ih*9/16':h=ih:x='min(max(iw*{cx}-ow/2,0),iw-ow)':y=0,scale=1080:1920:flags=lanczos,unsharp=5:5:.5,{fx}", "-frames:v", str(n), "-q:v", "2", str(t / "%04d.jpg")], check=True)
    got = sorted(t.glob("*.jpg")); assert len(got) == n, (i, len(got), n)
    for k, p in enumerate(got): p.rename(out / f"{f(a) + k:04d}.jpg")
from PIL import Image, ImageFilter
for name, a, b, z0, z1, cx, cy in PHOTOS:
    im = Image.open(ph / f"{name}.jpg").convert("RGB"); W, H = im.size; n = f(b) - f(a)
    if name == "knit": im = im.filter(ImageFilter.GaussianBlur(9))
    for k in range(n):
        h = H / (z0 + (z1 - z0) * k / n); w = h * 9 / 16
        x = min(max(W * cx - w / 2, 0), W - w); y = min(max(H * cy - h / 2, 0), H - h)
        im.resize((1080, 1920), Image.LANCZOS, box=(x, y, x + w, y + h)).save(out / f"{f(a) + k:04d}.jpg", quality=93)
# retour en arrière : les scènes repassent à l'envers, en accéléré
r = list(range(f(20) - 1, f(4), -1)); n = f(22) - f(20)
for k in range(n): shutil.copy(out / f"{r[int(k / n * len(r))]:04d}.jpg", out / f"{f(20) + k:04d}.jpg")
