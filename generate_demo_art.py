"""Download demo poster plates and backdrops from a prompt job list.

Plates land in demo_plates. Wide stills land in build/backdrop-plates.
The free image endpoint allows one request at a time, so jobs run in sequence.
"""

import json
import os
import subprocess
import sys
import time
import urllib.parse

from PIL import Image

ROOT = os.path.dirname(os.path.abspath(__file__))
JOBS = os.path.join(ROOT, "build", "demo_art_jobs.json")
POSTER_DIR = os.path.join(ROOT, "demo_plates")
BACKDROP_DIR = os.path.join(ROOT, "build", "backdrop-plates")
DELAY_SECS = 48


def _url(prompt, width, height, seed):
    query = urllib.parse.urlencode({
        "width": width,
        "height": height,
        "nologo": "true",
        "seed": seed,
        "model": "flux",
    })
    return (
        "https://image.pollinations.ai/prompt/"
        + urllib.parse.quote(prompt)
        + "?"
        + query
    )


def _fetch(url, dest):
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    tmp = dest + ".part"
    result = subprocess.run(
        ["curl", "-fsSL", "-A", "Mozilla/5.0", "--max-time", "120", "-o", tmp, url],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        if os.path.isfile(tmp):
            os.remove(tmp)
        raise RuntimeError(result.stderr.strip() or f"curl exit {result.returncode}")
    size = os.path.getsize(tmp)
    with open(tmp, "rb") as handle:
        header = handle.read(3)
    if size < 8000 or header != b"\xff\xd8\xff":
        os.remove(tmp)
        raise RuntimeError(f"not a jpeg ({size} bytes)")
    os.replace(tmp, dest)
    _strip_mark(dest)


def _strip_mark(path):
    """Drop the generator mark and any letterbox bar along the bottom edge."""
    image = Image.open(path).convert("RGB")
    width, height = image.size
    cropped = image.crop((0, 0, width, max(1, int(height * 0.95))))
    cropped.resize((width, height), Image.Resampling.LANCZOS).save(
        path, "JPEG", quality=90, optimize=True
    )


def main():
    force = "--force" in sys.argv
    args = [arg for arg in sys.argv[1:] if arg != "--force"]
    jobs_path = args[0] if args else JOBS
    with open(jobs_path, encoding="utf-8") as handle:
        jobs = json.load(handle)
    done = 0
    for index, job in enumerate(jobs):
        kind = job["kind"]
        folder = job["folder"]
        slug = job["slug"]
        if kind == "poster":
            dest = os.path.join(POSTER_DIR, folder, f"{slug}.jpg")
            width, height = 800, 1200
        elif kind == "backdrop":
            dest = os.path.join(BACKDROP_DIR, f"{slug}.jpg")
            width, height = 1280, 720
        else:
            raise SystemExit(f"unknown kind: {kind}")
        if (
            not force
            and not job.get("force")
            and os.path.isfile(dest)
            and os.path.getsize(dest) > 8000
        ):
            print(f"skip {kind} {slug}")
            continue
        seed = int(job["seed"]) if "seed" in job else abs(hash(f"{kind}:{slug}")) % 100000
        url = _url(job["prompt"], width, height, seed)
        for attempt in range(6):
            try:
                print(f"fetch {kind} {slug} attempt {attempt + 1}")
                _fetch(url, dest)
                print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")
                done += 1
                break
            except Exception as exc:
                wait = DELAY_SECS * (attempt + 1)
                print(f"retry {slug}: {exc}; sleep {wait}s")
                time.sleep(wait)
        else:
            raise SystemExit(f"failed {kind} {slug}")
        if index < len(jobs) - 1:
            time.sleep(DELAY_SECS)
    print(f"generated {done} images")


if __name__ == "__main__":
    main()
