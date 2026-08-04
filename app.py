import json
from pathlib import Path
from urllib.parse import quote

from flask import Flask, jsonify, render_template, request


app = Flask(__name__, static_folder="static", static_url_path="/static")
SONGS_FILE = Path(__file__).with_name("songs.json")
DEFAULT_IMAGE_URL = "https://images.unsplash.com/photo-1493225457124-a3eb161ffa5f?auto=format&fit=crop&w=900&q=80"
DEFAULT_YOUTUBE_URL = "https://www.youtube.com/results?search_query="
DEFAULT_SPOTIFY_URL = "https://open.spotify.com/search/"
MUSIC_IMAGE_LIBRARY = {
    "romantic": "https://images.unsplash.com/photo-1516280440614-37939bbacd81?auto=format&fit=crop&w=900&q=80",
    "sad": "https://images.unsplash.com/photo-1511671782779-c97d3d27a1d4?auto=format&fit=crop&w=900&q=80",
    "party": "https://images.unsplash.com/photo-1501386761578-eac5c94b800a?auto=format&fit=crop&w=900&q=80",
    "happy": "https://images.unsplash.com/photo-1506157786151-b063b2ec993f?auto=format&fit=crop&w=900&q=80",
    "motivational": "https://images.unsplash.com/photo-1501386761578-eac5c94b800a?auto=format&fit=crop&w=900&q=80",
    "energetic": "https://images.unsplash.com/photo-1501386761578-eac5c94b800a?auto=format&fit=crop&w=900&q=80",
    "peaceful": "https://images.unsplash.com/photo-1470225620780-dba8ba36b745?auto=format&fit=crop&w=900&q=80",
    "chill": "https://images.unsplash.com/photo-1470225620780-dba8ba36b745?auto=format&fit=crop&w=900&q=80",
    "emotional": "https://images.unsplash.com/photo-1493225457124-a3eb161ffa5f?auto=format&fit=crop&w=900&q=80",
    "slow": "https://images.unsplash.com/photo-1516280440614-37939bbacd81?auto=format&fit=crop&w=900&q=80",
    "pop": "https://images.unsplash.com/photo-1500530855697-b586d89ba3ee?auto=format&fit=crop&w=900&q=80",
    "classical": "https://images.unsplash.com/photo-1511379938547-c1f69419868d?auto=format&fit=crop&w=900&q=80",
    "rap": "https://images.unsplash.com/photo-1508700115892-45ecd05ae2ad?auto=format&fit=crop&w=900&q=80",
    "lofi": "https://images.unsplash.com/photo-1516280440614-37939bbacd81?auto=format&fit=crop&w=900&q=80",
    "default": DEFAULT_IMAGE_URL,
}
SONG_SPECIFIC_IMAGES = {
    "blinding lights": "https://images.unsplash.com/photo-1501386761578-eac5c94b800a?auto=format&fit=crop&w=900&q=80",
    "shake it off": "https://images.unsplash.com/photo-1506157786151-b063b2ec993f?auto=format&fit=crop&w=900&q=80",
    "someone like you": "https://images.unsplash.com/photo-1511671782779-c97d3d27a1d4?auto=format&fit=crop&w=900&q=80",
    "perfect": "https://images.unsplash.com/photo-1516280440614-37939bbacd81?auto=format&fit=crop&w=900&q=80",
    "fix you": "https://images.unsplash.com/photo-1470225620780-dba8ba36b745?auto=format&fit=crop&w=900&q=80",
    "believer": "https://images.unsplash.com/photo-1501386761578-eac5c94b800a?auto=format&fit=crop&w=900&q=80",
    "levitating": "https://images.unsplash.com/photo-1500530855697-b586d89ba3ee?auto=format&fit=crop&w=900&q=80",
    "counting stars": "https://images.unsplash.com/photo-1508700115892-45ecd05ae2ad?auto=format&fit=crop&w=900&q=80",
    "sunflower": "https://images.unsplash.com/photo-1499364615650-ec38552f4f34?auto=format&fit=crop&w=900&q=80",
    "lose yourself": "https://images.unsplash.com/photo-1501386761578-eac5c94b800a?auto=format&fit=crop&w=900&q=80",
    "lovely": "https://images.unsplash.com/photo-1511671782779-c97d3d27a1d4?auto=format&fit=crop&w=900&q=80",
    "shape of you": "https://images.unsplash.com/photo-1500530855697-b586d89ba3ee?auto=format&fit=crop&w=900&q=80",
    "heat waves": "https://images.unsplash.com/photo-1470225620780-dba8ba36b745?auto=format&fit=crop&w=900&q=80",
    "stay": "https://images.unsplash.com/photo-1506157786151-b063b2ec993f?auto=format&fit=crop&w=900&q=80",
    "drivers license": "https://images.unsplash.com/photo-1493225457124-a3eb161ffa5f?auto=format&fit=crop&w=900&q=80",
    "night changes": "https://images.unsplash.com/photo-1516280440614-37939bbacd81?auto=format&fit=crop&w=900&q=80",
    "viva la vida": "https://images.unsplash.com/photo-1508700115892-45ecd05ae2ad?auto=format&fit=crop&w=900&q=80",
    "as it was": "https://images.unsplash.com/photo-1506157786151-b063b2ec993f?auto=format&fit=crop&w=900&q=80",
    "all of me": "https://images.unsplash.com/photo-1516280440614-37939bbacd81?auto=format&fit=crop&w=900&q=80",
    "see you again": "https://images.unsplash.com/photo-1501386761578-eac5c94b800a?auto=format&fit=crop&w=900&q=80",
    "tum hi ho": "https://images.unsplash.com/photo-1516280440614-37939bbacd81?auto=format&fit=crop&w=900&q=80",
    "kesariya": "https://images.unsplash.com/photo-1501386761578-eac5c94b800a?auto=format&fit=crop&w=900&q=80",
    "channa mereya": "https://images.unsplash.com/photo-1493225457124-a3eb161ffa5f?auto=format&fit=crop&w=900&q=80",
    "kal ho naa ho": "https://images.unsplash.com/photo-1511671782779-c97d3d27a1d4?auto=format&fit=crop&w=900&q=80",
    "raabta": "https://images.unsplash.com/photo-1516280440614-37939bbacd81?auto=format&fit=crop&w=900&q=80",
    "agar tum saath ho": "https://images.unsplash.com/photo-1516280440614-37939bbacd81?auto=format&fit=crop&w=900&q=80",
    "kabira": "https://images.unsplash.com/photo-1499364615650-ec38552f4f34?auto=format&fit=crop&w=900&q=80",
    "phir le aya dil": "https://images.unsplash.com/photo-1511379938547-c1f69419868d?auto=format&fit=crop&w=900&q=80",
    "kun faya kun": "https://images.unsplash.com/photo-1470225620780-dba8ba36b745?auto=format&fit=crop&w=900&q=80",
    "ilahi": "https://images.unsplash.com/photo-1493225457124-a3eb161ffa5f?auto=format&fit=crop&w=900&q=80",
    "zinda": "https://images.unsplash.com/photo-1501386761578-eac5c94b800a?auto=format&fit=crop&w=900&q=80",
    "kar har maidaan fateh": "https://images.unsplash.com/photo-1508700115892-45ecd05ae2ad?auto=format&fit=crop&w=900&q=80",
    "badtameez dil": "https://images.unsplash.com/photo-1506157786151-b063b2ec993f?auto=format&fit=crop&w=900&q=80",
    "london thumakda": "https://images.unsplash.com/photo-1500530855697-b586d89ba3ee?auto=format&fit=crop&w=900&q=80",
    "apna time aayega": "https://images.unsplash.com/photo-1501386761578-eac5c94b800a?auto=format&fit=crop&w=900&q=80",
    "ghungroo": "https://images.unsplash.com/photo-1506157786151-b063b2ec993f?auto=format&fit=crop&w=900&q=80",
    "phir le aya dil": "https://images.unsplash.com/photo-1511379938547-c1f69419868d?auto=format&fit=crop&w=900&q=80",
    "tera yaar hoon main": "https://images.unsplash.com/photo-1516280440614-37939bbacd81?auto=format&fit=crop&w=900&q=80",
    "aashiqui": "https://images.unsplash.com/photo-1493225457124-a3eb161ffa5f?auto=format&fit=crop&w=900&q=80",
}


