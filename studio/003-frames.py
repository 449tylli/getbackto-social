"""Images de fond du Reel 003 : python studio/003-frames.py dossier_clips dossier_bg   (clips Pixabay nommés <id>.mp4)"""
import pathlib, shutil, subprocess, sys
src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
B = 60 / 128  # un temps de musique
# id, premier temps, dernier temps, départ dans le clip, vitesse, centre x, centre y (0-1), hauteur gardée, retouche
CUTS = [
 (150872, 0, 4, 1.6, 1, .46, .5, 1, "eq=brightness=.03:gamma=1.15"),
 (156317, 4, 7, 4.0, 1.4, .46, .36, .72, "eq=gamma=1.12"),
 (111928, 7, 10, 3, 1, .24, .55, .9, "eq=gamma=1.1:saturation=1.15"),
 (108132, 10, 13, 23.2, 1.5, .5, .45, .95, "eq=gamma=1.15"),
 (142997, 13, 17, 10.1, 1, .5, .5, 1, "hue=h=14,eq=gamma=1.12:saturation=.9"),
 (15305, 17, 20, 2, 1, .62, .55, .95, "eq=gamma=1.08"),
 (174005, 28, 31, 3.2, 1.2, .5, .5, 1, "eq=gamma=1.05"),
 (121295, 31, 34, 2.6, 1.5, .5, .5, 1, "eq=gamma=1.35:brightness=.03:saturation=.95")]
f = lambda beat: round(beat * B * 30)
for i, a, b, at, sp, cx, cy, h, fx in CUTS:
    n, t = f(b) - f(a), out / "tmp"; t.mkdir(exist_ok=True)
    crop = f"crop=w='ih*{h}*12/11':h='ih*{h}':x='min(max(iw*{cx}-ow/2,0),iw-ow)':y='min(max(ih*{cy}-oh/2,0),ih-oh)'"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(at), "-i", str(src / f"{i}.mp4"), "-vf",
                    f"setpts=(PTS-STARTPTS)/{sp},fps=30,{crop},scale=1080:990:flags=lanczos,{fx}", "-frames:v", str(n), "-q:v", "2", str(t / "%04d.jpg")], check=True)
    got = sorted(t.glob("*.jpg")); assert len(got) == n, (i, len(got), n)
    for k, p in enumerate(got): p.rename(out / f"{f(a) + k:04d}.jpg")
# retour en arrière : les scènes repassent à l'envers, en accéléré
r = list(range(f(20) - 1, f(4), -1)); n = f(22) - f(20)
for k in range(n): shutil.copy(out / f"{r[int(k / n * len(r))]:04d}.jpg", out / f"{f(20) + k:04d}.jpg")
