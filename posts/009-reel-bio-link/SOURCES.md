Idée : la même cliente, le même soir, deux bios. Avec « DM to book », la conversation dure deux jours et elle va ailleurs. Retour en arrière, une seule ligne change dans la bio, et elle a réservé à 22:48.

Inspirations (mécanismes seulement, rien de copié) :
- https://chatfuel.com/blog/instagram-reels-trends (semaine du 22 au 28 décembre 2026) : le format « Not right now, honey » pose un petit problème, puis une coupe nette montre la réponse. Ici, la coupe est le retour en arrière.
- https://lightreel.ai/blogs/whats-trending-on-instagram (19 au 26 décembre 2026) : montrer le résultat d'abord ; ici, les ongles finis dès la première image.
- https://acuityscheduling.com/learn/how-to-write-a-social-media-bio : « DM to book » comme seule consigne fait perdre du temps et des clientes ; les éléments d'une bio claire (pour la légende).
(Sites d'éditeurs de logiciels : des observations, pas des garanties.)

Plan vidéo : Pixabay (licence Pixabay), SYG_Anime
- https://pixabay.com/videos/id-130650/

Photos : Unsplash (licence Unsplash)
- https://unsplash.com/photos/womans-hand-with-ornate-nails-holding-a-delicate-plant-mciNDxIq4J0 (photo principale, Julia Schuwer ; à la fin, le mur est prolongé vers le haut)
- https://unsplash.com/photos/hand-with-mauve-and-glitter-nails-Y14F-1vzVds (fond de la conversation, floutée, Patricia Hellinger)
- Grille du profil : hvqHtZqNMeI, olHWqqK7OVw, Y14F-1vzVds, Sk-cBSR_BkM, 3AQ_VHXfjEg, 4aEkXAhkAVQ, vtQHwU4F13s, _jqRpNc96Kg (adresses : https://unsplash.com/photos/ + ce code)

Musiques (Openverse, CC0) :
- Avant : Strolling Stripes, code_box, https://freesound.org/people/code_box/sounds/520845
- Après : 2023-06-13 - 164 - 119 bpm - disco funk groove, hardcore scm, https://freesound.org/people/hardcore%20scm/sounds/729781

Bruitage réel, domaine public (CC0) : https://freesound.org/s/235669 (stylo, Coonick)
Autres effets fabriqués avec Earshot (MIT, sons libres), voir studio/sound/009-bio.json

Les écrans de réservation reprennent la vraie page (revisit/src/app/b/[slug]/BookingFlow.tsx). « Your Nail Studio », l'adresse du lien, le prénom, les prix, les nombres, les dates et les heures : des exemples. Le profil est un dessin, sans logo de réseau social.

Refaire : mettre les 9 photos de la grille dans studio/009/g0.jpg à g8.jpg (560x700, hors du dépôt : la photo principale, puis l'ordre ci-dessus), studio/009-frames.py (images de fond), studio/soundtrack.py avec studio/sound/009-bio.json, studio/film.py avec studio/009-bio-link.html (18 s), puis studio/009-cover.py.
