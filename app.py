import json
from pathlib import Path

from flask import Flask, jsonify, render_template, request


app = Flask(__name__)
SONGS_FILE = Path(__file__).with_name("songs.json")


def load_songs():
    with SONGS_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


def clean(value):
    return str(value or "").strip().lower()


def song_score(song, preferences):
    score = 0
    total = 5

    artist = clean(preferences.get("artist"))
    if artist and artist in clean(song.get("singer")):
        score += 1

    for field in ("mood", "language", "type", "purpose"):
        if clean(song.get(field)) == clean(preferences.get(field)):
            score += 1

    return score, round((score / total) * 100)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/songs", methods=["GET"])
def songs():
    try:
        return jsonify({"songs": load_songs()})
    except FileNotFoundError:
        return jsonify({"error": "Song dataset was not found."}), 500


@app.route("/recommend", methods=["POST"])
def recommend():
    try:
        preferences = request.get_json(force=True)
        songs_data = load_songs()
    except Exception:
        return jsonify({"error": "Could not read the request or song dataset."}), 400

    required = ["mood", "language", "type", "purpose"]
    missing = [field for field in required if not clean(preferences.get(field))]
    if missing:
        return jsonify({"error": f"Missing required fields: {', '.join(missing)}"}), 400

    ranked_songs = []
    for song in songs_data:
        score, percentage = song_score(song, preferences)
        if score > 0:
            ranked_songs.append({**song, "match_percentage": percentage, "score": score})

    ranked_songs.sort(
        key=lambda item: (
            item["score"],
            clean(item["mood"]) == clean(preferences.get("mood")),
            clean(item["language"]) == clean(preferences.get("language")),
        ),
        reverse=True,
    )

    recommendations = ranked_songs[:10]
    if not recommendations:
        recommendations = [
            {**song, "match_percentage": 20, "score": 1}
            for song in songs_data[:10]
        ]

    for song in recommendations:
        song.pop("score", None)

    return jsonify({"recommendations": recommendations})


if __name__ == "__main__":
    app.run(debug=True)
