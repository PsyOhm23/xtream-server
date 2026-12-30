# Visuels de la démo

Les comptes `demo`, `demo_fr` et `demo_en` servent les JPEG de ce dossier. Les plaques sans titre et les affiches de repli sont dans `demo_plates/`. Les JPEG lettrés sont générés et ignorés par Git, sauf les films Blender et les fonds de catégorie.

## Affiches

`demo_posters.py` décrit chaque image. `title` est le seul titre, en anglais. Il est posé par un calque SVG, puis rastérisé en JPEG 800×1200.

Les plaques brutes sont dans `demo_plates/movies/` et `demo_plates/series/`. Quand la plaque d'origine n'a pas pu être récupérée, `demo_plates/fallback/` garde le poster déjà lettré du catalogue précédent.

```bash
python3 render_demo_art.py
```

`start_server.sh` relance ce rendu avant de servir le catalogue. Huit mises en page tournent dans l'ordre de chaque catégorie (`index % 8`) : `billboard`, `masthead`, `lower_left`, `giant`, `split`, `band`, `right_stack`, `midline`. Un voile derrière un titre doit s'estomper. Un dégradé qui s'arrête net laisse une bande, comme un défaut de rendu.

Chaque titre a aussi un fond 16:9, recadré depuis la plaque ou depuis l'affiche de repli. Les films Blender gardent leurs fonds `hero_*.jpg`.

Les images d'épisodes sont découpées dans la plaque de série. Sans plaque, les stills de repli sont recopiés depuis `demo_plates/fallback/episodes/`.

Les polices viennent du système macOS : Didot, Bodoni, DIN Condensed, Avenir Next Condensed, Futura, Gill Sans, Optima, Copperplate. Le rendu SVG demande `rsvg-convert`. Les affiches Blender `hero_*.jpg` ne passent pas par ce script.

## Chaînes

`demo_channels.py` tient les marques, les couleurs et la phrase courte. Le nom de la chaîne est le même en français et en anglais. Seule la phrase change.

```bash
python3 render_channel_logos.py
```

Les JPEG vont dans `demo_art/channels/{slug}.jpg`. Le catalogue live les utilise à la place des anciennes icônes DiceBear.

## Textes des séries

`demo_series.py` donne, pour chaque série générée, le résumé, un texte par saison, la distribution et douze épisodes, en français et en anglais. Le résumé de la série va dans `plot`. Le texte de saison va dans `seasons[].overview`, `seasons[].plot` et `seasons[].description`, et il ne recopie pas le résumé de la série. La série vitrine boréale reste dans `demo_config.HERO_SERIES`, avec les mêmes champs.

`demo_movies.py` donne, pour chaque film généré, le résumé, le réalisateur, la distribution, la note et la durée, en français et en anglais. Les phrases de `DEMO_OVERVIEWS` restent pour le guide des programmes.
