Idée : « A study I just made up : How much she loves her nails ». Une courbe se dessine sur de vraies photos : dans le fauteuil, 1 heure après (elle les montre à tout le monde), jour 3, semaine 3 (les moufles). La demande d'avis arrive en semaine 3, personne ne répond ; l'étoile remonte la courbe : « Ask here. 1 hour after. »

Inspirations (mécanismes seulement, rien de copié) :
- https://newengen.com/insights/instagram-trends/ (1er janvier 2027) : le format « according to a study I just made up », 5 à 10 s, sans son imposé. Ici, l'étude inventée devient une courbe.
- https://chatfuel.com/blog/instagram-reels-trends (29 décembre 2026) : les formats du moment ; beaucoup demandent un visage ou une musique sous licence, celui-ci non.
- https://glossgenius.com/blog/how-to-ask-for-google-reviews et https://getjobber.com/academy/how-to-ask-for-a-review/ : demander juste après la prestation, message de 2 ou 3 lignes ; Google interdit les cadeaux contre un avis (pour la légende).
(Sites d'éditeurs de logiciels : des observations, pas des garanties.)
La courbe est une blague, annoncée comme telle. Le délai d'1 heure est celui de l'app.

Photos : Pexels (licence Pexels)
- https://www.pexels.com/photo/a-hand-with-red-painted-nails-17010954/ (début, page d'avis, couverture)
- https://www.pexels.com/photo/fingers-decorated-with-red-acrylic-nails-17010955/ (dans le fauteuil)
- https://www.pexels.com/photo/woman-hands-with-rings-and-manicure-22487867/ (1 heure après)
- https://www.pexels.com/photo/a-hand-with-red-painted-nails-17010953/ (jour 3, et floue derrière l'app)
- https://www.pexels.com/photo/woman-covering-her-face-with-mittens-14694278/ (semaine 3)
Le fond de certaines photos est prolongé en haut ou en bas. Aucun clip Pixabay retenu : trop sombres ou ongles pas assez beaux.

Musique (Openverse, CC0) : Upbeat loop, mistermender, https://freesound.org/people/mistermender/sounds/512340

Bruitages réels, domaine public (CC0), via Openverse :
- https://freesound.org/s/235669 (stylo, Coonick)
- https://freesound.org/people/Kodack/sounds/271010 (appareil photo)
- https://freesound.org/people/kyles/sounds/455685 (grillons)
Autres effets fabriqués avec Earshot (MIT, sons libres), voir studio/sound/011-upbeat.json

Écrans repris de la vraie app (revisit : MessagesList.tsx, src/lib/messages.ts, ReviewForm.tsx), un peu raccourcis. « Your Nail Studio », Sarah, Emma, le numéro, les dates et la note : des exemples. Les bulles sont des répliques de la mise en scène, pas des témoignages. Le message part seulement quand le pro appuie sur Send.

Refaire : mettre les photos dans un dossier (17010954.jpg… en 2400 px de large, images.pexels.com), studio/011-frames.py, studio/soundtrack.py avec studio/sound/011-upbeat.json, puis limiter les crêtes (ffmpeg -af "aresample=192000,alimiter=limit=-2dB:attack=2:release=60:level=false,aresample=48000"), studio/film.py avec studio/011-made-up-study.html (18 s), puis studio/011-cover.py.
