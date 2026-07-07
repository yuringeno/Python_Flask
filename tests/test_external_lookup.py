import unittest
from unittest.mock import patch

from app import create_app


class ExternalLookupTests(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.client = self.app.test_client()
        self.app.config.update(TESTING=True)
        self.app.config["STORE"] = []
        self.app.config["NEXT_ID"] = 1

    @patch("app.fetch_product_details")
    def test_external_lookup_enriches_item(self, mock_fetch):
        mock_fetch.return_value = {
            "product_name": "Example Product",
            "brands": "Example Brand",
            "image_url": "https://example.com/image.jpg",
            "categories": "Snacks",
        }

        response = self.client.post(
            "/inventory",
            json={"name": "Example Product", "quantity": 2, "price": 3.5, "barcode": "1234567890"},
        )
        self.assertEqual(response.status_code, 201)
        body = response.get_json()
        self.assertEqual(body["external_details"]["product_name"], "Example Product")


if __name__ == "__main__":
    unittest.main()
