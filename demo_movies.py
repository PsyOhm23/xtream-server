"""Plots, casts, and credits for the generated demo movies.

Each slug matches a poster plate. French and English copy describe the same
picture, so the Xtream detail screen stays aligned with the artwork.
Hero Blender films stay in demo_config.
"""


def _film(rating, director, cast, duration_secs, en, fr):
    return {
        "rating": rating,
        "director": director,
        "cast": cast,
        "duration_secs": duration_secs,
        "overview": {"en": en, "fr": fr},
    }


def copy_for(slug, lang):
    """Curated Xtream copy for one generated movie, or None."""
    film = FILMS.get(slug)
    if not film:
        return None
    return {
        "overview": film["overview"][lang],
        "director": film["director"],
        "cast": film["cast"],
        "rating": film["rating"],
        "duration_secs": film["duration_secs"],
    }


FILMS = {
    "moon_child": _film(
        "8.1", "Lina Okada", "Mina Cho, Eli Navarro, Samira Cole", 6120,
        "A child in a yellow coat climbs a cliff to send a paper boat toward an oversized moon. The village below only sees the light.",
        "Une enfant en manteau jaune grimpe une falaise pour confier un bateau de papier à une lune trop grande. Le village en bas ne voit que la lumière.",
    ),
    "leaf_fox": _film(
        "7.8", "Hugo Perrin", "No dialogue", 5880,
        "An autumn fox made of copper leaves walks a blue forest while the season falls around it. Each step leaves a warmer path.",
        "Un renard d'automne fait de feuilles de cuivre traverse une forêt bleue pendant que la saison tombe autour de lui. Chaque pas laisse une piste plus chaude.",
    ),
    "brass_whale": _film(
        "8.3", "Clara Voss", "Jonas Reed, Amelie Hart", 6540,
        "A brass whale airship drifts over a cliff town at sunset. The crew is looking for a harbor that only appears in pink cloud.",
        "Une baleine de laiton dérive au-dessus d'une ville de falaise au coucher du soleil. L'équipage cherche un port qui n'apparaît que dans les nuages roses.",
    ),
    "book_robot": _film(
        "7.6", "Pavel Novak", "Ivo March, June Adler", 5700,
        "A small robot reads aloud in a bright library and the pictures start walking off the page. The last chapter is still blank.",
        "Un petit robot lit à voix haute dans une bibliothèque claire, et les images se mettent à sortir de la page. Le dernier chapitre est encore blanc.",
    ),
    "red_lantern": _film(
        "7.9", "Mei Tanaka", "Hana Ito, Leo Marsh", 5940,
        "One red lantern floats above a festival canal and refuses to land. The town follows its reflection until morning.",
        "Une lanterne rouge flotte au-dessus d'un canal en fête et refuse de se poser. La ville suit son reflet jusqu'au matin.",
    ),
    "sky_tram": _film(
        "8.0", "Nora Ellis", "Owen Blake, Priya Shah", 6300,
        "A green tram crosses a stone arch between two cloud islands. The last passenger is carrying a ticket for a stop that is not on the line.",
        "Un tramway vert traverse une arche de pierre entre deux îles de nuages. Le dernier passager a un ticket pour un arrêt qui n'est pas sur la ligne.",
    ),
    "night_greenhouse": _film(
        "7.5", "Sofia Alvarez", "Elena Ruiz, Marc Ivers", 5760,
        "At twilight a glasshouse fills with flowers that only open in colored light. The gardener stays to count which ones remember the day.",
        "Au crépuscule, une serre se remplit de fleurs qui ne s'ouvrent qu'en lumière colorée. La jardinière reste pour compter celles qui se souviennent du jour.",
    ),
    "table_elephant": _film(
        "7.4", "Ben Carter", "Lila Moss, Theo Grant", 5520,
        "A tiny elephant lives on a kitchen table and treats every crumb as a landscape. Breakfast becomes an expedition.",
        "Un tout petit éléphant vit sur une table de cuisine et prend chaque miette pour un paysage. Le petit-déjeuner devient une expédition.",
    ),
    "moth_meadow": _film(
        "7.7", "Iris Holm", "No dialogue", 5400,
        "A golden moth crosses a dusk meadow and draws the fireflies into one moving constellation.",
        "Un papillon doré traverse une prairie au crépuscule et rassemble les lucioles en une seule constellation mouvante.",
    ),
    "sky_islands": _film(
        "8.2", "Jonas Feld", "Mara Ellison, Chris Adel", 6660,
        "Floating islands drift above a bright sea. Two cartographers race to draw a map before the islands change places.",
        "Des îles flottantes dérivent au-dessus d'une mer claire. Deux cartographes veulent dessiner la carte avant que les îles ne changent de place.",
    ),
    "terrarium_sunset": _film(
        "7.3", "Hannah Cole", "Ruth Klein, Samir Haddad", 5580,
        "A glass terrarium holds a whole sunset valley. When the lid lifts, the weather inside spills into the room.",
        "Un terrarium de verre contient toute une vallée au couchant. Quand le couvercle se soulève, le temps qu'il contient se répand dans la pièce.",
    ),
    "balloon_valley": _film(
        "7.8", "Mateo Ricci", "Giulia Romano, Paul Reeve", 6000,
        "Hot-air balloons cross a green valley at dawn. One of them is following a river that is not on the festival map.",
        "Des montgolfières traversent une vallée verte à l'aube. L'une d'elles suit une rivière absente de la carte du festival.",
    ),
    "moon_bicycle": _film(
        "7.6", "Kenji Mori", "Aya Mori, Luc Martin", 5640,
        "A child rides a bicycle along a moonlit path that only stays solid while the wheels keep moving.",
        "Un enfant roule à vélo sur un sentier de lune qui ne reste solide que tant que les roues avancent.",
    ),
    "lighthouse_jellyfish": _film(
        "7.9", "Eva Lind", "Nora Blake, Tomas Berg", 5820,
        "Jellyfish rise around a lighthouse and light the water from below. The keeper starts answering their glow.",
        "Des méduses montent autour d'un phare et éclairent l'eau par en dessous. Le gardien se met à répondre à leur lueur.",
    ),
    "koi_canal": _film(
        "7.5", "Aiko Sato", "Ren Sato, Camille Laurent", 5460,
        "Giant koi swim a city canal and rewrite the reflections of the houses. A girl follows the brightest fish home.",
        "Des koïs géants nagent dans un canal de ville et réécrivent le reflet des maisons. Une fille suit le poisson le plus clair jusqu'à chez elle.",
    ),
    "fox_library": _film(
        "7.7", "Helen Ward", "Oscar Lind, Nadia Cherif", 5520,
        "A fox in a work coat sorts brass gears on a hillside bench. The piece it is looking for was catalogued under the wrong machine.",
        "Un renard en manteau de travail trie des engrenages sur un établi à flanc de colline. La pièce qu'il cherche a été rangée sous la mauvaise machine.",
    ),
    "neon_buzzcut": _film(
        "8.4", "Rae Solis", "Mira Chen, Adrian Cole, Noor Hassan", 6780,
        "In a rain of cyan and magenta neon, a courier with a silver buzzcut carries a chip that the city wants back before dawn.",
        "Sous une pluie de néons cyan et magenta, une coursière aux cheveux argent porte une puce que la ville veut récupérer avant l'aube.",
    ),
    "orbital_harbor": _film(
        "8.0", "Ian Keller", "Derek Holm, Vanja Ilic", 7020,
        "Cargo ships dock on a ring above the clouds. One berth is occupied by a vessel that left the registry years ago.",
        "Des cargos s'amarrent sur un anneau au-dessus des nuages. Un quai est occupé par un vaisseau rayé des registres depuis des années.",
    ),
    "rooftop_hero": _film(
        "7.8", "Leila Mansour", "Samir Haddad, June Harper", 6480,
        "A man in a long blue coat stands on a wet rooftop above the night city. Lightning holds in the clouds, and the street below has already gone quiet.",
        "Un homme en long manteau bleu se tient sur un toit mouillé au-dessus de la ville de nuit. L'éclair reste dans les nuages, et la rue en bas s'est déjà tue.",
    ),
    "crescent_ship": _film(
        "8.1", "Marcus Hale", "Elena Varga, Jonah Keller", 6900,
        "A crescent-shaped ship cuts across a pale sky. Its crew has one day to deliver a signal before the moon covers the antenna.",
        "Un vaisseau en croissant traverse un ciel clair. L'équipage a un jour pour livrer un signal avant que la lune ne couvre l'antenne.",
    ),
    "planet_pilot": _film(
        "7.7", "Omar Farid", "Leila Nasser, Hugo Bennett", 6360,
        "A pilot in a red suit waits on a desert pad while a rust-colored planet fills the sky. The next launch window is a sandstorm.",
        "Un pilote en combinaison rouge attend sur une aire désertique pendant qu'une planète ocre remplit le ciel. La prochaine fenêtre de tir est une tempête de sable.",
    ),
    "corridor_man": _film(
        "7.6", "Greta Holm", "Paul Reeve, Amira Soltani", 6240,
        "A man waits in a dark industrial corridor, half hidden by a rusted door. The light on his face comes from a room he has not entered.",
        "Un homme attend dans un couloir industriel sombre, à demi caché par une porte rouillée. La lumière sur son visage vient d'une pièce où il n'est pas entré.",
    ),
    "glow_sphere": _film(
        "8.2", "Nina Petrov", "Kenji Mori, Claire Morel", 6600,
        "A crystal sphere in a white lab starts throwing colored light across the room. The researchers realize it is answering a signal from orbit.",
        "Une sphère de cristal dans un labo blanc projette des lumières colorées. Les chercheurs comprennent qu'elle répond à un signal venu de l'orbite.",
    ),
    "desert_pilot": _film(
        "7.5", "Yara Haddad", "Idris Kane, Sofia Alvarez", 6420,
        "A stranded pilot crosses red dunes toward a crashed wing. The only shade is the wreck, and the radio still clicks on the hour.",
        "Un pilote échoué traverse des dunes rouges vers une aile crashée. La seule ombre est l'épave, et la radio clique encore à chaque heure.",
    ),
    "mars_astronaut": _film(
        "7.9", "Chris Adel", "Jonah Keller, Mara Ellison", 6720,
        "A lone astronaut stands on a bright Martian ridge. The return craft is a white spark, and the dust is already covering the footprints home.",
        "Un astronaute seul se tient sur une crête martienne claire. Le vaisseau de retour n'est qu'une étincelle blanche, et la poussière recouvre déjà les traces du retour.",
    ),
    "neon_city": _film(
        "8.0", "Victor Lang", "Mira Chen, Rae Solis", 6840,
        "A mirrored city stacks neon towers over a wet plaza. Two couriers swap a case in the reflection before the real street notices.",
        "Une ville miroir empile des tours de néon au-dessus d'une place mouillée. Deux coursiers échangent une mallette dans le reflet avant que la vraie rue ne s'en aperçoive.",
    ),
    "cockpit_window": _film(
        "7.8", "Hannah Reid", "Liam Bennett, Maya Patel", 6300,
        "The cockpit seat is empty and the porthole is closed with fog. A shaft of light crosses the dusty console, and the last course is still on the panel.",
        "Le siège du cockpit est vide et le hublot est fermé par la buée. Un rai de lumière traverse la console poussiéreuse, et le dernier cap est encore sur le panneau.",
    ),
    "nebula_whale": _film(
        "8.3", "Sofia Marin", "No dialogue", 6480,
        "A whale made of starlight swims through a violet nebula. A small ship follows, trying to record a song no instrument can hold.",
        "Une baleine de lumière nage dans une nébuleuse violette. Un petit vaisseau la suit pour enregistrer un chant qu'aucun instrument ne peut garder.",
    ),
    "crystal_cave": _film(
        "7.6", "Elena Varga", "Chris Adel, Noor Hassan", 6180,
        "Blue light runs through the roots of a wet tunnel. The crew follows the glow until the passage opens on a second, darker arch.",
        "Une lumière bleue court dans les racines d'un tunnel humide. L'équipe suit la lueur jusqu'à ce que le passage s'ouvre sur une seconde arche, plus sombre.",
    ),
    "eclipse_figure": _film(
        "7.4", "Thomas Berg", "Léa Martin, Oscar Lind", 6060,
        "A figure stands on a white plain as a pale eclipse covers the sun. The shadow arrives before the wind does.",
        "Une silhouette se tient sur une plaine claire pendant qu'une éclipse pâle couvre le soleil. L'ombre arrive avant le vent.",
    ),
    "porthole_earth": _film(
        "7.7", "Claire Moreau", "Camille Laurent, Julien Mercier", 6000,
        "Through a round window, Earth turns beyond a room of dead plants. The station has been quiet long enough for the vines to reach the glass.",
        "Par une fenêtre ronde, la Terre tourne derrière une pièce de plantes mortes. La station est silencieuse depuis assez longtemps pour que les lianes atteignent la vitre.",
    ),
    "arctic_dish": _film(
        "7.5", "Ingrid Sol", "Lars Holm, Nadia Benali", 6120,
        "A polar dish listens under a bright ice sky. The signal it catches is older than the station and warmer than the weather report.",
        "Une antenne polaire écoute sous un ciel de glace clair. Le signal qu'elle capte est plus ancien que la station et plus chaud que la météo.",
    ),
    "rain_woman": _film(
        "7.6", "Lucia Moretti", "Giulia Romano, Marc Ivers", 6480,
        "A woman in a soaked dark coat looks back from a rain-lit alley. The windows behind her stay warm, and the wet stones keep every footstep.",
        "Une femme en manteau sombre trempé se retourne dans une ruelle éclairée par la pluie. Les fenêtres derrière elle restent chaudes, et les pavés mouillés gardent chaque pas.",
    ),
    "doorway_man": _film(
        "7.4", "Rafael Costa", "Hugo Bennett, Nadia Cherif", 6300,
        "A man stands in a dark threshold and watches the hall behind the door. One side of his face is lit, and the person inside has not come forward.",
        "Un homme se tient dans un seuil sombre et surveille le couloir derrière la porte. Un côté de son visage est éclairé, et la personne à l'intérieur ne s'est pas avancée.",
    ),
    "lamp_letter": _film(
        "7.8", "Emma Walsh", "Claire Morel, Paul Reeve", 6420,
        "A woman reads a letter by a single lamp. The page is blank on the back, and the name at the bottom is not the one she expected.",
        "Une femme lit une lettre près d'une seule lampe. Le verso est blanc, et le nom en bas n'est pas celui qu'elle attendait.",
    ),
    "wet_notebook": _film(
        "7.3", "Jonas Reed", "Amelie Hart, Samir Haddad", 6180,
        "A soaked notebook lies on wet cobblestones under the street lamps. The last dry page names a meeting that already happened.",
        "Un carnet trempé repose sur des pavés mouillés sous les lampadaires. La dernière page encore sèche nomme un rendez-vous déjà passé.",
    ),
    "neon_coat": _film(
        "8.0", "Mira Chen", "Rae Solis, Adrian Cole", 6660,
        "A woman with a raised collar stands in neon rain. The lights behind her change color, and the person she is waiting for never steps into the street.",
        "Une femme au col relevé se tient sous la pluie de néons. Les lumières derrière elle changent de couleur, et la personne qu'elle attend ne descend jamais dans la rue.",
    ),
    "dark_kitchen": _film(
        "7.2", "Sofia Alvarez", "Luis Ortega, Hana Suzuki", 6120,
        "A closed kitchen keeps one lamp on above the sink. The chair is pulled out, the phone is left behind, and nobody comes back for it.",
        "Une cuisine fermée garde une lampe allumée au-dessus de l'évier. La chaise est tirée, le téléphone est resté, et personne ne revient le chercher.",
    ),
    "forest_woman": _film(
        "7.7", "Anya Petrov", "Fatou Ndiaye, Kenji Mori", 6540,
        "A woman in a wet coat looks back through a dark forest. The rain has soaked her hair, and the path behind her is already gone.",
        "Une femme en manteau mouillé se retourne dans une forêt sombre. La pluie a trempé ses cheveux, et le sentier derrière elle a déjà disparu.",
    ),
    "snow_cabin": _film(
        "7.9", "Ingrid Sol", "Lars Holm, Nora Ellis", 6600,
        "A frozen cabin keeps one window lit while snow falls through the pines. The tracks to the door stop halfway and start again from the trees.",
        "Une cabane gelée garde une fenêtre allumée pendant que la neige tombe entre les pins. Les traces vers la porte s'arrêtent à mi-chemin et reprennent depuis les arbres.",
    ),
    "rain_alley": _film(
        "7.4", "Diego Alvarez", "Lucia Moretti, Owen Blake", 6240,
        "Rain fills an empty alley and the only light is far ahead. Someone left footprints that stop halfway down the wet stones.",
        "La pluie remplit une ruelle vide et la seule lumière est loin devant. Quelqu'un a laissé des traces qui s'arrêtent au milieu des pavés mouillés.",
    ),
    "hallway_lamp": _film(
        "7.1", "Helen Ward", "Ruth Klein, Joseph Reed", 6060,
        "A green hallway runs under one fluorescent tube. The last door is shut, and the carpet keeps a second set of steps that never reaches it.",
        "Un couloir vert s'étire sous un seul tube fluorescent. La dernière porte est fermée, et la moquette garde une seconde série de pas qui ne l'atteint jamais.",
    ),
    "storm_car": _film(
        "8.1", "Marcus Hale", "Elena Varga, Chris Adel", 6780,
        "A dark car waits on a cliff road while the storm closes the sea. The driver has not left the wheel, and the next bend is already gone in the rain.",
        "Une voiture sombre attend sur une route de falaise pendant que l'orage ferme la mer. Le conducteur n'a pas quitté le volant, et le prochain virage a déjà disparu sous la pluie.",
    ),
    "fog_window": _film(
        "7.0", "Nora Ellis", "Priya Shah, Theo Grant", 5940,
        "A figure stands behind fogged glass at the top of a stair. The shape does not move when the light in the hall comes on.",
        "Une silhouette se tient derrière une vitre embuée en haut d'un escalier. La forme ne bouge pas quand la lumière du couloir s'allume.",
    ),
    "red_headlights": _film(
        "7.8", "Mei Tanaka", "Hana Ito, Leo Marsh", 6480,
        "Red tail lights reflect on the wet floor of a foggy parking hall. The car is waiting, and the driver has not opened the door.",
        "Des feux arrière rouges se reflètent sur le sol mouillé d'un parking dans le brouillard. La voiture attend, et le conducteur n'a pas ouvert la portière.",
    ),
    "pier_bench": _film(
        "7.3", "Eva Lind", "Tomas Berg, Nora Blake", 6000,
        "A wet pier runs into the night, and a coat is left on the last bench. The harbor lights stay on, but no boat comes back for it.",
        "Une jetée mouillée s'enfonce dans la nuit, et un manteau est resté sur le dernier banc. Les lumières du port restent allumées, mais aucun bateau ne revient le chercher.",
    ),
    "desk_lamp": _film(
        "7.2", "Pavel Novak", "Ivo March, June Adler", 5880,
        "Sun through the blinds falls on a cassette recorder and a cold mug. The tape inside is labeled with a conversation that has not happened yet.",
        "Le soleil à travers les stores tombe sur un magnétophone à cassette et une tasse froide. La bande porte le titre d'une conversation qui n'a pas encore eu lieu.",
    ),
    "forest_path": _film(
        "7.5", "Iris Holm", "Mara Ellison, Hugo Perrin", 6120,
        "A red sky opens over a wet forest path. One person walks under an umbrella toward headlights that have stopped in the rain.",
        "Un ciel rouge s'ouvre au-dessus d'un sentier forestier mouillé. Une personne marche sous un parapluie vers des phares arrêtés sous la pluie.",
    ),
    "mist_sauropod": _film(
        "8.2", "Daniel Okonkwo", "Field crew", 6900,
        "A documentary follows a sauropod through a misty fern forest as gold light breaks the canopy. The herd is moving toward water the maps no longer show.",
        "Un documentaire suit un sauropode dans une forêt de fougères brumeuse quand la lumière dorée perce la canopée. Le troupeau va vers une eau que les cartes ne montrent plus.",
    ),
    "waterfall_kayak": _film(
        "8.0", "Camille Laurent", "Julien Mercier, Nadia Benali", 6720,
        "Kayakers approach a giant falls in a green canyon. The river is louder than the radio, and one boat is already below the drop.",
        "Des kayakistes approchent une cascade géante dans un canyon vert. La rivière couvre la radio, et un bateau est déjà sous la chute.",
    ),
    "fossil_skull": _film(
        "7.8", "Helen Ward", "Museum team", 6480,
        "A fossil skull is lifted from pale desert stone. The documentary stays with the brushes, the heat, and the first full view of the jaw.",
        "Un crâne fossile est dégagé d'une pierre désertique claire. Le documentaire reste sur les pinceaux, la chaleur, et la première vue complète de la mâchoire.",
    ),
    "breaching_whale": _film(
        "8.4", "Lars Holm", "Boat crew", 6840,
        "At dawn a whale breaches beside a small research boat. The crew has three days of calm water to finish the song recordings.",
        "À l'aube, une baleine saute près d'un petit bateau de recherche. L'équipage a trois jours d'eau calme pour finir les enregistrements de chants.",
    ),
    "ice_cliff": _film(
        "8.1", "Ingrid Sol", "Climbing team", 6660,
        "Climbers work a blue ice cliff above a bright polar sea. The documentary follows the rope line as the light changes on the ice.",
        "Des grimpeurs travaillent une falaise de glace bleue au-dessus d'une mer polaire claire. Le documentaire suit la cordée pendant que la lumière change sur la glace.",
    ),
    "open_telescope": _film(
        "7.9", "Claire Moreau", "Observatory team", 6540,
        "An observatory dome opens on the Milky Way. The night's target is a faint object the last astronomer logged and never published.",
        "Une coupole d'observatoire s'ouvre sur la Voie lactée. La cible de la nuit est un objet faible que le dernier astronome a noté sans jamais le publier.",
    ),
    "snow_leopard": _film(
        "8.3", "Nadia Benali", "High camp crew", 6780,
        "A snow leopard crosses a bright ridge above the clouds. The camera team waits three days for one clear walk along the skyline.",
        "Une panthère des neiges traverse une crête claire au-dessus des nuages. L'équipe caméra attend trois jours pour un seul passage net sur la ligne de ciel.",
    ),
    "jungle_temple": _film(
        "8.0", "Mateo Ricci", "Field archaeologists", 6600,
        "Roots and orchids cover a jungle temple. The documentary follows the team as sunlight finally reaches the inner court.",
        "Des racines et des orchidées couvrent un temple de jungle. Le documentaire suit l'équipe quand le soleil atteint enfin la cour intérieure.",
    ),
    "ice_peaks": _film(
        "7.7", "Owen Blake", "Ridge team", 6420,
        "White peaks stand over a clear morning. The film stays with the guides as they choose a route the wind has not closed yet.",
        "Des pics blancs se dressent sur un matin clair. Le film reste avec les guides pendant qu'ils choisissent un itinéraire que le vent n'a pas encore fermé.",
    ),
    "potter_hands": _film(
        "7.6", "Sofia Alvarez", "Clay workshop", 6000,
        "Hands shape clay in a bright workshop. The documentary follows one bowl from the wheel to the kiln and the market stall outside.",
        "Des mains façonnent l'argile dans un atelier clair. Le documentaire suit un bol du tour au four, puis jusqu'à l'étal du marché.",
    ),
    "river_delta": _film(
        "8.1", "Amira Soltani", "Boat naturalists", 6720,
        "A golden delta splits into bright channels. The crew films the birds at low tide, when the mud becomes a map of tracks.",
        "Un delta doré se divise en chenaux clairs. L'équipe filme les oiseaux à marée basse, quand la vase devient une carte de traces.",
    ),
    "stone_viaduct": _film(
        "7.8", "Thomas Berg", "Valley hikers", 6360,
        "A night train crosses a stone viaduct under low cloud. The documentary follows the last lit carriage as the valley disappears below the arches.",
        "Un train de nuit traverse un viaduc de pierre sous des nuages bas. Le documentaire suit le dernier wagon éclairé pendant que la vallée disparaît sous les arches.",
    ),
    "underwater_reef": _film(
        "8.2", "Maya Patel", "Dive team", 6540,
        "A dive team follows a bright reef wall. Color returns as the camera drops below the glare, and a turtle crosses the shot without hurry.",
        "Une équipe de plongée suit un tombant de récif clair. La couleur revient sous les reflets, et une tortue traverse le plan sans se presser.",
    ),
    "wind_turbines": _film(
        "7.4", "Jonas Feld", "Hill farmers", 6120,
        "White turbines stand on a misty ridge above the clouds. The film follows the keepers as the fog lifts and the blades come back into view.",
        "Des éoliennes blanches se dressent sur une crête brumeuse au-dessus des nuages. Le film suit les gardiens pendant que le brouillard se lève et que les pales réapparaissent.",
    ),
    "archive_drawers": _film(
        "7.5", "Helen Ward", "Archive staff", 6060,
        "A wall of archive drawers catches the window light. One drawer is warmer than the others, and the card inside names a street that was never built.",
        "Un mur de tiroirs d'archives prend la lumière de la fenêtre. Un tiroir est plus chaud que les autres, et la fiche à l'intérieur nomme une rue qui n'a jamais été construite.",
    ),
    "mountain_road": _film(
        "7.7", "Chris Adel", "Road crew", 6300,
        "A ridge road climbs through bright mountains. The documentary rides with the last bus of the day as clouds fill the valley below.",
        "Une route de crête monte dans des montagnes claires. Le documentaire monte dans le dernier bus du jour pendant que les nuages remplissent la vallée.",
    ),
}