def load_songs():
    with SONGS_FILE.open("r", encoding="utf-8") as file:
        songs = json.load(file)
    return [normalize_song(song) for song in songs]


def clean(value):
    return str(value or "").strip().lower()


def normalize_artist_name(value):
    text = clean(value)
    return text.replace("arman", "armaan").replace("armaan", "armaan")


def artist_matches(song_artist, preference_artist):
    if not preference_artist:
        return False

    normalized_song_artist = normalize_artist_name(song_artist)
    normalized_preference_artist = normalize_artist_name(preference_artist)

    if normalized_song_artist and normalized_song_artist == normalized_preference_artist:
        return True

    return any(part in normalized_song_artist for part in normalized_preference_artist.split()) or any(
        part in normalized_preference_artist for part in normalized_song_artist.split()
    )


def build_search_url(query, base_url):
    return f"{base_url}{quote(query)}"


def get_related_image_url(song):
    title = clean(song.get("song_name"))
    mood = clean(song.get("mood"))
    song_type = clean(song.get("type"))

    if title in SONG_SPECIFIC_IMAGES:
        return SONG_SPECIFIC_IMAGES[title]

    for keyword, image_url in SONG_SPECIFIC_IMAGES.items():
        if keyword in title:
            return image_url

    if mood in MUSIC_IMAGE_LIBRARY:
        return MUSIC_IMAGE_LIBRARY[mood]

    if song_type in MUSIC_IMAGE_LIBRARY:
        return MUSIC_IMAGE_LIBRARY[song_type]

    return MUSIC_IMAGE_LIBRARY["default"]


