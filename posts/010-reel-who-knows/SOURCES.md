Idée : « Who knows where you live? » On frappe à la porte, et chaque heurtoir a sa façon de frapper : ta mère, ta meilleure amie, le livreur de pizza… puis 1 208 abonnés, parce que l'adresse est dans la bio. La solution : montrer sa zone, donner l'adresse après la réservation. À la fin on frappe encore, et cette fois on sait qui c'est.

Inspirations (mécanismes seulement, rien de copié) :
- https://lightreel.ai/blogs/whats-trending-on-instagram (19 au 26 décembre 2026) : une situation précise dès le premier texte, et la chute gardée pour plus tard. Ici, la liste rassurante, puis les abonnés.
- https://chatfuel.com/blog/instagram-reels-trends (22 au 28 décembre 2026) : des images qui apparaissent une par une à l'écran ; ici, les abonnés.
- https://biz.booksy.com/blog/how-to-open-a-nail-salon-in-your-home : une prothésiste à domicile explique qu'elle ne publie pas son adresse en ligne ; conseil de la donner seulement après avoir vérifié la cliente.
(Sites d'éditeurs de logiciels : des observations, pas des garanties.)

Photos : Pixabay (licence Pixabay)
- https://pixabay.com/photos/door-knocker-old-malta-entrance-604232/ (porte rouge, HardyS)
- https://pixabay.com/photos/caller-number-forty-happy-birthday-3262717/ (porte jaune, TotumRevolutum)
- https://pixabay.com/photos/door-knocker-brass-ornate-green-1645582/ (porte verte, SJPrice)
- https://pixabay.com/photos/dublin-ireland-front-door-2757984/ (porte rose, Medienservice)
- https://pixabay.com/photos/malta-mdina-mediterranean-2668329/ (porte bleue à Mdina, MillerGruppe)
Photo des ongles : Pexels (licence Pexels)
- https://www.pexels.com/photo/a-hand-with-manicured-nails-on-white-textile-7664093/
Les heurtoirs sont animés à partir des photos ; le bas des portes est prolongé.

Musique (Openverse, CC0) : FUNK IT, MadGravityStudio, https://freesound.org/people/MadGravityStudio/sounds/717168

Bruitages réels, domaine public (CC0), via Openverse :
- https://freesound.org/people/kbnevel/sounds/119833 (coups, porte rouge)
- https://freesound.org/people/RutgerMuller/sounds/103998 (coups, porte jaune)
- https://freesound.org/people/cloe.king/sounds/452793 (coups, portes verte et bleue)
- https://freesound.org/people/wjtaylor/sounds/268500 (coups, porte rose)
- https://freesound.org/people/FreqMan/sounds/144510 (coups pressés, abonnés)
- https://freesound.org/people/Breviceps/sounds/465699 (foule)
Autres effets fabriqués avec Earshot (MIT, sons libres), voir studio/sound/010-knocks.json

Écrans repris de la vraie app (revisit : LocationForm.tsx, BookingPageView.tsx, MessagesList.tsx, message de confirmation de src/lib), textes un peu raccourcis. « Your Nail Studio », Sarah, le numéro, l'adresse, les horaires et le nombre d'abonnés : des exemples. L'adresse part seulement quand le pro envoie la confirmation.

Refaire : mettre les photos dans un dossier (604232.jpg, 3262717.jpg… 1280 px ; 7664093.jpg en 2400 px), studio/010-frames.py (images de fond, scènes dans studio/010-scenes.json), studio/soundtrack.py avec studio/sound/010-knocks.json, puis limiter les crêtes (ffmpeg -af "aresample=192000,alimiter=limit=-2dB:attack=2:release=60:level=false,aresample=48000"), studio/film.py avec studio/010-who-knows.html (18 s), puis studio/010-cover.py.
