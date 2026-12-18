"""Poster plates for the demo catalog.

Each row is one picture. `source` "old" is the art stored in git HEAD under
`file`. `source` "new" is the replacement that was written over that file.
The slug names the picture. `title` is the only line drawn on the poster,
and both demo languages use it as the catalog title.
"""


def _art(slug, source, file, title, year):
    return {
        "slug": slug,
        "source": source,
        "file": file,
        "title": title,
        "year": year,
    }


# New plates come first so the home rows show them. The previous plates follow.
MOVIES = {
    "20": [
        _art("moon_child", "new", "anim_01.jpg", "Pale Moon", 2018),
        _art("leaf_fox", "new", "anim_02.jpg", "Autumn Fox", 2016),
        _art("brass_whale", "new", "anim_03.jpg", "Copper Whale", 2021),
        _art("book_robot", "new", "anim_04.jpg", "Reading Robot", 2014),
        _art("red_lantern", "new", "anim_05.jpg", "Lone Lantern", 2019),
        _art("sky_tram", "new", "anim_06.jpg", "Cloud Tram", 2022),
        _art("night_greenhouse", "new", "anim_07.jpg", "Night Greenhouse", 2017),
        _art("table_elephant", "new", "anim_08.jpg", "Tiny Elephant", 2020),
        _art("moth_meadow", "old", "anim_01.jpg", "Golden Moth", 2011),
        _art("sky_islands", "old", "anim_02.jpg", "Floating Isles", 2015),
        _art("terrarium_sunset", "old", "anim_03.jpg", "Golden Terrarium", 2013),
        _art("balloon_valley", "old", "anim_04.jpg", "Balloon Valley", 2009),
        _art("moon_bicycle", "old", "anim_05.jpg", "Moon Bicycle", 2012),
        _art("lighthouse_jellyfish", "old", "anim_06.jpg", "Lighthouse Jelly", 2010),
        _art("koi_canal", "old", "anim_07.jpg", "Koi Canal", 2008),
        _art("fox_library", "old", "anim_08.jpg", "Archive Fox", 2017),
    ],
    "21": [
        _art("neon_buzzcut", "new", "scifi_01.jpg", "Neon Rain", 2023),
        _art("orbital_harbor", "new", "scifi_02.jpg", "Orbital Port", 2020),
        _art("rooftop_hero", "new", "scifi_03.jpg", "Copper Roof", 2024),
        _art("crescent_ship", "new", "scifi_04.jpg", "Steel Crescent", 2019),
        _art("planet_pilot", "new", "scifi_05.jpg", "Red Pilot", 2018),
        _art("corridor_man", "new", "scifi_06.jpg", "Dark Corridor", 2016),
        _art("glow_sphere", "new", "scifi_07.jpg", "White Sphere", 2021),
        _art("desert_pilot", "new", "scifi_08.jpg", "Stranded Pilot", 2015),
        _art("mars_astronaut", "old", "scifi_01.jpg", "Lone Astronaut", 2009),
        _art("neon_city", "old", "scifi_02.jpg", "Mirror City", 2014),
        _art("cockpit_window", "old", "scifi_03.jpg", "Closed Porthole", 2011),
        _art("nebula_whale", "old", "scifi_04.jpg", "Star Whale", 2017),
        _art("crystal_cave", "old", "scifi_05.jpg", "Blue Cavern", 2013),
        _art("eclipse_figure", "old", "scifi_06.jpg", "White Eclipse", 2012),
        _art("porthole_earth", "old", "scifi_07.jpg", "Round Earth", 2007),
        _art("arctic_dish", "old", "scifi_08.jpg", "Polar Dish", 2010),
    ],
    "22": [
        _art("rain_woman", "new", "thriller_01.jpg", "Wet Coat", 2019),
        _art("doorway_man", "new", "thriller_02.jpg", "Dark Threshold", 2016),
        _art("lamp_letter", "new", "thriller_03.jpg", "Yellow Letter", 2014),
        _art("wet_notebook", "new", "thriller_04.jpg", "Soaked Notebook", 2018),
        _art("neon_coat", "new", "thriller_05.jpg", "Raised Collar", 2022),
        _art("dark_kitchen", "new", "thriller_06.jpg", "Closed Kitchen", 2017),
        _art("forest_woman", "new", "thriller_07.jpg", "Wet Forest", 2020),
        _art("snow_cabin", "new", "thriller_08.jpg", "Frozen Cabin", 2015),
        _art("rain_alley", "old", "thriller_01.jpg", "Empty Alley", 2008),
        _art("hallway_lamp", "old", "thriller_02.jpg", "Green Hall", 2011),
        _art("storm_car", "old", "thriller_03.jpg", "Storm Car", 2013),
        _art("fog_window", "old", "thriller_04.jpg", "Fogged Glass", 2009),
        _art("red_headlights", "old", "thriller_05.jpg", "Red Beams", 2016),
        _art("pier_bench", "old", "thriller_06.jpg", "Pier Bench", 2012),
        _art("desk_lamp", "old", "thriller_07.jpg", "Lit Desk", 2010),
        _art("forest_path", "old", "thriller_08.jpg", "Red Path", 2006),
    ],
    "23": [
        _art("mist_sauropod", "new", "doc_01.jpg", "Mist Colossus", 2021),
        _art("waterfall_kayak", "new", "doc_02.jpg", "Giant Falls", 2018),
        _art("fossil_skull", "new", "doc_03.jpg", "Fossil Skull", 2016),
        _art("breaching_whale", "new", "doc_04.jpg", "Dawn Whale", 2019),
        _art("ice_cliff", "new", "doc_05.jpg", "Blue Cliff", 2014),
        _art("open_telescope", "new", "doc_06.jpg", "Open Dome", 2017),
        _art("snow_leopard", "new", "doc_07.jpg", "High Leopard", 2022),
        _art("jungle_temple", "new", "doc_08.jpg", "Root Temple", 2013),
        _art("ice_peaks", "old", "doc_01.jpg", "White Peaks", 2009),
        _art("potter_hands", "old", "doc_02.jpg", "Clay Hands", 2011),
        _art("river_delta", "old", "doc_03.jpg", "Golden Delta", 2015),
        _art("stone_viaduct", "old", "doc_04.jpg", "Lost Viaduct", 2007),
        _art("underwater_reef", "old", "doc_05.jpg", "Deep Reef", 2012),
        _art("wind_turbines", "old", "doc_06.jpg", "Grey Turbines", 2018),
        _art("archive_drawers", "old", "doc_07.jpg", "Secret Drawers", 2010),
        _art("mountain_road", "old", "doc_08.jpg", "Ridge Road", 2005),
    ],
}

