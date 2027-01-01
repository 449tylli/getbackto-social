"""Images de fond du Reel 011 : python studio/011-frames.py dossier_photos dossier_bg [images par seconde à garder, ex. 1.0,3.2]   (besoin d'opencv)
Photos Pexels (2400 px) : 17010954.jpg 17010955.jpg 22487867.jpg 17010953.jpg 14694278.jpg
Chaque photo est posée en plein écran ; quand il manque un peu de mur ou de table, on prolonge le fond."""
import pathlib, shutil, sys
import cv2, numpy as np
src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); only = [float(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else None
shutil.rmtree(out, ignore_errors=True); out.mkdir(parents=True)
W, H, B, M, DUR = 1080, 1920, .48, 10.2, 18
K = 1.5  # toile de travail plus grande que l'écran : les zooms restent nets


def canvas(name, w, x, y):
    """photo à la largeur w (pixels écran), coin haut gauche en x, y ; haut et bas prolongés"""
    im = cv2.imread(str(src / f"{name}.jpg")); s = w * K / im.shape[1]; im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC)
    x0 = round(-x * K); im = im[:, x0:x0 + round(W * K)]; y0 = round(y * K); h = round(H * K); c = np.zeros((h, im.shape[1], 3), np.float32); a, b = max(y0, 0), min(h, y0 + im.shape[0]); c[a:b] = im[a - y0:b - y0]
    rng = np.random.default_rng(2)
    def extend(edge, inward, n):  # reflet qui s'efface vers une couleur lisse, avec un peu de grain
        row = cv2.GaussianBlur(edge.mean(0, keepdims=True).astype(np.float32), (0, 0), 90, sigmaY=.1); f = np.clip(1 - np.arange(n) / (240 * K), 0, 1)[:, None, None] ** 1.5
        r = cv2.GaussianBlur(inward[:n].astype(np.float32), (0, 0), 14); r = np.vstack([r, np.repeat(r[-1:], max(0, n - len(r)), 0)]); return r * f + row * (1 - f) + rng.normal(0, 1.5, (n, edge.shape[1], 1))
    if a > 0: c[:a] = extend(c[a:a + 30], c[a:2 * a], a)[::-1]
    if b < h: c[b:] = extend(c[b - 30:b], c[:b][::-1], h - b)
    for e in ([a] if a > 0 else []) + ([b] if b < h else []):  # raccord adouci
        n = 50; p = c[max(0, e - 2 * n):e + 2 * n]; g = cv2.GaussianBlur(p, (0, 0), 16); k = np.clip(1 - np.abs(np.arange(len(p)) - min(e, 2 * n)) / n, 0, 1)[:, None, None]; c[max(0, e - 2 * n):e + 2 * n] = g * k + p * (1 - k)
    return c.clip(0, 255).astype(np.uint8)


C = {"hook": canvas("17010954", 1190, -106, 200), "chair": canvas("17010955", 1240, -60, 60), "show": canvas("22487867", 1536, -230, 0), "day3": canvas("17010953", 1180, -60, 0), "mitt": canvas("14694278", 1400, -175, -192)}


def view(c, z, cx=.5, cy=.45, dx=0, dy=0, rot=0):
    m = cv2.getRotationMatrix2D((W * K * cx, H * K * cy), rot, z / K); m[0, 2] += W * cx - W * K * cx + dx; m[1, 2] += H * cy - H * K * cy + dy
    return cv2.warpAffine(c, m, (W, H), flags=cv2.INTER_AREA if z < K else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


ease = lambda x: 1 - (1 - min(1, max(0, x))) ** 3
# début, fin, photo, zoom début, zoom fin, centre
SC = [(0, 5 * B, "hook", 1.0, 1.07, .55, .42), (5 * B, 8 * B, "chair", 1.02, 1.09, .55, .4), (8 * B, 12 * B, "show", 1.0, 1.0, .5, .35), (12 * B, 15 * B, "day3", 1.10, 1.02, .5, .35), (15 * B, M, "mitt", 1.0, 1.10, .5, .33),
      (M, M + 3.5 * B, "show", 1.03, 1.09, .5, .35), (M + 3.5 * B, M + 8.5 * B, "day3", 1.05, 1.1, .5, .35), (M + 8.5 * B, DUR, "hook", 1.05, 1.0, .55, .42)]
FL = [8 * B, 9 * B, 10 * B, 11 * B]  # photos qu'elle prend : petit flash et recadrage
ZF = [1.0, 1.10, 1.03, 1.16]
for n in (range(round(DUR * 30)) if only is None else [round(x * 30) for x in only]):
    t = n / 30 + 1e-4; a, b, name, z0, z1, cx, cy = next(s for s in reversed(SC) if t >= s[0]); p = (t - a) / (b - a); z = z0 + (z1 - z0) * p; rot = 0
    if name == "show" and t < 12 * B:
        i = max(j for j, f in enumerate(FL) if t >= f); z = ZF[i] + .03 * ease((t - FL[i]) / B); rot = (0, -2.2, 1.6, -1.2)[i]; z += .03 if rot else 0
    z += .05 * np.exp(-(t - a) / .07)  # petite impulsion à la coupe
    fr = view(C[name], z, cx, cy, rot=rot)
    if t < 12 * B and name == "show":
        v = .75 * np.exp(-(t - FL[i]) / .05); fr = (fr * (1 - v) + 255 * v).astype(np.uint8)
    if M + 3.5 * B <= t < M + 8.5 * B:  # derrière le téléphone du pro : fond doux
        u = min(1, (t - a) / .2); fr = cv2.GaussianBlur(cv2.resize(fr, (270, 480), interpolation=cv2.INTER_AREA), (0, 0), 6 * u + .1); fr = cv2.resize(fr, (W, H), interpolation=cv2.INTER_CUBIC)
    cv2.imwrite(str(out / f"{n:04d}.jpg"), fr, [cv2.IMWRITE_JPEG_QUALITY, 95])
