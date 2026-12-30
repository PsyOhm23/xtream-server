import base64
import os
import unittest
from datetime import datetime, timezone

os.environ.setdefault(
    "XTREAM_CONFIG",
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "config.example.json"),
)

import demo_channels
import demo_config
import demo_epg
import demo_generator
import demo_movies
import demo_posters
import demo_series
import render_demo_art
import server


class TestDemoCatalog(unittest.TestCase):
    def test_same_id_stays_stable_across_builds(self):
        first = demo_generator.build_catalog("demo_fr")
        second = demo_generator.build_catalog("demo_fr")
        self.assertEqual(
            [(item["stream_id"], item["name"]) for item in first],
            [(item["stream_id"], item["name"]) for item in second],
        )

    def test_language_follows_the_username(self):
        self.assertEqual(demo_generator.language_for("demo_en"), "en")
        self.assertEqual(demo_generator.language_for("demo_fr"), "fr")
        self.assertEqual(demo_generator.language_for("demo"), "fr")
        french = demo_generator.build_catalog("demo_fr")
        english = demo_generator.build_catalog("demo_en")
        fr_live = next(item for item in french if item["kind"] == "live")
        en_live = next(item for item in english if item["stream_id"] == fr_live["stream_id"])
        self.assertEqual(fr_live["category_name"], "Divertissement")
        self.assertEqual(en_live["category_name"], "Entertainment")
        self.assertEqual(fr_live["name"], en_live["name"])
        self.assertNotEqual(fr_live["meta"]["overview"], en_live["meta"]["overview"])

    def test_heroes_lead_vod_and_keep_real_tmdb_ids(self):
        movies = [item for item in demo_generator.build_catalog("demo") if item["kind"] == "movie"]
        heroes = movies[:6]
        self.assertEqual([item["stream_id"] for item in heroes], [2001, 2002, 2003, 2004, 2005, 2006])
        self.assertEqual(
            [item["meta"]["id"] for item in heroes],
            [45745, 133701, 10378, 358332, 593048, 891761],
        )
        self.assertEqual(heroes[0]["name"], "Sintel (2010)")
        self.assertTrue(heroes[0]["meta"]["overview"].endswith(demo_config.BLENDER_CREDIT))
        self.assertEqual(heroes[5]["name"], "Sprite Fright (2021)")
        self.assertEqual(heroes[5]["category_id"], "22")
        self.assertEqual(heroes[0]["meta"]["poster"], "/demo-art/movies/hero_sintel.jpg")
        self.assertEqual(heroes[0]["meta"]["backdrop"], "/demo-art/backdrops/hero_sintel.jpg")
        generated = movies[6:]
        self.assertEqual(len(generated), len(demo_config.VOD_CATEGORIES) * demo_config.MOVIES_PER_CAT)
        self.assertTrue(all(item["meta"]["id"] == 0 for item in generated))
        self.assertTrue(all(item["meta"]["poster"].startswith("/demo-art/movies/") for item in generated))
        self.assertTrue(all(item["meta"]["backdrop"].startswith("/demo-art/backdrops/") for item in generated))
        animation = [item for item in generated if item["category_id"] == "20"]
        self.assertEqual(len({item["meta"]["poster"] for item in animation}), len(animation))
        self.assertEqual(len({item["meta"]["backdrop"] for item in generated}), len(generated))
        self.assertTrue(all(item["meta"]["overview"] for item in generated))
        self.assertTrue(all(item["meta"]["director"] for item in generated))
        titles = {
            entry["title"]
            for entries in demo_posters.MOVIES.values()
            for entry in entries
        }
        english = {
            item["stream_id"]: item
            for item in demo_generator.build_catalog("demo_en")
            if item["kind"] == "movie"
        }
        for item in generated:
            self.assertIn(item["meta"]["title"], titles)
            self.assertTrue(item["meta"]["poster"].endswith(".jpg"))
            self.assertNotIn("_fr.jpg", item["meta"]["poster"])
            other = english[item["stream_id"]]
            self.assertEqual(item["meta"]["poster"], other["meta"]["poster"])
            self.assertEqual(item["meta"]["backdrop"], other["meta"]["backdrop"])
            self.assertEqual(item["meta"]["title"], other["meta"]["title"])
            slug = item["meta"]["poster"].rsplit("/", 1)[-1][:-4]
            copy = demo_movies.copy_for(slug, "fr")
            self.assertIsNotNone(copy)
            self.assertEqual(item["meta"]["overview"], copy["overview"])
            self.assertEqual(item["meta"]["director"], copy["director"])

    def test_recent_rows_do_not_repeat_the_home_categories(self):
        catalog = demo_generator.build_catalog("demo_fr")
        movies = [item for item in catalog if item["kind"] == "movie"]
        recent_movies = sorted(movies, key=lambda item: (-int(item["added"]), movies.index(item)))[:8]
        movies_by_category = {}
        for item in movies:
            movies_by_category.setdefault(item["category_id"], []).append(item)
        movie_order = sorted(movies_by_category, key=demo_generator.category_rank)
        recent_movie_art = {item["meta"]["poster"] for item in recent_movies}
        for category_id in movie_order[:2]:
            row_art = {item["meta"]["poster"] for item in movies_by_category[category_id][:8]}
            self.assertFalse(recent_movie_art & row_art)

        shows = []
        seen = set()
        for item in catalog:
            if item["kind"] != "episode" or item["series_id"] in seen:
                continue
            seen.add(item["series_id"])
            shows.append(item)
        recent_shows = sorted(shows, key=lambda item: (-int(item["added"]), shows.index(item)))[:8]
        shows_by_category = {}
        for item in shows:
            shows_by_category.setdefault(item["category_id"], []).append(item)
        series_order = sorted(shows_by_category, key=demo_generator.category_rank)
        recent_series_art = [item["meta"]["poster"] for item in recent_shows]
        self.assertEqual(len(recent_series_art), len(set(recent_series_art)))
        for category_id in series_order[:2]:
            row_art = {item["meta"]["poster"] for item in shows_by_category[category_id][:8]}
            self.assertFalse(set(recent_series_art) & row_art)

    def test_series_shape_and_channel_count(self):
        videos = demo_generator.build_catalog("demo_fr")
        live = [item for item in videos if item["kind"] == "live"]
        self.assertEqual(len(live), len(demo_config.LIVE_CATEGORIES) * demo_config.LIVE_PER_CAT)
        self.assertEqual(live[0]["name"], "Nova")
        self.assertEqual(live[0]["meta"]["poster"], "/demo-art/channels/nova.jpg")
        self.assertEqual(
            len({item["meta"]["poster"] for item in live}),
            len(live),
        )
        self.assertEqual(live[0]["epg_channel_id"], f"ch_{live[0]['stream_id']}")
        series_id = 30000 + 30 * 100 + 1
        episodes = [item for item in videos if item["series_id"] == series_id]
        self.assertEqual(len(episodes), demo_config.SEASONS_PER_SERIES * demo_config.EPISODES_PER_SEASON)
        self.assertEqual(episodes[0]["duration_secs"], 1800)
        self.assertEqual(episodes[0]["container_extension"], "mp4")
        self.assertTrue(episodes[0]["meta"]["poster"].startswith("/demo-art/series/"))
        self.assertNotEqual(episodes[0]["episode_image"], episodes[0]["meta"]["poster"])
        self.assertEqual(
            len({item["episode_image"] for item in episodes}),
            len(episodes),
        )

    def test_series_plots_belong_to_the_show(self):
        slugs = {
            entry["slug"]
            for entries in demo_posters.SERIES.values()
            for entry in entries
        }
        self.assertEqual(len(slugs), len({entry["slug"] for entries in demo_posters.SERIES.values() for entry in entries}))
        self.assertEqual(slugs - set(demo_series.SHOWS), {"aurora_photographer"})
        self.assertIn("festival_lights", slugs)
        english = [
            item for item in demo_generator.build_catalog("demo_en")
            if item["series_id"] == 33202
        ]
        french = [
            item for item in demo_generator.build_catalog("demo_fr")
            if item["series_id"] == 33202
        ]
        expected = demo_series.copy_for("rain_tyrannosaur", "en")
        self.assertEqual(english[0]["meta"]["title"], "Rain Jaw")
        self.assertEqual(english[0]["meta"]["overview"], expected["overview"])
        self.assertEqual(english[0]["episode_title"], expected["episodes"][1][0][0])
        self.assertEqual(english[0]["episode_plot"], expected["episodes"][1][0][1])
        self.assertNotEqual(french[0]["meta"]["overview"], english[0]["meta"]["overview"])
        self.assertEqual(len({item["episode_title"] for item in english}), 12)

    def test_hero_series_uses_curated_copy_in_both_languages(self):
        fr_episodes = [item for item in demo_generator.build_catalog("demo_fr") if item["series_id"] == 33201]
        en_episodes = [item for item in demo_generator.build_catalog("demo_en") if item["series_id"] == 33201]
        self.assertEqual(len(fr_episodes), 12)
        self.assertEqual(len(en_episodes), 12)
        self.assertEqual(fr_episodes[0]["meta"]["title"], "Boreal Ridge")
        self.assertEqual(en_episodes[0]["meta"]["title"], "Boreal Ridge")
        self.assertEqual(fr_episodes[0]["episode_title"], "Camp de base")
        self.assertEqual(en_episodes[0]["episode_title"], "Base Camp")
        self.assertEqual(fr_episodes[-1]["season"], 2)
        self.assertEqual(en_episodes[-1]["episode_title"], "Final Camp")
        self.assertNotEqual(fr_episodes[0]["meta"]["overview"], fr_episodes[0]["season_overview"])
        self.assertNotEqual(fr_episodes[0]["season_overview"], fr_episodes[-1]["season_overview"])
        self.assertIn("/demo-art/episodes/aurora_photographer_s01e01.jpg", fr_episodes[0]["episode_image"])
        self.assertNotEqual(fr_episodes[0]["episode_image"], fr_episodes[1]["episode_image"])


