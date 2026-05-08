# MoodTunes AI

A complete Flask-based AI Songs Recommender System. Users choose their favorite artist, mood, language, music type, and listening purpose. The app returns matching songs from `songs.json` with percentage scores and listening links. The dataset includes 417 songs, with 339 Hindi and Marathi songs combined.

## Project Structure

```text
project/
├── app.py
├── requirements.txt
├── runtime.txt
├── vercel.json
├── songs.json
├── templates/
│   └── index.html
├── static/
│   ├── style.css
│   ├── script.js
│   └── images/
└── README.md
```

## Run Locally

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000` in your browser.

## API

`POST /recommend`

Example JSON body:

```json
{
  "artist": "Arijit Singh",
  "mood": "Romantic",
  "language": "Hindi",
  "type": "Slow",
  "purpose": "Relaxing"
}
```

The API returns up to 10 recommended songs with a `match_percentage`.

## Push to GitHub

```bash
git init
git add .
git commit -m "Create MoodTunes AI song recommender"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/moodtunes-ai.git
git push -u origin main
```

## Deploy on Vercel

1. Go to `https://vercel.com`.
2. Sign in with GitHub.
3. Click `Add New Project`.
4. Import your `moodtunes-ai` repository.
5. Keep the default settings. Vercel will use `vercel.json`.
6. Click `Deploy`.

Required deployment files are already included:

- `requirements.txt`
- `runtime.txt`
- `vercel.json`
- `app.py`

## Editing the Dataset

Add more songs to `songs.json` using the same fields:

```json
{
  "song_name": "Song Name",
  "singer": "Singer Name",
  "mood": "Happy",
  "language": "English",
  "type": "Pop",
  "purpose": "Driving",
  "youtube_link": "https://www.youtube.com/results?search_query=Song+Name",
  "spotify_link": "https://open.spotify.com/search/Song%20Name",
  "image_url": "https://example.com/image.jpg"
}
```