def normalize_song(song):
    title = song.get("song_name") or "Untitled Track"
    artist = song.get("singer") or "Unknown Artist"
    mood = song.get("mood") or "Chill"
    song_type = song.get("type") or "Pop"
    purpose = song.get("purpose") or "Relaxing"
    language = song.get("language") or "English"
    query = f"{title} {artist}".strip()
    return {
        "song_name": title,
        "singer": artist,
        "mood": mood,
        "language": language,
        "type": song_type,
        "purpose": purpose,
        "youtube_link": song.get("youtube_link") or build_search_url(query, DEFAULT_YOUTUBE_URL),
        "spotify_link": song.get("spotify_link") or build_search_url(query, DEFAULT_SPOTIFY_URL),
        "image_url": get_related_image_url(song),
        "energy": "High" if clean(song_type) in {"energetic", "party", "pop", "rap"} else "Medium" if clean(song_type) in {"slow", "lofi", "classical"} else "Balanced",
        "popularity": "Trending" if clean(language) == "hindi" or clean(mood) in {"happy", "party"} else "Classic",
        "highlights": [mood, song_type, purpose],
    }


def song_score(song, preferences):
    score = 0
    artist = clean(preferences.get("artist"))
    match_fields = ("mood", "language", "type", "purpose")

    if artist and artist_matches(song.get("singer"), preferences.get("artist")):
        score += 2

    for field in match_fields:
        if clean(song.get(field)) == clean(preferences.get(field)):
            score += 1

    total = len(match_fields) + 2 if artist else len(match_fields)
    percentage = round((score / total) * 100) if total else 0
    return score, percentage


@app.route("/")
def home():
    try:
        songs = load_songs()
    except FileNotFoundError:
        songs = []

    total_songs = len(songs)
    hindi_songs = sum(1 for song in songs if clean(song.get("language")) == "hindi")
    if total_songs == 0:
        total_songs = len(load_songs())
        hindi_songs = sum(1 for song in load_songs() if clean(song.get("language")) == "hindi")
    return render_template(
        "index.html",
        total_songs=total_songs,
        hindi_songs=hindi_songs,
    )


@app.route("/favicon.ico")
def favicon():
    return "", 204


@app.route("/songs", methods=["GET"])
def songs():
    try:
        return jsonify({"songs": load_songs()})
    except FileNotFoundError:
        return jsonify({"error": "Song dataset was not found."}), 500


@app.route("/recommend", methods=["POST"])
def recommend():
    preferences = request.get_json(silent=True)
    if not isinstance(preferences, dict):
        return jsonify({"error": "Request body must be valid JSON."}), 400

    try:
        songs_data = load_songs()
    except FileNotFoundError:
        return jsonify({"error": "Song dataset was not found."}), 500

    required = ["mood", "language", "type", "purpose"]
    missing = [field for field in required if not clean(preferences.get(field))]
    if missing:
        return jsonify({"error": f"Missing required fields: {', '.join(missing)}"}), 400

    ranked_songs = []
    for song in songs_data:
        normalized_song = normalize_song(song)
        score, percentage = song_score(normalized_song, preferences)
        if score > 0:
            reason_bits = []
            if artist_matches(song.get("singer"), preferences.get("artist")):
                reason_bits.append("artist match")
            if clean(song.get("mood")) == clean(preferences.get("mood")):
                reason_bits.append("mood match")
            if clean(song.get("language")) == clean(preferences.get("language")):
                reason_bits.append("language match")
            if clean(song.get("type")) == clean(preferences.get("type")):
                reason_bits.append("style match")
            if clean(song.get("purpose")) == clean(preferences.get("purpose")):
                reason_bits.append("purpose match")
            if not reason_bits:
                reason_bits.append("fresh recommendation")

            ranked_songs.append({
                **normalized_song,
                "match_percentage": percentage,
                "score": score,
                "reason": ", ".join(reason_bits[:3]),
            })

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
    app.run(debug=True, host="0.0.0.0")
