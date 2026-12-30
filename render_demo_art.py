"""Render demo posters, backdrops, and episode stills from the source plates."""

import os

import demo_posters
import render_demo_backdrops
import render_demo_posters
import render_episode_stills

ROOT = os.path.dirname(os.path.abspath(__file__))


def _missing():
    for kind, pools in (("movies", demo_posters.MOVIES), ("series", demo_posters.SERIES)):
        for entries in pools.values():
            for entry in entries:
                poster = os.path.join(ROOT, "demo_art", kind, f"{entry['slug']}.jpg")
                backdrop = os.path.join(ROOT, "demo_art", "backdrops", f"{entry['slug']}.jpg")
                if not os.path.isfile(poster) or not os.path.isfile(backdrop):
                    return True
                if kind == "series":
                    still = os.path.join(ROOT, "demo_art", "episodes", f"{entry['slug']}_s01e01.jpg")
                    if not os.path.isfile(still):
                        return True
    return False


def ensure():
    """Render only when a served file is missing."""
    if _missing():
        main()


def main():
    posters = render_demo_posters.render_all()
    backdrops = render_demo_backdrops.render_all()
    episodes = render_episode_stills.render_all()
    print(f"rendered {posters} posters, {backdrops} backdrops, {episodes} episode stills")


if __name__ == "__main__":
    main()
