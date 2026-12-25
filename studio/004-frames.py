"""Images de fond du Reel 004 : python studio/004-frames.py dossier_clips dossier_bg   (clips Pexels nommés <id>.mp4 ; besoin d'opencv)
La coupe avance quand le téléphone se tait ; à chaque sonnerie, l'image se fige."""
import pathlib, shutil, sys
import cv2, numpy as np
src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); shutil.rmtree(out, ignore_errors=True); out.mkdir(parents=True)
W, H = 1080, 1920  # plein écran
# id, début, fin du mouvement, fin du plan (figé entre les deux), départ dans le clip, vitesse, centre x (0-1), haut du cadre (pixels), largeur gardée au début et à la fin (1 = maximum)
CUTS = [
 (7426668, 0, 1.5, 3, .2, 1.2, .5, 0, 1, 1),
 (7426677, 3, 4, 5.5, 3, 1.2, .5, 0, 1, 1),
 (7426300, 5.5, 6, 7.5, 1.4, 1.2, .63, 0, 1, 1),
 (7426681, 7.5, 8, 9.5, 1, 1.2, .5, 270, .86, .86),
 (7426710, 9.5, 11, 11, 3.6, 1, .56, 0, .95, .78),
 (7426669, 11, 12.5, 12.5, 7, 1.2, .9, 90, .84, .84),
 (7426668, 12.5, 14, 14, 7, 1.2, .5, 0, 1, 1),
 (7426302, 14, 15, 15, 1.15, 1.1, .42, 90, .9, .9),
 (7426674, 15, 16, 16, 5.2, 1.2, .6, 35, .68, .68)]
LUT = np.array([255 * min(1, (v / 255) ** (1 / 1.13) * 1.02) for v in range(256)])  # un peu plus de lumière

f = lambda s: round(s * 30)
for i, a, b, c, at, sp, cx, top, z0, z1 in CUTS:
    cap = cv2.VideoCapture(str(src / f"{i}.mp4")); fps = cap.get(cv2.CAP_PROP_FPS); cap.set(cv2.CAP_PROP_POS_FRAMES, round(at * fps)); n = f(b) - f(a); last = -1
    for k in range(f(c) - f(a)):
        if k < n:
            want = int(k / 30 * sp * fps)
            while last < want: ok, im = cap.read(); assert ok; last += 1
            ih, iw = im.shape[:2]; w = min(iw, ih * W / H) * (z0 + (z1 - z0) * k / max(n - 1, 1)); h = w * H / W
            full = min(iw, ih * W / H) * H / W; x = np.clip(iw * cx - w / 2, 0, iw - w); y = np.clip(top + (full - h) * .3, 0, ih - h)
            fr = cv2.warpAffine(im, np.float32([[W / w, 0, -x * W / w], [0, H / h, -y * H / h]]), (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
            jpg = cv2.imencode(".jpg", LUT[fr].clip(0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 95])[1].tobytes()
        (out / f"{f(a) + k:04d}.jpg").write_bytes(jpg)