class TestDemoApi(unittest.TestCase):
    def setUp(self):
        render_demo_art.ensure()
        server._catalog_cache.clear()
        server._catalog_cache.update({
            "library_mtime": None,
            "built": 0,
            "refreshing": False,
            "videos": None,
            "categories": None,
            "by_id": {},
        })
        self.client = server.app.test_client()

    def test_login_categories_and_filtered_streams(self):
        login = self.client.get("/player_api.php?username=demo_fr&password=demo_fr")
        self.assertEqual(login.status_code, 200)
        self.assertEqual(login.get_json()["user_info"]["status"], "Active")

        categories = self.client.get("/player_api.php?username=demo_fr&password=demo_fr&action=get_vod_categories")
        ids = [row["category_id"] for row in categories.get_json()]
        self.assertEqual(ids, ["21", "20", "22", "23"])
        self.assertEqual(categories.get_json()[0]["category_name"], "Science-Fiction")

        english = self.client.get("/player_api.php?username=demo_en&password=demo_en&action=get_live_categories")
        self.assertEqual(
            [row["category_name"] for row in english.get_json()],
            ["Entertainment", "Movies & Drama", "Nature & Docs", "Sports & Action", "Kids & Toons"],
        )

        live = self.client.get("/player_api.php?username=demo_fr&password=demo_fr&action=get_live_streams&category_id=10")
        rows = live.get_json()
        self.assertEqual(len(rows), demo_config.LIVE_PER_CAT)
        self.assertTrue(all(row["epg_channel_id"].startswith("ch_") for row in rows))
        self.assertTrue(all(row["category_id"] == "10" for row in rows))
        self.assertTrue(all(row["direct_source"] in demo_config.LIVE_HLS_STREAMS for row in rows))

        admin = self.client.get("/player_api.php?username=admin&password=admin&action=get_live_streams")
        self.assertEqual(admin.get_json(), [])

    def test_vod_and_series_details(self):
        info = self.client.get("/player_api.php?username=demo&password=demo&action=get_vod_info&vod_id=2001")
        body = info.get_json()
        self.assertEqual(body["info"]["tmdb_id"], 45745)
        self.assertEqual(body["movie_data"]["container_extension"], "mp4")
        self.assertIn("duration_secs", body["info"])
        self.assertTrue(body["info"]["backdrop_path"][0].endswith("/demo-art/backdrops/hero_sintel.jpg"))
        self.assertTrue(body["info"]["movie_image"].endswith("/demo-art/movies/hero_sintel.jpg"))

        plain = self.client.get("/player_api.php?username=demo&password=demo&action=get_vod_info&vod_id=22001")
        plain_info = plain.get_json()["info"]
        self.assertNotIn("tmdb_id", plain_info)
        self.assertTrue(plain_info["movie_image"].startswith("http://localhost/demo-art/movies/"))
        art = self.client.get("/demo-art/movies/moon_child.jpg")
        logo = self.client.get("/demo-art/channels/nova.jpg")
        try:
            self.assertEqual(art.status_code, 200)
            self.assertEqual(art.mimetype, "image/jpeg")
            self.assertGreater(len(art.get_data()), 1000)
            self.assertEqual(logo.status_code, 200)
            self.assertEqual(logo.mimetype, "image/jpeg")
            self.assertGreater(len(logo.get_data()), 1000)
        finally:
            art.close()
            logo.close()
        self.assertEqual(self.client.get("/demo-art/movies/../server.py").status_code, 404)

        series = self.client.get("/player_api.php?username=demo_en&password=demo_en&action=get_series_info&series_id=33001")
        payload = series.get_json()
        self.assertEqual(len(payload["seasons"]), 2)
        self.assertEqual(payload["seasons"][0]["name"], "Season 1")
        season_plot = demo_series.copy_for("spotlight_seat", "en")["seasons"][1]
        self.assertEqual(payload["seasons"][0]["overview"], season_plot)
        self.assertEqual(payload["seasons"][0]["plot"], season_plot)
        self.assertEqual(payload["seasons"][0]["description"], season_plot)
        self.assertEqual(len(payload["episodes"]["1"]), demo_config.EPISODES_PER_SEASON)
        self.assertEqual(payload["info"]["plot"], demo_series.copy_for("spotlight_seat", "en")["overview"])
        self.assertEqual(payload["episodes"]["1"][0]["title"], "House Open")
        self.assertTrue(payload["episodes"]["1"][0]["info"]["plot"])
        self.assertEqual(payload["episodes"]["1"][0]["container_extension"], "mp4")
        self.assertEqual(payload["episodes"]["1"][0]["info"]["duration_secs"], 1800)
        self.assertNotIn("tmdb", payload["info"])

    def test_epg_xmltv_and_redirects(self):
        epg = self.client.get("/player_api.php?username=demo_en&password=demo_en&action=get_short_epg&stream_id=11001")
        listings = epg.get_json()["epg_listings"]
        self.assertEqual(len(listings), 4)
        title = base64.b64decode(listings[0]["title"]).decode("utf-8")
        self.assertTrue(title)
        self.assertIn("start_timestamp", listings[0])
        self.assertIn("stop_timestamp", listings[0])

        guide = self.client.get("/xmltv.php?username=demo_fr&password=demo_fr")
        self.assertEqual(guide.status_code, 200)
        text = guide.get_data(as_text=True)
        self.assertIn("<tv", text)
        self.assertIn('id="ch_11001"', text)
        self.assertIn("+0000", text)
        now = datetime.now(timezone.utc).replace(minute=0, second=0, microsecond=0)
        self.assertGreater(text.count("<programme "), 25 * 20)

        movie = self.client.get("/movie/demo_fr/demo_fr/2001.mp4")
        self.assertEqual(movie.status_code, 302)
        self.assertEqual(movie.headers["Location"], demo_config.HERO_MOVIES[0]["stream"])

        bunny = self.client.get("/movie/demo_fr/demo_fr/2003.mp4")
        self.assertEqual(bunny.status_code, 302)
        self.assertEqual(bunny.headers["Location"], demo_config.HERO_MOVIES[2]["stream"])
        self.assertNotEqual(movie.headers["Location"], bunny.headers["Location"])

        filler = self.client.get("/movie/demo_fr/demo_fr/22001.mp4")
        series = self.client.get("/series/demo_en/demo_en/3300111.mp4")
        live = self.client.get("/live/demo_fr/demo_fr/11001.m3u8")
        short = self.client.get("/demo/demo/11101")
        self.assertEqual(filler.status_code, 302)
        self.assertIn(filler.headers["Location"], demo_config.VOD_STREAMS)
        self.assertIn(series.headers["Location"], demo_config.VOD_STREAMS)
        self.assertNotEqual(filler.headers["Location"], movie.headers["Location"])
        self.assertIn(live.headers["Location"], demo_config.LIVE_HLS_STREAMS)
        self.assertNotIn(live.headers["Location"], demo_config.VOD_STREAMS)
        self.assertEqual(short.status_code, 302)
        self.assertIn(short.headers["Location"], demo_config.LIVE_HLS_STREAMS)
        self.assertEqual(self.client.get("/demo/demo/2001").status_code, 404)

    def test_epg_slot_is_stable_inside_the_same_hour(self):
        video = {"stream_id": 11001, "epg_channel_id": "ch_11001", "name": "Demo"}
        moment = datetime(2026, 10, 25, 18, 17, tzinfo=timezone.utc)
        later = datetime(2026, 10, 25, 18, 59, tzinfo=timezone.utc)
        left = demo_epg.short_epg(video, "en", now=moment)
        right = demo_epg.short_epg(video, "en", now=later)
        self.assertEqual(left, right)


if __name__ == "__main__":
    unittest.main()
