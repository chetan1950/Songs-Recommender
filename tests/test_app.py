import unittest
from unittest.mock import patch

from app import app as flask_app


class RecommendationApiTests(unittest.TestCase):
    def setUp(self):
        self.client = flask_app.test_client()

    def test_recommend_provides_fallback_media_links(self):
        sample_songs = [
            {
                "song_name": "Midnight Echo",
                "singer": "Nova Lane",
                "mood": "Happy",
                "language": "English",
                "type": "Pop",
                "purpose": "Traveling",
            }
        ]

        with patch("app.load_songs", return_value=sample_songs):
            response = self.client.post(
                "/recommend",
                json={
                    "artist": "Nova Lane",
                    "mood": "Happy",
                    "language": "English",
                    "type": "Pop",
                    "purpose": "Traveling",
                },
            )

        self.assertEqual(response.status_code, 200)
        payload = response.get_json()
        self.assertTrue(payload["recommendations"])

        song = payload["recommendations"][0]
        self.assertIn("image_url", song)
        self.assertTrue(song["image_url"])
        self.assertIn("youtube_link", song)
        self.assertIn("spotify_link", song)

    def test_recommend_adds_explanations_and_tags(self):
        sample_songs = [
            {
                "song_name": "Midnight Echo",
                "singer": "Nova Lane",
                "mood": "Happy",
                "language": "English",
                "type": "Pop",
                "purpose": "Traveling",
            }
        ]

        with patch("app.load_songs", return_value=sample_songs):
            response = self.client.post(
                "/recommend",
                json={
                    "artist": "Nova Lane",
                    "mood": "Happy",
                    "language": "English",
                    "type": "Pop",
                    "purpose": "Traveling",
                },
            )

        self.assertEqual(response.status_code, 200)
        song = response.get_json()["recommendations"][0]
        self.assertIn("reason", song)
        self.assertIn("energy", song)
        self.assertIn("popularity", song)
        self.assertIn("highlights", song)

    def test_recommend_matches_artist_name_variants(self):
        sample_songs = [
            {
                "song_name": "Main Rang Sharbaton Ka",
                "singer": "Armaan Malik",
                "mood": "Happy",
                "language": "Hindi",
                "type": "Pop",
                "purpose": "Relaxing",
            }
        ]

        with patch("app.load_songs", return_value=sample_songs):
            response = self.client.post(
                "/recommend",
                json={
                    "artist": "Arman Malik",
                    "mood": "Happy",
                    "language": "Hindi",
                    "type": "Pop",
                    "purpose": "Relaxing",
                },
            )

        self.assertEqual(response.status_code, 200)
        song = response.get_json()["recommendations"][0]
        self.assertEqual(song["singer"], "Armaan Malik")


if __name__ == "__main__":
    unittest.main()
