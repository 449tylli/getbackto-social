#!/usr/bin/env python3
"""Cherche des vidéos libres de droits sur Pixabay.
  MODE=search QUERY="nail salon|barber"  -> liste + planche d'aperçus dans out/
  MODE=sounds QUERY="scissors|salon ambience" -> sons sur Openverse, domaine public (CC0) seulement
  MODE=music  QUERY="funk|disco"          -> vraies musiques d'artistes sur Openverse (https://github.com/WordPress/openverse) :
                                            CC0, domaine public ou CC BY (usage commercial permis ; CC BY = citer l'artiste)
  MODE=photos QUERY="nail art|gel nails"  -> photos Pixabay verticales ou carrées, liste dans les logs
  MODE=fetch  QUERY="123,456"            -> télécharge ces vidéos dans out/
Les clips bruts ne vont jamais dans le dépôt : seulement la vidéo montée."""
import io, json, os, pathlib, sys
import requests
from PIL import Image, ImageDraw

KEY, MODE, QUERY = os.environ.get("PIXABAY_API_KEY", ""), os.environ.get("MODE", "search"), os.environ["QUERY"]
OUT = pathlib.Path("out"); OUT.mkdir(exist_ok=True)
if not KEY and MODE not in ("sounds", "music"):
    sys.exit("Secret PIXABAY_API_KEY absent.")


def api(**p):
    r = requests.get("https://pixabay.com/api/videos/", params={"key": KEY, "safesearch": "true", **p}, timeout=60)
    if r.status_code != 200:  # ne jamais afficher l'adresse : elle contient la clé
        sys.exit(f"Pixabay a répondu {r.status_code} : {r.text[:150].replace(KEY, '***')}")
    return r.json()["hits"]


def line(h):
    m = h["videos"]["medium"]
    return {"id": h["id"], "s": h["duration"], "size": f"{m['width']}x{m['height']}", "tags": h["tags"], "by": h["user"], "page": h["pageURL"], "thumb": h["videos"]["medium"].get("thumbnail"),
            "url": (h["videos"]["large"]["url"] or m["url"])}


if MODE == "sounds":
    for q in [x.strip() for x in QUERY.split("|") if x.strip()][:8]:
        r = requests.get("https://api.openverse.org/v1/audio/", params={"q": q, "license": "cc0,pdm", "page_size": 10}, timeout=60,
                         headers={"User-Agent": "getbackto-social (https://getbackto.eu)"})
        if r.status_code != 200:
            sys.exit(f"Openverse a répondu {r.status_code}")
        for h in r.json()["results"]:
            print(json.dumps({"q": q, "id": h["id"], "title": h["title"], "s": round((h.get("duration") or 0) / 1000, 1), "license": h["license"],
                              "by": h.get("creator"), "page": h["foreign_landing_url"], "url": h["url"]}, ensure_ascii=False))
elif MODE == "music":
    # Jamendo : chansons entières. Freesound : boucles et morceaux courts (Openverse ne les classe pas en « musique »).
    for q in [x.strip() for x in QUERY.split("|") if x.strip()][:8]:
        for extra in ({"source": "jamendo", "category": "music"}, {"source": "freesound"}):
            r = requests.get("https://api.openverse.org/v1/audio/", params={"q": q, "license": "cc0,pdm,by", "page_size": 20, **extra}, timeout=60,
                             headers={"User-Agent": "getbackto-social (https://getbackto.eu)"})
            if r.status_code != 200:
                sys.exit(f"Openverse a répondu {r.status_code} : {r.text[:200]}")
            for h in r.json()["results"]:
                if (h.get("duration") or 0) < 7000: continue
                print(json.dumps({"q": q, "id": h["id"], "title": h["title"], "s": round(h["duration"] / 1000), "license": f"{h['license']} {h.get('license_version')}",
                                  "by": h.get("creator"), "genres": h.get("genres"), "tags": [t["name"] for t in (h.get("tags") or [])][:8], "page": h["foreign_landing_url"],
                                  "url": h["url"], "credit": h.get("attribution")}, ensure_ascii=False))
elif MODE == "photos":
    seen = set()
    for q in [x.strip() for x in QUERY.split("|") if x.strip()][:12]:
        r = requests.get("https://pixabay.com/api/", params={"key": KEY, "q": q, "image_type": "photo", "safesearch": "true", "per_page": 60}, timeout=60)
        if r.status_code != 200:  # ne jamais afficher l'adresse : elle contient la clé
            sys.exit(f"Pixabay a répondu {r.status_code} : {r.text[:150].replace(KEY, '***')}")
        for h in r.json()["hits"]:
            if h["id"] in seen: continue
            seen.add(h["id"])
            print(json.dumps({"q": q, "id": h["id"], "size": f"{h['imageWidth']}x{h['imageHeight']}", "tags": h["tags"], "by": h["user"], "ai": h.get("isAiGenerated"),
                              "page": h["pageURL"], "thumb": h["previewURL"], "url": h["previewURL"].replace("_150.", "_1280.")}, ensure_ascii=False))
elif MODE == "search":
    found, tiles = [], []
    for q in [x.strip() for x in QUERY.split("|") if x.strip()][:12]:
        for h in api(q=q, per_page=int(os.environ.get("PER_PAGE") or 40), video_type="film"):
            if any(f["id"] == h["id"] for f in found):
                continue
            found.append({"q": q, **line(h)}); print(json.dumps(found[-1], ensure_ascii=False))
            try:
                im = Image.open(io.BytesIO(requests.get(h["videos"]["medium"]["thumbnail"], timeout=60).content)).convert("RGB")
            except Exception:
                im = Image.new("RGB", (320, 200))
            im.thumbnail((320, 200)); t = Image.new("RGB", (330, 225), "white"); t.paste(im, (5, 5))
            ImageDraw.Draw(t).text((8, 208), f"{h['id']} {h['duration']}s {q[:22]}", fill="black"); tiles.append(t)
    sheet = Image.new("RGB", (330 * 6, 225 * max(1, -(-len(tiles) // 6))), "white")
    for i, t in enumerate(tiles):
        sheet.paste(t, (i % 6 * 330, i // 6 * 225))
    sheet.save(OUT / "sheet.jpg", quality=82)
    (OUT / "list.json").write_text(json.dumps(found, ensure_ascii=False, indent=1))
else:
    for i in [x.strip() for x in QUERY.split(",") if x.strip().isdigit()][:10]:
        for h in api(id=i):
            with requests.get(h["videos"]["medium"]["url"], timeout=300) as r:
                r.raise_for_status(); (OUT / f"{i}.mp4").write_bytes(r.content)
            print(json.dumps(line(h), ensure_ascii=False))
