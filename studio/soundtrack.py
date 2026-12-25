#!/usr/bin/env python3
"""Bande-son d'un Reel : sons fabriqués par Earshot, posés à l'image près, avec musique, mixage et contrôle.
  python studio/soundtrack.py studio/sound/002-day-off.json sortie.wav
Le fichier JSON liste les sons. align : start (attaque sur t), peak (sommet sur t : whoosh), end (finit à t : montée).
Outil : pip install "earshot[measure] @ git+https://github.com/Leonxlnx/earshot@613c867"  (licence MIT, sons libres)"""
import hashlib, json, os, pathlib, subprocess, sys
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
SR = 48000
EAR = os.environ.get("EARSHOT", str(pathlib.Path(sys.executable).parent / "earshot"))
CACHE = pathlib.Path(os.environ.get("SOUND_CACHE", "/tmp/earshot-cache")); CACHE.mkdir(parents=True, exist_ok=True)


def sound(name, **o):
    """Un son Earshot, stéréo, sommet à 1. o : pitch, dur, seed..."""
    args = [x for k, v in sorted(o.items()) for x in (f"--{k}", str(v))]
    f = CACHE / (hashlib.sha1(json.dumps([name, args]).encode()).hexdigest()[:16] + ".wav")
    if not f.exists():
        r = subprocess.run([EAR, "make", "--sound", name, *args, "-o", str(f)], capture_output=True, text=True)
        if r.returncode or not f.exists():
            sys.exit(f"Son impossible : {name} {args}\n{(r.stderr or r.stdout)[-600:]}")
    x, sr = sf.read(f, always_2d=True); assert sr == SR
    x = x if x.shape[1] == 2 else np.repeat(x[:, :1], 2, 1)
    return x / max(np.abs(x).max(), 1e-9)


def recording(url, start=0., cut=1., lp=None):
    """Un vrai enregistrement (Openverse / Freesound, domaine public) : passage choisi, sommet à 1."""
    f = CACHE / (hashlib.sha1(url.encode()).hexdigest()[:16] + ".mp3")
    if not f.exists():
        subprocess.run(["curl", "-sSf", "-m", "120", "-o", str(f), url], check=True)
    af = f"lowpass=f={lp}" if lp else "anull"
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(start), "-t", str(cut), "-i", str(f), "-af", af, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True)
    x = np.frombuffer(r.stdout, np.float32).reshape(-1, 2).astype(float); return x / max(np.abs(x).max(), 1e-9)


def source(c):
    if "url" in c: return recording(c["url"], c.get("in", 0), c.get("cut", 1), c.get("lp"))
    return sound(c["sound"], **{k: c[k] for k in ("pitch", "dur", "seed") if k in c})


def env(x, ms=5):
    n = int(SR * ms / 1000); return np.sqrt(np.convolve((x ** 2).mean(1), np.ones(n) / n, "same"))


def anchor(x, align):
    e = env(x)
    if align == "peak": return int(e.argmax())
    if align == "end": return int(np.nonzero(e > e.max() * .1)[0][-1])
    return int(np.nonzero(e > e.max() * .2)[0][0])


def put(bus, x, t, db=0., pan=0., align="start", fade=None):
    x = x.copy()
    if fade:  # coupe à la durée voulue, sans clic
        x = x[anchor(x, "start"):][:int(fade * SR)]; k = min(len(x), int(.04 * SR)); x[-k:] *= np.linspace(1, 0, k)[:, None]; align = "raw"
    i = round(t * SR) - (0 if align == "raw" else anchor(x, align))
    if i < 0: x, i = x[-i:], 0
    x = x[:max(0, len(bus) - i)] * 10 ** (db / 20) * np.array([1 - max(pan, 0), 1 + min(pan, 0)]); bus[i:i + len(x)] += x


