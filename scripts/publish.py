#!/usr/bin/env python3
"""Publie sur Instagram et Facebook les posts approuvés dont l'heure est passée.

  publish.py --check    vérifie la connexion, ne publie rien
  publish.py --dry-run  montre ce qui partirait, ne publie rien
  publish.py            publie

Sécurité : un post n'est publié que si "status" vaut "approved". Il passe en "publishing"
(enregistré sur GitHub) AVANT l'envoi : en cas de panne, il n'est jamais envoyé deux fois.
"""
import json, os, pathlib, subprocess, sys, time
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
import requests

ROOT = pathlib.Path(__file__).resolve().parent.parent
API = os.environ.get("META_API", "https://graph.facebook.com/v26.0")
TOKEN = os.environ.get("META_PAGE_TOKEN", "")
MALTA = ZoneInfo("Europe/Malta")
MAX_LATE = timedelta(hours=3)
POLL = float(os.environ.get("POLL_SECONDS", "15"))


def call(method, path, **params):
    # Le token part dans l'en-tête, jamais dans l'adresse : il n'apparaît pas dans les journaux.
    kw = {"params": params} if method == "GET" else {"data": params}
    r = requests.request(method, f"{API}/{path}", timeout=120,
                         headers={"Authorization": f"Bearer {TOKEN}"}, **kw)
    body = r.json() if r.content else {}
    if r.status_code >= 400 or "error" in body:
        e = body.get("error", {})
        raise RuntimeError(f"Meta a refusé {path} : {e.get('message', r.status_code)} (code {e.get('code')})")
    return body


def upload(url, file):
    with open(file, "rb") as f:
        r = requests.post(url, data=f, timeout=600, headers={
            "Authorization": f"OAuth {TOKEN}", "offset": "0", "file_size": str(file.stat().st_size)})
    if r.status_code >= 400:
        raise RuntimeError(f"Envoi de la vidéo refusé : {r.text[:300]}")


def account():
    me = call("GET", "me", fields="id,name,instagram_business_account{id,username}")
    ig = me.get("instagram_business_account")
    if not ig:
        raise RuntimeError("Aucun Instagram professionnel relié à cette page Facebook "
                           "(ou le token n'est pas un token de PAGE).")
    return me, ig


def public_url(file):
    repo, sha = os.environ["GITHUB_REPOSITORY"], os.environ["GITHUB_SHA"]
    return f"https://raw.githubusercontent.com/{repo}/{sha}/{file.relative_to(ROOT).as_posix()}"


def wait_ready(container):
    for _ in range(40):
        s = call("GET", container, fields="status_code,status")
        if s.get("status_code") == "FINISHED":
            return
        if s.get("status_code") in ("ERROR", "EXPIRED"):
            raise RuntimeError(f"Instagram n'a pas pu traiter le média : {s.get('status')}")
        time.sleep(POLL)
    raise RuntimeError("Instagram met trop de temps à traiter le média.")


def to_instagram(ig, post, files):
    text = post["caption_instagram"]
    if post["type"] == "reel":
        c = call("POST", f"{ig}/media", media_type="REELS", upload_type="resumable",
                 caption=text, share_to_feed="true")
        upload(c["uri"], files[0])
    elif post["type"] == "image":
        c = call("POST", f"{ig}/media", image_url=public_url(files[0]), caption=text)
    else:
        kids = [call("POST", f"{ig}/media", image_url=public_url(f), is_carousel_item="true")["id"] for f in files]
        for k in kids:
            wait_ready(k)
        c = call("POST", f"{ig}/media", media_type="CAROUSEL", children=",".join(kids), caption=text)
    wait_ready(c["id"])
    return call("POST", f"{ig}/media_publish", creation_id=c["id"])["id"]


def to_facebook(page, post, files):
    text = post["caption_facebook"]
    if post["type"] == "reel":
        s = call("POST", f"{page}/video_reels", upload_phase="start")
        upload(s["upload_url"], files[0])
        call("POST", f"{page}/video_reels", upload_phase="finish", video_id=s["video_id"],
             video_state="PUBLISHED", description=text)
        return s["video_id"]
    ids = [call("POST", f"{page}/photos", url=public_url(f), published="false")["id"] for f in files]
    media = {f"attached_media[{i}]": json.dumps({"media_fbid": x}) for i, x in enumerate(ids)}
    return call("POST", f"{page}/feed", message=text, **media)["id"]


