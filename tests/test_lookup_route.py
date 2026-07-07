import unittest

from app import create_app


class LookupRouteTests(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.client = self.app.test_client()
        self.app.config.update(TESTING=True)

    def test_lookup_requires_query_or_barcode(self):
        response = self.client.get("/products/lookup")
        self.assertEqual(response.status_code, 400)
        self.assertIn("Provide a barcode or product name", response.get_json()["error"])


if __name__ == "__main__":
    unittest.main()
