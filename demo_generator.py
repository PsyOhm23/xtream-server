"""Deterministic French and English demo catalogs.

The same stream id always yields the same titles. Nothing is written to disk.
"""

import threading

from faker import Faker

import demo_config
import demo_channels
import demo_movies
import demo_posters
import demo_series

_LOCK = threading.Lock()
_FAKERS = {
    "fr": Faker("fr_FR"),
    "en": Faker("en_US"),
}

_ADDED = "1700000000"


def category_rank(category_id):
    """Home order for a demo category id. Unknown ids stay after the config list."""
    wanted = str(category_id)
    ordered = (
        demo_config.LIVE_CATEGORIES
        + demo_config.VOD_CATEGORIES
        + demo_config.SERIES_CATEGORIES
    )
    for index, category in enumerate(ordered):
        if category["id"] == wanted:
            return index
    return len(ordered)


def is_demo_user(username):
    """Demo accounts are demo, demo_fr, demo_en, and any future demo_* user."""
    return bool(username) and username.lower().startswith("demo")


def language_for(username):
    """English when the username contains 'en' (demo_en). Every other demo user is French."""
    if username and "en" in username.lower():
        return "en"
    return "fr"


def stream_extension(url):
    """Container suffix the app should request for this playback URL."""
    path = (url or "").split("?", 1)[0].lower()
    if path.endswith(".m3u8"):
        return "m3u8"
    if path.endswith(".mov"):
        return "mov"
    return "mp4"


def playback_url(route, stream_id, extension):
    """Live stays on an endless HLS window. Each VOD title keeps its own stream."""
    if route == "live":
        pool = demo_config.LIVE_HLS_STREAMS
        return pool[int(stream_id) % len(pool)]
    for hero in demo_config.HERO_MOVIES:
        if int(hero["stream_id"]) == int(stream_id):
            return hero["stream"]
    pool = demo_config.VOD_STREAMS
    return pool[int(stream_id) % len(pool)]


def build_catalog(username):
    """Return movie, episode, and live rows in the shape the Xtream server already uses."""
    lang = language_for(username)
    videos = []
    videos.extend(_hero_movies(lang))
    videos.extend(_generated_movies(lang))
    videos.extend(_series(lang))
    videos.extend(_live_channels(lang))
    return videos


def _hero_movies(lang):
    rows = []
    for hero in demo_config.HERO_MOVIES:
        copy = hero[lang]
        category = _category(demo_config.VOD_CATEGORIES, hero["category_id"])
        stream_id = int(hero["stream_id"])
        rows.append(_movie_row(
            stream_id=stream_id,
            name=copy["title"],
            year=hero["year"],
            category=category,
            lang=lang,
            overview=_with_credit(copy["overview"]),
            director=copy["director"],
            cast=copy["cast"],
            rating="8.0",
            poster=hero["poster"],
            backdrop=hero.get("backdrop") or "",
            tmdb_id=int(hero["tmdb_id"]),
            duration_secs=int(hero["duration_secs"]),
            added_offset=int(hero.get("added_offset", 0)),
        ))
    return rows


def _generated_movies(lang):
    rows = []
    for category in demo_config.VOD_CATEGORIES:
        for index in range(1, demo_config.MOVIES_PER_CAT + 1):
            stream_id = 20000 + int(category["id"]) * 100 + index
            fields = _seeded(lang, stream_id, "movie")
            entry, poster = _catalog_art("movies", category["id"], index)
            fields["title"] = entry["title"]
            fields["year"] = entry["year"]
            copy = demo_movies.copy_for(entry["slug"], lang)
            if copy:
                fields["overview"] = copy["overview"]
                fields["director"] = copy["director"]
                fields["cast"] = copy["cast"]
                fields["rating"] = copy["rating"]
                fields["duration_secs"] = copy["duration_secs"]
            # Recently added mixes the newest generated films from every row.
            # Sci-Fi and Animation stay off that strip so the home rows are not repeated.
            added_offset = _movie_added_offset(category["id"], index)
            rows.append(_movie_row(
                stream_id=stream_id,
                name=fields["title"],
                year=fields["year"],
                category=category,
                lang=lang,
                overview=fields["overview"],
                director=fields["director"],
                cast=fields["cast"],
                rating=fields["rating"],
                poster=poster,
                backdrop=_title_backdrop(entry["slug"]),
                tmdb_id=0,
                duration_secs=fields["duration_secs"],
                added_offset=added_offset,
            ))
    return rows


