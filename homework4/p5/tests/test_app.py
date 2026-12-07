import tempfile
import unittest
from pathlib import Path

from app import create_app


class CommentBoardTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.database = str(Path(self.temp_dir.name) / "comments.sqlite3")
        self.app = create_app({"TESTING": True, "DATABASE": self.database})
        self.client = self.app.test_client()

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_posted_comment_is_saved_after_app_restarts(self):
        response = self.client.post(
            "/comments",
            data={"author": "Mina", "body": "A persistent note"},
        )
        self.assertEqual(response.status_code, 303)
        response = self.client.get(response.headers["Location"])
        self.assertIn(b"Your comment was posted.", response.data)

        restarted_app = create_app({"TESTING": True, "DATABASE": self.database})
        response = restarted_app.test_client().get("/")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Mina", response.data)
        self.assertIn(b"A persistent note", response.data)

    def test_search_matches_author_or_comment_text(self):
        self.client.post("/comments", data={"author": "Mina", "body": "A blue sky"})
        self.client.post("/comments", data={"author": "Jo", "body": "Green leaves"})

        response = self.client.get("/search?q=BLUE")
        self.assertIn(b"A blue sky", response.data)
        self.assertNotIn(b"Green leaves", response.data)

        response = self.client.get("/search?q=mina")
        self.assertIn(b"A blue sky", response.data)
        self.assertIn(b"Search results", response.data)
        self.assertIn(b'action="/search"', response.data)

    def test_search_treats_wildcards_as_literal_text(self):
        self.client.post("/comments", data={"author": "Mina", "body": "100% certain"})
        self.client.post("/comments", data={"author": "Jo", "body": "100 percent"})

        response = self.client.get("/search?q=%25")
        self.assertIn(b"100% certain", response.data)
        self.assertNotIn(b"100 percent", response.data)

    def test_hashtags_are_styled_without_rendering_comment_html(self):
        self.client.post(
            "/comments",
            data={"author": "Mina", "body": "<b>safe</b> #blue_sky"},
        )

        response = self.client.get("/")

        self.assertIn(b'&lt;b&gt;safe&lt;/b&gt;', response.data)
        self.assertIn(b'<span class="hashtag">#blue_sky</span>', response.data)
        self.assertNotIn(b"<b>safe</b>", response.data)

    def test_search_page_without_query_shows_search_prompt(self):
        response = self.client.get("/search")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Search the conversation", response.data)
        self.assertIn(b'action="/search"', response.data)

    def test_blank_comment_is_not_saved(self):
        self.client.post("/comments", data={"author": "Mina", "body": "  "})

        response = self.client.get("/")
        self.assertIn(b"Add both a name and a comment.", response.data)
        self.assertNotIn(b"Mina", response.data)


if __name__ == "__main__":
    unittest.main()