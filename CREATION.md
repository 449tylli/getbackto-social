# Créer les contenus GetBackTo (mode d'emploi pour Claude)

Rythme : 1 contenu par jour (jour de la semaine à Malte).
- Lundi, mercredi, jeudi, vendredi, dimanche : un Reel.
- Mardi et samedi : un carrousel de 5 à 7 images.

## Carrousel
- Images JPEG 1080x1350 (`01.jpg`, `02.jpg`…), `type` = `carousel` dans `post.json`.
- Image 1 : une accroche qui donne envie de glisser. Ensuite une idée par image, peu de mots, gros texte. Dernière image : appel à l'action et getbackto.eu.
- Un contenu utile à enregistrer (conseils, erreurs à éviter, étapes), pas une publicité.
- Fonds : photos ou images tirées de clips Pixabay, plus les couleurs de la marque. Varier la mise en page. Titres à plus de 100 px des bords : la grille du profil recadre.
- Regarder chaque image avant de livrer.

## Reel
Installation :
- `npm i` (polices), Chrome ou Chromium pour Playwright, ffmpeg.
- `python3 -m venv ev && ev/bin/pip install "earshot[measure] @ git+https://github.com/Leonxlnx/earshot@613c867"`, puis `EARSHOT=ev/bin/earshot ev/bin/python studio/soundtrack.py ...` (hors du dépôt).
- Sites autorisés pour les médias : cdn.pixabay.com, cdn.freesound.org.
- `film.py page.html dossier_bg sortie.mp4 durée son.wav` : `dossier_bg` contient les images 0000.jpg, 0001.jpg… (30 par seconde, 1080x1920) tirées des clips avec ffmpeg.

1. Lire les `post.json` récents : jamais le même sujet, la même accroche ni le même plan vidéo que les 14 derniers.
2. Prendre le prochain sujet libre ci-dessous et chercher ce qui marche en ce moment sur ce thème.
3. Plans : Pixabay (Actions → « Chercher des vidéos et des sons »). Mains, gestes, lieux. Pas de marque visible, pas de faux témoignage. Clips bruts hors du dépôt.
4. Montage : partir de `studio/002-day-off.html` et `studio/film.py`, mais changer la mise en scène. 9 à 18 s, accroche dans la première seconde.
5. Musique : une vraie musique libre d'Openverse (https://github.com/WordPress/openverse), choisie dans `studio/sound/MUSIQUES.md` ou cherchée avec Actions → `music`, posée avec `tracks` (exemple : `studio/sound/004-disco.json`). Bruitages : `studio/sound/NNN.json` et `studio/soundtrack.py`. Un son par événement visible, musique différente à chaque fois.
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

## Style (prioritaire)
- **Images claires et lumineuses.** Pas de vidéo sombre : le 002 est la référence pour le rythme et le montage, pas pour la lumière.
- Rendu humain et simple, jamais « trop IA » ni « luxe » retouché. Fond crème ou vert, emojis Google (Noto) dans les visuels. Vert exact #103B38.
- **Image toujours en plein écran**, Reels et carrousels : jamais dans un cadre ni sur une moitié d'écran. Le texte se pose dessus, en étiquettes, sans cacher les visages ni les ongles.
- **Ongles : de vraies photos, très belles** (finition nette, nail art soigné, lumière claire). Jamais d'ongles dessinés, nus ou abîmés. Pixabay vidéo est pauvre sur ce thème : chercher des photos avec Actions → `photos`, puis sur Pexels et Unsplash (téléchargement depuis images.pexels.com et images.unsplash.com).
- Beaux ongles et nail art, personnes au look naturel. Transitions fluides, musique dynamique.
- **Téléphone à l'écran : toujours un style iPhone (iOS) moderne** : cadre fin, îlot en haut, barre d'état, écran d'appel à boutons ronds, écran verrouillé avec fond d'écran, notifications en verre dépoli. Jamais un simple rectangle avec du texte. Modèle : `#phone` dans `studio/004-four-calls.html`. Pas de logo Apple.
- Cible n° 1 : les nail artists à Malte. Ensuite barbiers, salons, massage, lash et brow, tatoueurs.
- Toujours une idée nouvelle, et de préférence quelque chose d'utile à apprendre pour le pro.
- Contenus sans visage de l'équipe : ne jamais demander à Lucas de se filmer. Pas de prénom ni de signature.

## Légendes
- Deux légendes différentes : Instagram avec « DM us », Facebook avec le lien https://getbackto.eu.
- Hashtags **sur les deux**.
- Ne pas répéter ce qu'on lit déjà sur le visuel : la légende apporte autre chose.

## Livraison
- Reel : `reel.mp4` + `cover.jpg`. Carrousel : toutes les images dans l'ordre.
- Envoyer les fichiers à Lucas, puis un message court en français : « à poster vers 19 h (heure de Malte) », les deux légendes chacune dans son bloc de code, une phrase sur l'idée et ce qui l'a inspirée.
- Une modification demandée : la faire et renvoyer les fichiers. Si elle vaut pour la suite, l'ajouter ici.

## Règles de contenu
- Textes en anglais, simples et chaleureux, adressés au pro. Nouvelle identité (crème, vert #103B38, citron sur fond vert seulement).
- Offre : « Free during our pilot in Malta, for at least 30 days ». Aucun prix.
- Messages **prêts à envoyer** : le pro appuie sur Send. Jamais « automatic ». Pas de SMS, d'acompte, d'App Store, de QR code.
- Chiffres = exemples, présentés comme tels. Aucun concurrent nommé.

## Sujets
1. ✅ Jour de repos et messages (002)
2. ✅ Le client qui ne vient pas (no-show) (003)
3. ✅ Barbier : téléphone qui sonne pendant une coupe (004)
4. ✅ « Time to come back » : la cliente régulière qui oublie (005)
5. ✅ Le carnet papier contre l'agenda (006)
6. ✅ Ajouter un client au téléphone en 10 secondes (007)
7. ✅ Pas de commission : tes clients restent les tiens (008)
8. ✅ Le lien dans la bio Instagram (009)
9. ✅ À domicile : ton adresse reste privée (010)
10. ✅ Demander un avis au bon moment (011)
11. ✅ Jours de congé : bloqués en un geste (012)
12. Massage : ne plus répondre pendant une séance
13. Tatoueur : trop de DM, pas assez de rendez-vous
14. Annuler sans appeler : le client gère seul
15. Lash et brow : la retouche des 3 semaines