def to_instagram_story(ig, post, files):
    if post["type"] == "reel":
        c = call("POST", f"{ig}/media", media_type="STORIES", upload_type="resumable")
        upload(c["uri"], files[0])
    else:
        c = call("POST", f"{ig}/media", media_type="STORIES", image_url=public_url(files[0]))
    wait_ready(c["id"])
    return call("POST", f"{ig}/media_publish", creation_id=c["id"])["id"]


def to_facebook_story(page, post, files):
    if post["type"] == "reel":
        s = call("POST", f"{page}/video_stories", upload_phase="start")
        upload(s["upload_url"], files[0])
        call("POST", f"{page}/video_stories", upload_phase="finish", video_id=s["video_id"])
        return s["video_id"]
    photo = call("POST", f"{page}/photos", url=public_url(files[0]), published="false")["id"]
    return call("POST", f"{page}/photo_stories", photo_id=photo).get("post_id", photo)


SEND = {"instagram": to_instagram, "facebook": to_facebook,
        "instagram_story": to_instagram_story, "facebook_story": to_facebook_story}


def load(path):
    p = json.loads(path.read_text("utf-8"))
    files = [path.parent / m for m in p["media"]]
    problems = [f"fichier absent : {f.name}" for f in files if not f.is_file()]
    if p["type"] not in ("reel", "image", "carousel"):
        problems.append(f"type inconnu : {p['type']}")
    problems += [f"destination inconnue : {x}" for x in p["platforms"] if x not in SEND]
    if p["type"] == "carousel" and not 2 <= len(files) <= 10:
        problems.append("un carrousel contient 2 à 10 images")
    if p["type"] != "carousel" and len(files) != 1:
        problems.append("un seul média attendu")
    if p["type"] != "reel" and any(f.suffix.lower() not in (".jpg", ".jpeg") for f in files):
        problems.append("Instagram n'accepte que des images JPEG")
    if len(p["caption_instagram"]) > 2200:
        problems.append("texte Instagram trop long (2200 max)")
    if problems:
        raise RuntimeError(f"{path.parent.name} : " + " ; ".join(problems))
    when = datetime.fromisoformat(p["publish_at"])
    return p, files, when if when.tzinfo else when.replace(tzinfo=MALTA)


def save(path, post, message):
    path.write_text(json.dumps(post, ensure_ascii=False, indent=2) + "\n", "utf-8")
    if os.environ.get("GITHUB_ACTIONS") == "true":
        git = lambda *a: subprocess.run(["git", *a], cwd=ROOT, check=True)
        git("add", str(path)); git("commit", "-m", message)
        git("pull", "--rebase"); git("push")


def main():
    if "--check" in sys.argv:
        me, ig = account()
        print(f"OK : page Facebook « {me['name']} », Instagram @{ig['username']}")
        return 0
    dry, now, failed, ready = "--dry-run" in sys.argv, datetime.now(MALTA), False, []
    for path in sorted(ROOT.glob("posts/*/post.json")):
        name = path.parent.name
        try:
            post, files, when = load(path)
        except (RuntimeError, KeyError, ValueError) as e:
            print(f"ERREUR {name} : {e}"); failed = True; continue
        if post["status"] != "approved":
            print(f"{name} : {post['status']}, ignoré")
        elif when > now:
            print(f"{name} : prévu le {when:%d/%m/%Y à %H:%M}")
        elif now - when > MAX_LATE:
            print(f"ERREUR {name} : date dépassée de plus de 3 h, choisir une nouvelle date"); failed = True
        elif dry:
            print(f"{name} : partirait maintenant sur {', '.join(post['platforms'])}")
        else:
            ready.append((path, post, files))
    if ready and not TOKEN:
        print("META_PAGE_TOKEN absent : rien n'est publié, les posts restent en attente.")
        return 0
    if ready:
        me, ig = account()
        for path, post, files in ready:
            name = path.parent.name
            post["status"] = "publishing"
            save(path, post, f"Envoi de {name}")
            results = post.setdefault("results", {})
            for platform in post["platforms"]:
                try:
                    results[platform] = {"id": SEND[platform](ig["id"] if platform.startswith("instagram") else me["id"], post, files)}
                    print(f"{name} : publié sur {platform}")
                except Exception as e:
                    results[platform] = {"error": str(e)[:300]}
                    print(f"ERREUR {name} sur {platform} : {e}"); failed = True
            post["status"] = "error" if any("error" in r for r in results.values()) else "published"
            save(path, post, f"{name} : {post['status']}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
