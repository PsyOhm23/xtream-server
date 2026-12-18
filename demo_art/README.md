# Visuels de la démo

Les comptes `demo`, `demo_fr` et `demo_en` servent les JPEG de ce dossier. Seuls les rendus finaux sont versionnés. Les plaques et autres fichiers de travail restent dans `build/`, ignoré par Git.

## Affiches

`demo_posters.py` décrit chaque image. `title` est le seul titre, en anglais. Il est peint sur l'affiche et repris tel quel dans les deux langues du catalogue.

Les plaques sans titre sont dans `build/poster-plates/movies/` et `build/poster-plates/series/`. Sans elles, les titres ne peuvent pas être régénérés.

```bash
python3 render_demo_posters.py
```

Le script écrit `demo_art/movies/{slug}.jpg` et `demo_art/series/{slug}.jpg` en 800×1200 (2:3), le ratio des affiches TMDB. Un cadre plus large est recadré dans la carte et coupe le titre. Huit mises en page tournent dans l'ordre de chaque catégorie (`index % 8`) : `billboard`, `masthead`, `lower_left`, `giant`, `split`, `band`, `right_stack`, `midline`. Un voile derrière un titre doit s'estomper des deux côtés. Un dégradé qui s'arrête net laisse une bande horizontale, comme un défaut de rendu.

Les images d'épisodes ne réutilisent pas l'affiche. `python3 render_episode_stills.py` découpe douze cadres 16:9 dans chaque plaque, puis pose un léger lavis de couleur ou un miroir horizontal. Les fichiers vont dans `demo_art/episodes/{slug}_s01e01.jpg`.

Les polices viennent du système macOS : Didot, Bodoni, DIN Condensed, Avenir Next Condensed, Futura, Gill Sans, Optima, Copperplate. Les affiches Blender `hero_*.jpg` ne passent pas par ce script.

## Chaînes

`demo_channels.py` tient les marques, les couleurs et la phrase courte. Le nom de la chaîne est le même en français et en anglais. Seule la phrase change.

```bash
python3 render_channel_logos.py
```

Les JPEG vont dans `demo_art/channels/{slug}.jpg`. Le catalogue live les utilise à la place des anciennes icônes DiceBear.

## Textes des séries

`demo_series.py` donne, pour chaque série générée, le résumé, un texte par saison, la distribution et douze épisodes, en français et en anglais. Le résumé de la série va dans `plot`. Le texte de saison va dans `seasons[].overview`, `seasons[].plot` et `seasons[].description`, et il ne recopie pas le résumé de la série. La série vitrine boréale reste dans `demo_config.HERO_SERIES`, avec les mêmes champs. Les phrases de `DEMO_OVERVIEWS` servent aux films et au guide des programmes.