def _series(lang):
    rows = []
    for category in demo_config.SERIES_CATEGORIES:
        for index in range(1, demo_config.SERIES_PER_CAT + 1):
            series_id = 30000 + int(category["id"]) * 100 + index
            hero = demo_config.HERO_SERIES.get(series_id)
            show = _seeded(lang, series_id, "series")
            if hero:
                hero_copy = hero[lang]
                show_title = hero_copy["title"]
                show_overview = hero_copy["overview"]
                show_director = hero_copy["director"]
                show_cast = hero_copy["cast"]
                show_rating = hero["rating"]
                show_year = hero["year"]
            else:
                show_title = show["title"]
                show_overview = show["overview"]
                show_director = show["director"]
                show_cast = show["cast"]
                show_rating = show["rating"]
                show_year = show["year"]
            entry, poster = _catalog_art("series", category["id"], index)
            copy = None if hero else demo_series.copy_for(entry["slug"], lang)
            if not hero:
                show_title = entry["title"]
                show_year = entry["year"]
            if copy:
                show_overview = copy["overview"]
                show_director = copy["director"]
                show_cast = copy["cast"]
                show_rating = copy["rating"]
            added_offset = _series_added_offset(category["id"], index)
            backdrop = _title_backdrop(entry["slug"])
            show_meta = _meta(
                title=show_title,
                overview=show_overview,
                director=show_director,
                cast=show_cast,
                rating=show_rating,
                year=show_year,
                poster=poster,
                backdrop=backdrop,
                genre=category[lang],
                tmdb_id=0,
            )
            for season in range(1, demo_config.SEASONS_PER_SERIES + 1):
                hero_episodes = hero[lang]["episodes"].get(season) if hero else None
                copy_episodes = copy["episodes"].get(season) if copy else None
                if hero:
                    season_overview = hero[lang].get("seasons", {}).get(season, "")
                elif copy:
                    season_overview = copy["seasons"].get(season, "")
                else:
                    season_overview = ""
                for episode in range(1, demo_config.EPISODES_PER_SEASON + 1):
                    episode_id = series_id * 100 + season * 10 + episode
                    ep = _seeded(lang, episode_id, "episode")
                    if hero_episodes and episode - 1 < len(hero_episodes):
                        ep_title, ep_overview = hero_episodes[episode - 1]
                    elif copy_episodes:
                        ep_title, ep_overview = copy_episodes[episode - 1]
                    else:
                        ep_title, ep_overview = ep["title"], ep["overview"]
                    title = f"{show_title} - S{season:02d}E{episode:02d} - {ep_title}"
                    source = playback_url("series", episode_id, "")
                    rows.append({
                        "stream_id": episode_id,
                        "_identity": f"demo:episode:{episode_id}",
                        "name": title,
                        "title": title,
                        "episode_title": ep_title,
                        "episode_num": episode,
                        "episode_plot": ep_overview,
                        "episode_image": _episode_still(entry["slug"], season, episode),
                        "season_overview": season_overview,
                        "episode_rating": ep["rating"],
                        "category_name": category[lang],
                        "category_id": category["id"],
                        "kind": "episode",
                        "lang": lang,
                        "container_extension": stream_extension(source),
                        "path": source,
                        "direct_source": "",
                        "added": _added_stamp(added_offset),
                        "duration_secs": demo_config.EPISODE_DURATION_SECS,
                        "meta": show_meta,
                        "series_id": series_id,
                        "season": season,
                        "episode": episode,
                    })
    return rows


def _live_channels(lang):
    rows = []
    for category in demo_config.LIVE_CATEGORIES:
        for index in range(1, demo_config.LIVE_PER_CAT + 1):
            stream_id = 10000 + int(category["id"]) * 100 + index
            channel = demo_channels.CHANNELS[category["id"]][index - 1]
            rows.append({
                "stream_id": stream_id,
                "_identity": f"demo:live:{stream_id}",
                "name": channel["name"],
                "title": channel["name"],
                "category_name": category[lang],
                "category_id": category["id"],
                "kind": "live",
                "lang": lang,
                "container_extension": "m3u8",
                "path": playback_url("live", stream_id, "m3u8"),
                "direct_source": "",
                "added": _ADDED,
                "epg_channel_id": f"ch_{stream_id}",
                "meta": _meta(
                    title=channel["name"],
                    overview=channel[lang],
                    director="",
                    cast="",
                    rating="0",
                    year="",
                    poster=f"/demo-art/channels/{channel['slug']}.jpg",
                    backdrop=_pick(_ALL_BACKDROPS, stream_id),
                    genre=category[lang],
                    tmdb_id=0,
                ),
                "series_id": "",
                "season": None,
                "episode": None,
            })
    return rows


def describe(lang, seed):
    """One deterministic title and description for an EPG slot."""
    title = synthetic_title(lang, int(seed))
    description = _demo_overview(lang, seed, "live")
    return title, description


def _demo_overview(lang, seed, kind):
    """Pick a deterministic curated summary sentence for the demo catalog."""
    pools = demo_config.DEMO_OVERVIEWS.get(lang) or demo_config.DEMO_OVERVIEWS["en"]
    pool = pools.get(kind) or pools["movie"]
    return pool[int(seed) % len(pool)]