def music(bus, m):
    beat = 60 / m["bpm"]; a, b = m["from"], m["to"]
    for t, n, db in m.get("intro", []): put(bus, sound("note/felt_piano", pitch=n), t, db)
    kick, clap, hat, shk = sound("kick/punch"), sound("clap/group"), sound("hat/closed"), sound("shaker/tick")
    for k in range(int(round((b - a) / beat * 2))):          # une boucle par croche
        t = a + k * beat / 2
        if k % 4 == 0 or k % 16 == 11: put(bus, kick, t, -5)
        if k % 4 == 2: put(bus, clap, t, -13)
        put(bus, hat if k % 2 else shk, t, -21 if k % 2 else -24, .3 if k % 2 else -.3)
        c = m["chords"][min(int((t - a) // (4 * beat)), len(m["chords"]) - 1)]
        if k % 8 in (0, 3, 6):
            put(bus, sound("note/upright_bass", pitch=c[0]), t, -9, fade=beat * .9)
            for j, n in enumerate(c[1:]): put(bus, sound("note/electric_piano", pitch=n), t, -17, (-.35, 0, .35)[j % 3], fade=beat * 1.3)
        if k % 8 in (1, 4, 7): put(bus, sound("note/muted_guitar", pitch=c[1 + k % 3]), t, -18, .4)
    for n in m["final"]: put(bus, sound("note/electric_piano", pitch=n), b, -13)
    put(bus, sound("note/upright_bass", pitch=m["chords"][0][0] if "final_bass" not in m else m["final_bass"]), b, -8)


def pluck(bus, m):
    """Style léger et malicieux : pizzicatos, contrebasse et claquements de doigts, sans batterie. riff : [temps, note, niveau]"""
    beat = 60 / m["bpm"]
    for k, n, *db in m["riff"]: put(bus, sound(m.get("voice", "note/pizzicato"), pitch=n), m["from"] + k * beat, db[0] if db else -9, .25 if int(k * 2) % 2 else -.15)
    for k, n in m.get("bass", []): put(bus, sound("note/upright_bass", pitch=n), m["from"] + k * beat, -7, fade=beat * .8)
    for k in m.get("snaps", []): put(bus, sound("snap/finger"), m["from"] + k * beat, -14, .2)


def groove(bus, m):
    """Boucle libre, par exemple une musique qui s'arrête et repart. tracks : {son, note?, pas (un caractère par double croche, x = joué)} ; line : [double croche, note]"""
    step = 60 / m["bpm"] / 4; loop = m.get("loop", 32)
    for a, b in m["parts"]:
        for k in range(round((b - a) / step)):
            t, i = a + k * step, (k + (round((a - m["parts"][0][0]) / step) if m.get("follow") else 0)) % loop
            for tr in m["tracks"]:
                o = {"pan": tr.get("pan", 0), "fade": min(tr.get("len", 4) * step, b - t)}
                if "steps" in tr and tr["steps"][i % len(tr["steps"])] == "x": put(bus, sound(tr["sound"]), t, tr["db"], **o)
                for j, n in tr.get("line", []):
                    if j == i: put(bus, sound(tr["sound"], pitch=n), t, tr["db"], **o)


def track(bus, m):
    """Une vraie musique (Openverse, CC0 ou CC BY) posée par morceaux. parts : [début, fin dans le Reel, départ dans la musique] ; fade : fondu final"""
    for a, b, at in m["parts"]:
        x = recording(m["url"], at, b - a); k = min(int(.012 * SR), len(x)); x[:k // 3] *= np.linspace(0, 1, k // 3)[:, None]; x[-k:] *= np.linspace(1, 0, k)[:, None]
        if m.get("eq", True):  # un peu plus de clarté sur un téléphone
            x = x + .6 * sosfilt(butter(1, 2500, "highpass", fs=SR, output="sos"), x, axis=0); x /= max(np.abs(x).max(), 1e-9)
        put(bus, x, a, m.get("db", -4), align="raw")


def lufs(wav):
    r = subprocess.run(["ffmpeg", "-i", wav, "-af", "loudnorm=print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
    j = json.loads(r[r.rindex("{"):]); return float(j["input_i"]), float(j["input_tp"])


def main():
    spec, out = json.loads(pathlib.Path(sys.argv[1]).read_text()), sys.argv[2]
    n = int(spec["duration"] * SR); mus, fx = np.zeros((n, 2)), np.zeros((n, 2)); 
    if "bpm" in spec["music"]: music(mus, spec["music"])
    for m in spec.get("grooves", []): groove(mus, m)
    for m in spec.get("tracks", []): track(mus, m)
    for m in spec.get("plucks", []): pluck(mus, m)
    for c in spec["sfx"]:
        put(fx, source(c), c["t"], c.get("db", -10), c.get("pan", 0), c.get("align", "start"), c.get("cut"))
    # la musique s'efface un peu sous les effets marqués "duck"
    g = np.ones(n)
    for c in spec["sfx"]:
        if c.get("duck"):
            t = np.arange(n) / SR - c["t"]; g = np.minimum(g, 1 - (1 - 10 ** (-c["duck"] / 20)) * np.clip(np.minimum((t + .03) / .03, (.55 - t) / .4), 0, 1))
    mix = mus * 10 ** (spec["music"].get("db", 0) / 20) * g[:, None] + fx
    mix = sosfilt(butter(2, 32, "highpass", fs=SR, output="sos"), mix, axis=0)
    k = int(.35 * SR); mix[-k:] *= np.linspace(1, 0, k)[:, None]
    sf.write(out, mix * .5 / np.abs(mix).max(), SR); target = spec.get("lufs", -14)
    x = sf.read(out)[0] * 10 ** ((target - lufs(out)[0]) / 20)
    x = np.where(np.abs(x) > .6, np.sign(x) * (.6 + .27 * np.tanh((np.abs(x) - .6) / .27)), x); sf.write(out, x, SR, subtype="PCM_24")
    i, tp = lufs(out); print(f"volume {i:.1f} LUFS, crête {tp:.1f} dBTP")
    e, me = 20 * np.log10(env(fx, 20) + 1e-6), 20 * np.log10(env(mus * g[:, None] * 10 ** (spec['music'].get('db', 0) / 20), 20) + 1e-6)
    for c in spec["sfx"]:
        if c.get("db", -10) > -26:
            i = int(c["t"] * SR); w = slice(max(0, i - int(.03 * SR)), min(n, i + int(.2 * SR))); d = e[w].max() - me[w].max()
            print(f"{c['t']:6.2f}s {c.get('sound', 'enregistrement')[:20]:<20} {d:+5.1f} dB / musique{'   <- masqué ?' if d < -8 else ''}")


main()
