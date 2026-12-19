import unittest

from app import app


class TestApp(unittest.TestCase):
    def setUp(self):
        app.testing = True
        self.client = app.test_client()

    def test_index_requires_auth(self):
        # La page d'accueil est protégée par HTTP Basic Auth -> 401 sans identifiants.
        resp = self.client.get("/")
        self.assertEqual(resp.status_code, 401)

    def test_unknown_route_returns_404(self):
        resp = self.client.get("/route-inexistante")
        self.assertEqual(resp.status_code, 404)

    def test_chunk_text_splits_long_text(self):
        from app import chunk_text
        text = "\n".join("paragraphe " + str(i) for i in range(2000))
        chunks = chunk_text(text, max_chunk=500)
        self.assertGreater(len(chunks), 1)
        self.assertTrue(all(len(c) <= 600 for c in chunks))


if __name__ == "__main__":
    unittest.main()
