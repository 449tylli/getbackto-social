# getbackto-social

Publie les posts GetBackTo sur Instagram et Facebook, à l'heure prévue.

- `posts/NNN-nom/post.json` : textes, date (heure de Malte), statut. `media` : la vidéo ou les images JPEG.
- Statuts : `draft` (brouillon) → `approved` (validé) → `publishing` → `published` ou `error`.
- **Seul un post `approved` est publié.** Après une erreur, regarder `results` : ne remettre
  `approved` qu'en retirant de `platforms` le réseau où le post est déjà sorti.
- `studio/` : animations HTML et rendu vidéo.
- Le token Meta est dans Settings → Secrets → Actions, sous `META_PAGE_TOKEN`. **Jamais dans un fichier : ce dépôt est public.**

Tester la connexion sans rien publier : onglet Actions → Publier → Run workflow → `check`.
