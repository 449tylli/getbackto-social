Idée : un défi contre la montre que chaque prothésiste ongulaire connaît. La cliente a la main sous la lampe (30 s), le téléphone sonne. Julia est ajoutée à l'agenda avant le bip, et il reste 18 secondes pour une gorgée de café.

Inspirations (mécanismes seulement, rien de copié) :
- https://www.influencers-time.com/time-boxed-challenge-briefs-ftc-safe-creator-content-that-co/ : un minuteur visible à l'écran donne une raison de rester jusqu'au bout ; la rapidité devient l'histoire.
- https://tryvolume.app/working/business-and-marketing/2026-12-19 : au 19 décembre, les formats « vrai appel téléphonique » et « démonstration pas à pas dans une appli » ressortent dans la niche petites entreprises.
- https://chatfuel.com/blog/instagram-reels-trends : 2 à 4 mots à l'écran à la fois, dernière image tenue 2 à 3 secondes.
(Sites d'éditeurs de logiciels : des observations, pas des garanties.)

Plans vidéo : Pexels (licence Pexels)
- https://www.pexels.com/video/a-woman-having-a-manicure-4855856/ (Pavel Danilyuk)
- https://www.pexels.com/video/a-woman-having-a-manicure-4855855/ (Pavel Danilyuk)
- https://www.pexels.com/video/close-up-of-a-woman-drinking-from-a-cup-8027462/ (Ivan S)

Photo des ongles : Unsplash (licence Unsplash), Margarita Yutsaytis
- https://unsplash.com/photos/_jqRpNc96Kg

Musique (Openverse, CC0) : Arcade Aroma, Touda, https://freesound.org/people/Touda/sounds/614130

Bruitages réels, domaine public (CC0), via Openverse :
- https://freesound.org/people/NeoSpica/sounds/504611 (sonnerie)
- https://freesound.org/people/Breviceps/sounds/515295 (vibreur)
- https://freesound.org/people/photogtony/sounds/242006 (bip)
Autres effets fabriqués avec Earshot (MIT, sons libres), voir studio/sound/007-arcade.json

L'écran « Add booking » reprend la vraie fenêtre de l'app (revisit/src/app/dashboard/QuickAdd.tsx). Prénoms, numéro, dates et heures : des exemples. La durée de lampe (30 s) est un exemple : elle dépend du gel et de la lampe.

Refaire : studio/007-frames.py (images de fond), studio/soundtrack.py avec studio/sound/007-arcade.json, studio/film.py avec studio/007-lamp.html (17,9 s), puis studio/007-cover.py.

## Version illustrée (`reel-illustrated.mp4`, `cover-illustrated.jpg`)
Demandée par Lucas, avec 3 captures du compte Instagram niro_ai__ en exemple. Repris : le principe (une scène illustrée, des personnages, une petite histoire, un titre court). Rien de copié : personnages, décor de Malte et couleurs sont des dessins originaux faits en code (studio/007-scene.js).
Même histoire, même musique et même photo d'ongles ; les trois plans vidéo Pexels ne sont pas utilisés.
Refaire : studio/soundtrack.py avec studio/sound/007-illustrated.json, studio/film.py avec studio/007-illustrated.html (dans le dossier de fonds, garder seulement les images 0419 à 0491), puis studio/007-illustrated-cover.py.
