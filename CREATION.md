# Créer un Reel GetBackTo (mode d'emploi pour Claude)

Rythme : 1 Reel par jour. Installation :
- `npm i` (polices), Chrome ou Chromium pour Playwright, ffmpeg.
- `python3 -m venv ev && ev/bin/pip install "earshot[measure] @ git+https://github.com/Leonxlnx/earshot@613c867"`, puis `EARSHOT=ev/bin/earshot ev/bin/python studio/soundtrack.py ...` (hors du dépôt).
- Sites autorisés pour les médias : cdn.pixabay.com, cdn.freesound.org.
- `film.py page.html dossier_bg sortie.mp4 durée son.wav` : `dossier_bg` contient les images 0000.jpg, 0001.jpg… (30 par seconde, 1080x1920) tirées des clips avec ffmpeg.

1. Lire les `post.json` récents : jamais le même sujet, la même accroche ni le même plan vidéo que les 14 derniers.
2. Prendre le prochain sujet libre ci-dessous et chercher ce qui marche en ce moment sur ce thème.
3. Plans : Pixabay (Actions → « Chercher des vidéos et des sons »). Mains, gestes, lieux. Pas de marque visible, pas de faux témoignage. Clips bruts hors du dépôt.
4. Montage : partir de `studio/002-day-off.html` et `studio/film.py`, mais changer la mise en scène. 9 à 18 s, accroche dans la première seconde.
5. Son : `studio/sound/NNN.json` et `studio/soundtrack.py`. Un son par événement visible, musique différente à chaque fois.
6. Regarder des images du rendu avant d'enregistrer. Noter les sources dans `SOURCES.md`.
7. Image de couverture `cover.jpg` (1080x1920) : le titre lisible au centre, car la grille du profil recadre l'image.
8. `post.json` : textes Instagram et Facebook, statut `manual`. **Lucas publie lui-même** : ne jamais mettre `approved`, ne rien publier.
9. Cocher le sujet ci-dessous (✅ + numéro du post).

## Ce qui fait un bon Reel
- S'inspirer de ce qui perce en ce moment dans la niche (barbiers, ongles, salons, petits commerces) : accroche, rythme, format. Reprendre un mécanisme, jamais copier une vidéo, un texte ou un son.
- Noter dans `SOURCES.md` les 2 ou 3 exemples ou articles qui ont inspiré le Reel, et pourquoi.
- Une seule idée par Reel, une situation que le pro a déjà vécue, une fin claire.
- Plans nets, lumineux, variés, en HD minimum. Refuser un plan moyen plutôt que remplir.
- Regarder le rendu image par image et recommencer ce qui n'est pas au niveau du 002.

## Règles de contenu
- Textes en anglais, simples et chaleureux, adressés au pro. Nouvelle identité (crème, vert #103B38, citron sur fond vert seulement).
- Offre : « Free during our pilot in Malta, for at least 30 days ». Aucun prix.
- Messages **prêts à envoyer** : le pro appuie sur Send. Jamais « automatic ». Pas de SMS, d'acompte, d'App Store, de QR code.
- Chiffres = exemples, présentés comme tels. Aucun concurrent nommé.

## Sujets
1. ✅ Jour de repos et messages (002)
2. Le client qui ne vient pas (no-show)
3. Barbier : téléphone qui sonne pendant une coupe
4. « Time to come back » : la cliente régulière qui oublie
5. Le carnet papier contre l'agenda
6. Ajouter un client au téléphone en 10 secondes
7. Pas de commission : tes clients restent les tiens
8. Le lien dans la bio Instagram
9. À domicile : ton adresse reste privée
10. Demander un avis au bon moment
11. Jours de congé : bloqués en un geste
12. Massage : ne plus répondre pendant une séance
13. Tatoueur : trop de DM, pas assez de rendez-vous
14. Annuler sans appeler : le client gère seul
15. Lash et brow : la retouche des 3 semaines
