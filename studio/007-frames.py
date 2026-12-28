"""Images de fond du Reel 007 : python studio/007-frames.py dossier_clips dossier_bg   (4855856.mp4, 4855855.mp4, 8027462.mp4 et nails.jpg ; besoin d'opencv)
La lampe s'allume à 0,6 s : c'est là que le minuteur part dans la page."""
import pathlib, shutil, sys
import cv2, numpy as np
src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); shutil.rmtree(out, ignore_errors=True); out.mkdir(parents=True)
W, H = 1080, 1920
# fichier, début, fin dans le Reel, départ, vitesse, zoom au début et à la fin, centre x et y, lumière
CUTS = [("4855856.mp4", 0, 1.675, 1.62, 1.0, 1.0, 1.05, .5, .5, 1.2), ("4855855.mp4", 1.675, 11.72, .6, 1.0, 1.0, 1.06, .64, .5, 1.05), ("8027462.mp4", 11.72, 13.96, 12.55, 1.05, 1.0, 1.05, .5, .6, 1.62), ("nails.jpg", 13.96, 16.4, 0, 0, 1.0, 1.09, .5, .32, 1.05)]
f = lambda s: round(s * 30)
for name, a, b, at, sp, z0, z1, cx, cy, light in CUTS:
    n = f(b) - f(a); last = -1; lut = np.array([255 * (v / 255) ** (1 / light) for v in range(256)]).clip(0, 255).astype(np.uint8)
    if name.endswith("jpg"): im = cv2.imread(str(src / name)); fps = 0
    else: cap = cv2.VideoCapture(str(src / name)); fps = cap.get(cv2.CAP_PROP_FPS); cap.set(cv2.CAP_PROP_POS_FRAMES, round(at * fps))
    for k in range(n):
        while fps and last < int(k / 30 * sp * fps): ok, im = cap.read(); assert ok, (name, k); last += 1
        ih, iw = im.shape[:2]; z = z0 + (z1 - z0) * k / n; w = min(iw, ih * W / H) / z; h = w * H / W; x = np.clip(iw * cx - w / 2, 0, iw - w); y = (ih - h) * cy
        fr = cv2.warpAffine(im, np.float32([[W / w, 0, -x * W / w], [0, H / h, -y * H / h]]), (W, H), flags=cv2.INTER_AREA if w > W else cv2.INTER_LANCZOS4)
        if w < W: fr = cv2.addWeighted(fr, 1.45, cv2.GaussianBlur(fr, (0, 0), 2.2), -.45, 0)  # un peu de netteté après l'agrandissement
        cv2.imwrite(str(out / f"{f(a) + k:04d}.jpg"), lut[fr], [cv2.IMWRITE_JPEG_QUALITY, 95])
