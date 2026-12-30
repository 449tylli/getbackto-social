"""Images de fond du Reel 009 : python studio/009-frames.py client.mp4 ongles.jpg rose.jpg dossier_bg   (besoin d'opencv)
client.mp4 : Pixabay 130650 ; ongles.jpg : Unsplash mciNDxIq4J0 (2400 px de large) ; rose.jpg : Unsplash Y14F-1vzVds"""
import pathlib, shutil, sys
import cv2, numpy as np
out = pathlib.Path(sys.argv[4]); shutil.rmtree(out, ignore_errors=True); out.mkdir(parents=True)
W, H = 1080, 1920
nails = cv2.imread(sys.argv[2]); pink = cv2.GaussianBlur(cv2.imread(sys.argv[3]), (0, 0), 14); cap = cv2.VideoCapture(sys.argv[1]); fps = cap.get(cv2.CAP_PROP_FPS)
LUT = np.array([255 * min(1, (v / 255) ** (1 / 1.22) * 1.05) for v in range(256)])  # plus de lumière sur le plan vidéo
# début, fin, source, zoom début, zoom fin, départ dans le clip, flou
CUTS = [(0, 1.7, "nails", 1, 1.07, 0, 0), (1.7, 2.9, "client", 1, 1.03, .6, 0), (2.9, 4.5, "client", 1.06, 1.1, 1.9, 1), (4.5, 8.8, "pink", 1, 1.12, 0, 0),
        (8.8, 13.84, "client", 1.06, 1.12, 4.2, 1), (13.84, 14.85, "client", 1, 1.04, 6.6, 0), (14.85, 17, "low", 1.05, 1, 0, 0)]


def crop(im, z, cx, cy):
    ih, iw = im.shape[:2]; h = min(ih, iw * H / W) / z; w = h * W / H; x = np.clip(iw * cx - w / 2, 0, iw - w); y = np.clip(ih * cy - h / 2, 0, ih - h)
    return cv2.warpAffine(im, np.float32([[W / w, 0, -x * W / w], [0, H / h, -y * H / h]]), (W, H), flags=cv2.INTER_AREA if h > H else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


# à la fin, la photo descend : le mur est prolongé vers le haut pour poser la notification sans cacher un ongle
E = 450; wall = nails[:E].copy(); x0, x1 = 900, 1560; m = np.zeros(2400, np.float32); m[x0:x1] = 1; m = cv2.GaussianBlur(m[None], (0, 0), 40)[0][None, :, None]
wall = (np.roll(wall, 800, 1) * m + wall * (1 - m)).astype(np.uint8); low = np.vstack([wall[::-1], nails])[:3600]

for a, b, src, z0, z1, at, blur in CUTS:
    n0, n1 = round(a * 30), round(b * 30); last = None
    if src == "client": cap.set(cv2.CAP_PROP_POS_FRAMES, round(at * fps)); last = -1
    for k in range(n1 - n0):
        p = k / max(n1 - n0 - 1, 1); z = z0 + (z1 - z0) * p
        if src == "nails": fr = crop(nails, z, .52, .55)
        elif src == "pink": fr = crop(pink, z, .5, .5)
        elif src == "low": fr = crop(low, z, .52, 0)
        else:
            want = int(k / 30 * fps)
            while last < want: ok, im = cap.read(); assert ok; last += 1
            fr = LUT[crop(im, z, 2900 / 3840, .46)].clip(0, 255).astype(np.uint8)
            if blur:
                fr = cv2.GaussianBlur(cv2.resize(fr, (270, 480), interpolation=cv2.INTER_AREA), (0, 0), 7); fr = cv2.GaussianBlur(cv2.resize(fr, (W, H), interpolation=cv2.INTER_CUBIC), (0, 0), 9)
                fr = (fr * .72 + np.array([228, 239, 242]) * .28).astype(np.uint8)  # voile crème
        cv2.imwrite(str(out / f"{n0 + k:04d}.jpg"), fr, [cv2.IMWRITE_JPEG_QUALITY, 95])
