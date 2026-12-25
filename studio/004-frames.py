"""Images de fond du Reel 004 : python studio/004-frames.py dossier_clips dossier_bg   (clips Pixabay nommés <id>.mp4 ; besoin d'opencv)
La coupe avance quand le téléphone se tait ; à chaque sonnerie, l'image se fige."""
import pathlib, shutil, subprocess, sys
import cv2, numpy as np
src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); shutil.rmtree(out, ignore_errors=True); out.mkdir(parents=True)
W, H = 1080, 1180
# id, début, fin du mouvement, fin du plan (figé entre les deux), départ dans le clip, vitesse, centre x au début et à la fin, hauteur gardée, zone du logo du polo à effacer
CUTS = [
 (39763, 0, 1.5, 3, 2.1, 1.1, .50, .50, 1, (1040, 680, 180, 90)),
 (39761, 3, 4, 5.5, 19.6, 1.2, .68, .68, .95, None),
 (39763, 5.5, 6, 7.5, 16.4, 1.2, .56, .56, 1, None),
 (39763, 7.5, 8, 9.5, 19.7, 1, .56, .56, 1, (1320, 730, 150, 80)),
 (39761, 9.5, 11, 11, 4.2, .8, .25, .70, .95, (310, 790, 130, 75)),
 (39761, 11, 12.5, 12.5, 24.3, 1.15, .56, .56, .95, None),
 (39763, 12.5, 14, 14, 4.2, 1.15, .50, .50, 1, (1030, 700, 170, 100)),
 (39766, 14, 16, 16, 9.0, 1, .76, .76, 1, None)]
LUT = np.array([255 * min(1, ((v / 255) ** (1 / 1.16)) * 1.0 + .03) for v in range(256)])
WARM = np.array([.965, 1.0, 1.045])  # BGR : retire la dominante bleue


def clean(im, box):
    x, y, w, h = box; r = im[y:y + h, x:x + w]; g = cv2.cvtColor(r, cv2.COLOR_BGR2GRAY)
    c = cv2.morphologyEx(g, cv2.MORPH_CLOSE, np.ones((21, 21), np.uint8))
    m = ((c.astype(int) - g > 9) & (c > 135)).astype(np.uint8) * 255; m[:3] = m[-3:] = 0; m[:, :3] = m[:, -3:] = 0
    im[y:y + h, x:x + w] = cv2.inpaint(r, cv2.dilate(m, np.ones((5, 5), np.uint8)), 7, cv2.INPAINT_TELEA)


f = lambda s: round(s * 30)
for i, a, b, c, at, sp, x0, x1, keep, box in CUTS:
    cap = cv2.VideoCapture(str(src / f"{i}.mp4")); fps = cap.get(cv2.CAP_PROP_FPS); n = f(b) - f(a); last = -1; cap.set(cv2.CAP_PROP_POS_FRAMES, round(at * fps)); im = None
    for k in range(f(c) - f(a)):
        if k < n:
            want = int(k / 30 * sp * fps)
            while last < want: ok, im = cap.read(); assert ok; last += 1
            fr = im.copy()
            if box: clean(fr, box)
            h = int(fr.shape[0] * keep); w = int(h * W / H); p = k / max(n - 1, 1); p = p * p * (3 - 2 * p); x = int(np.clip(fr.shape[1] * (x0 + (x1 - x0) * p) - w / 2, 0, fr.shape[1] - w))
            fr = cv2.resize(fr[:h, x:x + w], (W, H), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
            fr = LUT[fr.clip(0, 255).astype(np.uint8)] * WARM; fr = fr.clip(0, 255).astype(np.uint8)
            jpg = cv2.imencode(".jpg", fr, [cv2.IMWRITE_JPEG_QUALITY, 95])[1].tobytes()
        (out / f"{f(a) + k:04d}.jpg").write_bytes(jpg)
