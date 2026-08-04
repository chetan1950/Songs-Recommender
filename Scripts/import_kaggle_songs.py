import csv
import json
import os
import sys
from pathlib import Path

import kagglehub

DATASET_SLUG = "waqi786/songs-dataset-2000-2020-50k-records"
OUTPUT_FILE = Path(__file__).resolve().parents[1] / "songs.json"


def discover_csv(path):
    for root, _, files in os.walk(path):
        for file in files:
            if file.endswith((".csv", ".tsv", ".json", ".parquet")):
                return os.path.join(root, file)
    raise FileNotFoundError("No supported dataset file found")


def normalize_record(row):
    title = (row.get("song_name") or row.get("name") or row.get("title") or "").strip()
    artist = (row.get("singer") or row.get("artist") or row.get("artists") or row.get("artist_name") or "").strip()
    mood = (row.get("mood") or row.get("genre") or "Chill").strip()
    language = (row.get("language") or row.get("lang") or "English").strip()
    song_type = (row.get("type") or row.get("music_type") or row.get("genre") or "Pop").strip()
    purpose = (row.get("purpose") or row.get("usage") or "Relaxing").strip()

    return {
        "song_name": title or "Untitled Track",
        "singer": artist or "Unknown Artist",
        "mood": mood or "Chill",
        "language": language or "English",
        "type": song_type or "Pop",
        "purpose": purpose or "Relaxing",
        "youtube_link": f"https://www.youtube.com/results?search_query={title.replace(' ', '+')}+{artist.replace(' ', '+')}",
        "spotify_link": f"https://open.spotify.com/search/{title.replace(' ', '%20')}%20{artist.replace(' ', '%20')}",
        "image_url": "",
    }


def main():
    print("Downloading dataset...")
    path = kagglehub.dataset_download(DATASET_SLUG)
    csv_path = discover_csv(path)
    print("Using dataset file:", csv_path)

    if csv_path.endswith(".csv"):
        with open(csv_path, encoding="utf-8-sig", newline="") as handle:
            rows = list(csv.DictReader(handle))
    elif csv_path.endswith(".json"):
        with open(csv_path, encoding="utf-8") as handle:
            payload = json.load(handle)
            if isinstance(payload, list):
                rows = payload
            else:
                rows = payload.get("data", payload.get("songs", []))
    else:
        raise ValueError("Unsupported dataset format")

    records = []
    seen = set()
    for row in rows:
        normalized = normalize_record(row)
        key = (normalized["song_name"], normalized["singer"])
        if key in seen:
            continue
        seen.add(key)
        records.append(normalized)

    records = records[:2000]
    with OUTPUT_FILE.open("w", encoding="utf-8") as handle:
        json.dump(records, handle, indent=2, ensure_ascii=False)

    print(f"Wrote {len(records)} songs to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
