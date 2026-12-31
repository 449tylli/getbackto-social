"""Images de fond du Reel 010 : python studio/010-frames.py dossier_photos dossier_bg   (besoin d'opencv)
Photos Pixabay : 604232.jpg 3262717.jpg 1645582.jpg 2757984.jpg 2668329.jpg ; Pexels : 7664093.jpg
Les heurtoirs bougent vraiment : on les découpe, on refait la porte derrière, puis on les soulève et ils retombent."""
import json, pathlib, shutil, sys
import cv2, numpy as np
src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); shutil.rmtree(out, ignore_errors=True); out.mkdir(parents=True)
W, H = 1080, 1920
SCENES = json.loads((pathlib.Path(__file__).parent / "010-scenes.json").read_text())
poly = lambda *p: np.array(p, np.int32) * 2


class Door:
    def __init__(s, name, box, hinge, keep, view, gain=1.0, cut=1280):
        im = cv2.imread(str(src / f"{name}.jpg"))[:cut]; h, w = im.shape[:2]  # cut : la porte est prolongée vers le bas à partir d'ici
        m = np.zeros((h, w), np.uint8)
        if name == "604232":  # laiton olive sur porte rouge : la couleur suffit
            lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB); m = ((cv2.GaussianBlur(lab[..., 1], (0, 0), 1.5) < 152) * 255).astype(np.uint8)
            q = np.zeros_like(m); x, y, bw, bh = box; q[y:y + bh, x:x + bw] = 255; m &= q
            cv2.fillPoly(m, [poly((190, 290), (245, 303), (300, 290), (318, 262), (345, 290), (365, 330), (360, 380), (335, 410), (300, 404), (250, 395), (200, 404), (160, 410), (135, 370), (132, 330), (150, 285), (180, 262))], 0)  # reflets dans l'anneau
            n, lb, st, _ = cv2.connectedComponentsWithStats(m); m = np.where(lb == 1 + st[1:, 4].argmax(), 255, 0).astype(np.uint8)
            m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
        else:
            cv2.grabCut(im, m, box, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_RECT); m = ((m == 1) | (m == 3)).astype(np.uint8) * 255
        k = np.zeros_like(m); cv2.fillPoly(k, [keep], 255); m[k > 0] = 0; m[:hinge] = 0
        big = cv2.dilate(m, np.ones((13, 13), np.uint8)); big[k > 0] = 0
        small = cv2.inpaint(cv2.resize(im, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), cv2.resize(big, None, fx=.5, fy=.5, interpolation=cv2.INTER_NEAREST), 5, cv2.INPAINT_TELEA)
        fill = cv2.GaussianBlur(cv2.resize(small, (w, h), interpolation=cv2.INTER_CUBIC), (0, 0), 3); a = cv2.GaussianBlur(big, (0, 0), 2)[..., None] / 255
        def longer(i, soft):  # bas de porte prolongé, sans rayures
            if i.ndim == 2: return cv2.copyMakeBorder(i, 0, 400, 0, 0, cv2.BORDER_CONSTANT)
            row = cv2.GaussianBlur(i[-40:].mean(0, keepdims=True).astype(np.float32), (0, 0), soft, sigmaY=.1); pad = np.repeat(row, 400, 0); f = np.clip(1 - np.arange(400) / (12 if name == '604232' else 90), 0, 1)[:, None, None]
            pad = i[::-1][:400] * f + pad * (1 - f) + np.random.default_rng(1).normal(0, 1.6, (400, i.shape[1], 1)); return np.vstack([i, pad.clip(0, 255).astype(np.uint8)])
        soft = 40 if name in ("604232", "1645582") else 3; im, m, fill, a = longer(im, soft), longer(m, 0), longer(fill, soft), np.pad(a, ((0, 400), (0, 0), (0, 0)))
        x, y, vh = view; vw = vh * W / H; s.M = np.float32([[W / vw, 0, -x * W / vw], [0, H / vh, -y * H / vh]]); up = lambda i: cv2.warpAffine(i, s.M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        sharp = lambda i: cv2.addWeighted(i, 1.45, cv2.GaussianBlur(i, (0, 0), 2.2), -.45, 0)
        s.bg = np.clip(sharp(up((im * (1 - a) + fill * a).astype(np.uint8))) * gain, 0, 255).astype(np.uint8); s.im = np.clip(sharp(up(im)) * gain, 0, 255).astype(np.uint8)
        s.m = cv2.GaussianBlur(up(m), (0, 0), 1.3).astype(np.float32) / 255; s.h = (hinge - y) * H / vh
        ys, xs = np.nonzero(s.m > .5); s.cx = (xs.min() + xs.max()) / 2; s.L = ys.max() - s.h; s.hw = (xs.max() - xs.min()) / 2

    def frame(s, th):
        """th : angle du heurtoir en radians (0 = posé)"""
        if th < .012: return s.im.copy()
        L, hw, c, p = s.L, s.hw * 1.1, np.cos(th), 1 + .30 * np.sin(th); q = lambda k: s.h + L * k * c * (1 + .12 * np.sin(th))
        P = cv2.getPerspectiveTransform(np.float32([[s.cx - hw, s.h], [s.cx + hw, s.h], [s.cx - hw, s.h + L], [s.cx + hw, s.h + L]]),
                                        np.float32([[s.cx - hw, s.h], [s.cx + hw, s.h], [s.cx - hw * p, q(1)], [s.cx + hw * p, q(1)]]))
        im, m = cv2.warpPerspective(s.im, P, (W, H), flags=cv2.INTER_CUBIC), cv2.warpPerspective(s.m, P, (W, H))
        sh = cv2.warpAffine(m, np.float32([[1, 0, 26 * np.sin(th)], [0, 1, 150 * np.sin(th)]]), (W, H)); sh = cv2.resize(cv2.GaussianBlur(cv2.resize(sh, (270, 480)), (0, 0), 2 + 9 * np.sin(th)), (W, H))
        m = m[..., None]; return (s.bg * (1 - .42 * sh[..., None]) * (1 - m) + im * m).clip(0, 255).astype(np.uint8)


beard = poly((203, 200), (190, 228), (186, 255), (200, 283), (245, 299), (290, 283), (313, 255), (302, 228), (287, 200))
DOORS = {"red": Door("604232", (160, 415, 680, 800), 424, beard, (76, 60, 1480), 1.0, 1212),
         "yellow": Door("3262717", (350, 745, 310, 340), 770, poly((206, 370), (207, 408), (228, 440), (252, 459), (277, 440), (297, 408), (299, 370)), (200, 235, 1010)),
         "green": Door("1645582", (300, 80, 730, 1010), 150, np.array([[520, 100], [760, 100], [745, 330], [660, 395], [560, 380], [505, 280]], np.int32), (268, 50, 1350), 1.1),
         "crimson": Door("2757984", (300, 860, 260, 340), 880, poly((178, 430), (176, 462), (190, 487), (216, 500), (243, 487), (257, 462), (256, 430)), (105, 325, 1160), 1.1)}
stills = {k: cv2.imread(str(src / f"{n}.jpg")) for k, n in (("malta", "2668329"), ("nails", "7664093"))}


def lift(t, knocks, amp):
    """levée rapide juste avant chaque coup, chute, petit rebond"""
    th = 0
    for i, k in enumerate(knocks):
        pre = min(.17, (k - knocks[i - 1]) * .62) if i else .17; a = amp * min(1, pre / .15)
        if k - pre <= t < k: u = (t - k + pre) / pre; th = max(th, a * (np.sin(np.pi / 2 * u / .6) if u < .6 else 1 - ((u - .6) / .4) ** 2))
        elif k <= t < k + .07: th = max(th, a * .14 * np.sin(np.pi * (t - k) / .07))
    return th


def view(im, z, cx, cy, dx=0, dy=0):
    ih, iw = im.shape[:2]; h = min(ih, iw * H / W) / z; w = h * W / H; x = np.clip(iw * cx - w / 2 + dx, 0, iw - w); y = np.clip(ih * cy - h / 2 + dy, 0, ih - h)
    return cv2.warpAffine(im, np.float32([[W / w, 0, -x * W / w], [0, H / h, -y * H / h]]), (W, H), flags=cv2.INTER_AREA if h > H else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


for sc in SCENES:
    a, b, kn = sc["from"], sc["to"], sc.get("knocks", []); n0, n1 = round(a * 30), round(b * 30)
    for n in range(n0, n1):
        t = n / 30; p = (n - n0) / max(n1 - n0 - 1, 1); e = max([np.exp(-(t - k) / .05) for k in kn if t >= k - 1e-3] or [0]); z = sc["z"][0] + (sc["z"][1] - sc["z"][0]) * p + .02 * e
        d = 7 * e * (1 if n % 2 else -1)
        if sc["bg"] in DOORS: D = DOORS[sc["bg"]]; fr = view(D.frame(lift(t, kn, sc.get("amp", .85))), max(z, 1.012), .5, .55, d, -d)
        else:
            fr = view(stills[sc["bg"]], z, *sc["at"], d * .4, 0)
            if sc.get("blur"): fr = cv2.GaussianBlur(cv2.resize(fr, (270, 480), interpolation=cv2.INTER_AREA), (0, 0), 7 * min(1, (t - a) / .2) + .1); fr = cv2.resize(fr, (W, H), interpolation=cv2.INTER_CUBIC); v = .38 * min(1, (t - a) / .2); fr = (fr * (1 - v) + np.array([228, 239, 242]) * v).astype(np.uint8)  # voile crème
        cv2.imwrite(str(out / f"{n:04d}.jpg"), fr, [cv2.IMWRITE_JPEG_QUALITY, 95])
