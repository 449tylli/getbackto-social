"""Images de fond du Reel 006 : python studio/006-frames.py dossier_clips dossier_bg   (clips Pexels nommés <id>.mp4 ; besoin d'opencv)
Fabrique aussi la tache de café (studio/006/coffee.png). Entre les plans, la page dessine le carnet : pas d'image de fond."""
import pathlib, shutil, sys
import cv2, numpy as np
src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); shutil.rmtree(out, ignore_errors=True); out.mkdir(parents=True)
W, H = 1080, 1920
# id, début, fin dans le Reel, départ dans le clip, vitesse, zoom au début et à la fin, centre x et y du zoom
CUTS = [(6931515, 6, 7, 7.0, 1, 1.0, 1.12, .55, .62), (7754407, 10.4, 14.5, 2.2, 1, 1.0, 1.07, .55, .4), (6767643, 14.5, 16.6, 1.0, 1, 1.12, 1.0, .5, 0)]
f = lambda s: round(s * 30)
for i, a, b, at, sp, z0, z1, cx, cy in CUTS:
    cap = cv2.VideoCapture(str(src / f"{i}.mp4")); fps = cap.get(cv2.CAP_PROP_FPS); cap.set(cv2.CAP_PROP_POS_FRAMES, round(at * fps)); last = -1; n = f(b) - f(a)
    for k in range(n):
        while last < int(k / 30 * sp * fps): ok, im = cap.read(); assert ok; last += 1
        ih, iw = im.shape[:2]; z = z0 + (z1 - z0) * k / n; w = min(iw, ih * W / H) / z; h = w * H / W; x, y = (iw - w) * cx, (ih - h) * cy
        fr = cv2.warpAffine(im, np.float32([[W / w, 0, -x * W / w], [0, H / h, -y * H / h]]), (W, H), flags=cv2.INTER_AREA if w > W else cv2.INTER_LANCZOS4)
        g = {6931515: 1.12, 7754407: 1.16, 6767643: 1.04}[i]  # un peu plus de lumière
        cv2.imwrite(str(out / f"{f(a) + k:04d}.jpg"), (255 * (fr / 255.) ** (1 / g)).clip(0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 95])

# tache de café : bord irrégulier, plus foncé au bord (comme une vraie auréole), avec des gouttes et une trace de tasse
N = 1100; r = np.random.default_rng(7); yy, xx = np.mgrid[:N, :N].astype(np.float32)
noise = sum(cv2.resize(r.standard_normal((s, s)).astype(np.float32), (N, N), interpolation=cv2.INTER_CUBIC) * a for s, a in ((5, 38), (11, 16), (28, 5), (90, 1.6)))
d = 285 - np.hypot(xx - 560, (yy - 560) * 1.12) + noise
for x, y, q in ((915, 330, 34), (965, 420, 15), (180, 850, 26), (240, 930, 12), (870, 880, 19), (150, 300, 13), (700, 120, 16)): d = np.maximum(d, q - np.hypot(xx - x, yy - y) + noise * .06)
fill = 1 / (1 + np.exp(-d / 1.6)); edge = np.exp(-np.clip(d, 0, None) / 9) * fill; soft = np.exp(-np.clip(d, 0, None) / 70) * fill
grain = cv2.GaussianBlur(r.standard_normal((N, N)).astype(np.float32), (0, 0), 5) * 5
a = fill * (.46 + .12 * soft + .05 * noise / 40 + .02 * grain) + .34 * edge
cup = np.abs(np.hypot(xx - 640, yy - 520) - 330 + noise * .05); a = np.maximum(a, a * .9 + .3 * np.exp(-(cup / 7) ** 2) * np.clip(.55 + noise / 60, 0, 1))
o = np.dstack([np.full((N, N), v, np.float32) for v in (30, 72, 122)] + [a.clip(0, .92) * 255]).astype(np.uint8)
cv2.imwrite(str(pathlib.Path(__file__).parent / "006/coffee.png"), o, [cv2.IMWRITE_PNG_COMPRESSION, 9])