def synthetic_title(lang, seed):
    """Adjective plus noun from a closed list. Never a published title."""
    words = demo_config.TITLE_WORDS[lang]
    adjective = words["adjectives"][int(seed) % len(words["adjectives"])]
    noun = words["nouns"][(int(seed) // 7) % len(words["nouns"])]
    if lang == "fr":
        return f"{noun} {adjective}"
    return f"{adjective} {noun}"


def _with_credit(overview):
    credit = demo_config.BLENDER_CREDIT
    text = (overview or "").rstrip()
    if text.endswith(credit):
        return text
    return f"{text} {credit}"


def _movie_added_offset(category_id, index):
    """Keep the recent movie strip colorful and distinct from the first home rows."""
    if category_id == "22" and index <= 4:
        return 480 - index
    if category_id == "23" and index <= 4:
        return 460 - index
    if category_id == "22":
        return 300 - index
    if category_id == "23":
        return 240 - index
    return 0


def _series_added_offset(category_id, index):
    """Recent series stay off the first two home rows and keep distinct posters."""
    if category_id == "32" and index <= 4:
        return 900 - index
    if category_id == "33" and index <= 4:
        return 800 - index
    if category_id == "32":
        return 500 - index
    if category_id == "33":
        return 400 - index
    if category_id == "31":
        return 200 - index
    return 100 - index


def _added_stamp(offset=0):
    return str(int(_ADDED) + int(offset))


def _movie_row(stream_id, name, year, category, lang, overview, director, cast, rating, poster, tmdb_id, duration_secs, backdrop="", added_offset=0):
    display = f"{name} ({year})" if year else name
    source = playback_url("movie", stream_id, "")
    return {
        "stream_id": stream_id,
        "_identity": f"demo:movie:{stream_id}",
        "name": display,
        "title": display,
        "category_name": category[lang],
        "category_id": category["id"],
        "kind": "movie",
        "lang": lang,
        "container_extension": stream_extension(source),
        "path": source,
        "direct_source": "",
        "added": _added_stamp(added_offset),
        "duration_secs": int(duration_secs),
        "meta": _meta(
            title=name,
            overview=overview,
            director=director,
            cast=cast,
            rating=rating,
            year=year,
            poster=poster,
            backdrop=backdrop,
            genre=category[lang],
            tmdb_id=tmdb_id,
        ),
        "series_id": "",
        "season": None,
        "episode": None,
    }


def _meta(title, overview, director, cast, rating, year, poster, backdrop, genre, tmdb_id):
    release = f"{int(year)}-01-01" if year else ""
    return {
        "id": int(tmdb_id) if tmdb_id else 0,
        "title": title,
        "poster": poster,
        "backdrop": backdrop,
        "overview": overview,
        "rating": str(rating),
        "release_date": release,
        "genre": genre,
        "tmdb_genres": [genre] if genre else [],
        "original_title": title,
        "cast": cast,
        "director": director,
        "year": year or "",
    }


def _seeded(lang, seed, kind):
    with _LOCK:
        fake = _FAKERS[lang]
        fake.seed_instance(int(seed))
        title = synthetic_title(lang, int(seed))
        overview = _demo_overview(lang, seed, kind)
        director = fake.name() if kind != "live" else ""
        cast = ", ".join(fake.name() for _ in range(3)) if kind != "live" else ""
        rating = f"{fake.random_int(60, 90) / 10:.1f}"
        year = fake.random_int(1998, 2024)
        duration_secs = fake.random_int(20, 40) * 60
    return {
        "title": title,
        "overview": overview,
        "director": director,
        "cast": cast,
        "rating": rating,
        "year": year,
        "duration_secs": duration_secs,
    }


def _category(categories, category_id):
    for category in categories:
        if category["id"] == str(category_id):
            return category
    return categories[0]


def _episode_still(slug, season, episode):
    """Wide frame for one episode. The series poster stays the cover."""
    return f"/demo-art/episodes/{slug}_s{season:02d}e{episode:02d}.jpg"


def _catalog_art(kind, category_id, index):
    """One plate and the JPEG that already carries its title."""
    pool = demo_posters.MOVIES if kind == "movies" else demo_posters.SERIES
    entry = pool[str(category_id)][index - 1]
    return entry, f"/demo-art/{kind}/{entry['slug']}.jpg"


def _title_backdrop(slug):
    """Wide still that belongs to this title, not a shared category plate."""
    return f"/demo-art/backdrops/{slug}.jpg"


# Live channels still rotate through the shared category stills.
_BACKDROPS = {
    "20": [f"/demo-art/backdrops/anim_{index:02d}.jpg" for index in range(1, 3)],
    "21": [f"/demo-art/backdrops/scifi_{index:02d}.jpg" for index in range(1, 3)],
    "22": [f"/demo-art/backdrops/thriller_{index:02d}.jpg" for index in range(1, 3)],
    "23": [f"/demo-art/backdrops/doc_{index:02d}.jpg" for index in range(1, 3)],
}
_ALL_BACKDROPS = [
    "/demo-art/backdrops/moon_child.jpg",
    "/demo-art/backdrops/neon_buzzcut.jpg",
    "/demo-art/backdrops/rain_woman.jpg",
    "/demo-art/backdrops/mist_sauropod.jpg",
    "/demo-art/backdrops/aurora_photographer.jpg",
    "/demo-art/backdrops/festival_lights.jpg",
    "/demo-art/backdrops/rain_taxi.jpg",
    "/demo-art/backdrops/visor_city.jpg",
]


def _pick(paths, stream_id):
    """Stable art choice. The same id always gets the same file."""
    return paths[(int(stream_id) - 1) % len(paths)]