# Eight shows per category. Adventure starts with the curated boreal series.
# Original has seven distinct plates; the last show reuses the empty stage.
SERIES = {
    "32": [
        _art("aurora_photographer", "new", "adventure_01.jpg", "Boreal Ridge", 2024),
        _art("rain_tyrannosaur", "new", "adventure_03.jpg", "Rain Jaw", 2018),
        _art("living_chest", "new", "adventure_02.jpg", "Living Chest", 2021),
        _art("turquoise_boat", "old", "adventure_02.jpg", "Clear Lagoon", 2016),
        _art("ridge_tent", "old", "adventure_01.jpg", "High Tent", 2014),
        _art("canyon_road", "old", "adventure_03.jpg", "Ochre Road", 2012),
        _art("acacia_sunset", "old", "adventure_04.jpg", "Golden Tree", 2010),
        _art("rain_map", "new", "adventure_04.jpg", "Soaked Map", 2019),
    ],
    "33": [
        _art("visor_city", "old", "tech_04.jpg", "City Visor", 2022),
        _art("server_woman", "new", "tech_01.jpg", "Round Hall", 2020),
        _art("cliff_train", "old", "tech_03.jpg", "Cliff Train", 2017),
        _art("blue_atrium", "old", "tech_01.jpg", "Blue Atrium", 2015),
        _art("lab_scientist", "new", "tech_03.jpg", "White Coat", 2019),
        _art("radio_bench", "old", "tech_02.jpg", "Radio Bench", 2011),
        _art("monitor_man", "new", "tech_02.jpg", "Dim Screen", 2018),
        _art("dust_console", "new", "tech_04.jpg", "Dead Console", 2013),
    ],
    "31": [
        _art("rain_taxi", "new", "mystery_01.jpg", "Yellow Taxi", 2019),
        _art("coat_chair", "new", "mystery_02.jpg", "Empty Coat", 2016),
        _art("fog_boat", "new", "mystery_03.jpg", "Grey Boat", 2014),
        _art("subway_scarf", "new", "mystery_04.jpg", "Red Scarf", 2021),
        _art("string_map", "old", "mystery_01.jpg", "Pinned Map", 2012),
        _art("yellow_coat", "old", "mystery_02.jpg", "Yellow Slicker", 2010),
        _art("library_ladder", "old", "mystery_03.jpg", "Tall Ladder", 2008),
        _art("red_alley", "old", "mystery_04.jpg", "Red Alley", 2017),
    ],
    "30": [
        _art("spotlight_seat", "new", "original_01.jpg", "Single Seat", 2018),
        _art("wine_glasses", "new", "original_02.jpg", "Two Glasses", 2020),
        _art("stair_shoe", "new", "original_03.jpg", "Lost Shoe", 2015),
        _art("candle_dinner", "old", "original_01.jpg", "Set Table", 2012),
        _art("seaside_bikes", "old", "original_02.jpg", "Sea Bikes", 2011),
        _art("roof_greenhouse", "old", "original_03.jpg", "High Glasshouse", 2016),
        _art("empty_stage", "old", "original_04.jpg", "Empty Stage", 2009),
        _art("empty_stage", "old", "original_04.jpg", "Empty Stage", 2009),
    ],
}
