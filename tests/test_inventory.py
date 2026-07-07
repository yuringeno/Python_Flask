import unittest
from unittest.mock import patch

from app import create_app


class InventoryApiTests(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.client = self.app.test_client()
        self.app.config.update(TESTING=True)
        self.app.config["STORE"] = []
        self.app.config["NEXT_ID"] = 1

    def test_get_inventory_returns_empty_list(self):
        response = self.client.get("/inventory")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), [])

    def test_create_and_fetch_item(self):
        response = self.client.post(
            "/inventory",
            json={"name": "Keyboard", "quantity": 5, "price": 49.99},
        )
        self.assertEqual(response.status_code, 201)
        data = response.get_json()
        self.assertEqual(data["name"], "Keyboard")
        self.assertEqual(data["quantity"], 5)

        item_id = data["id"]
        fetch_response = self.client.get(f"/inventory/{item_id}")
        self.assertEqual(fetch_response.status_code, 200)
        self.assertEqual(fetch_response.get_json()["id"], item_id)

    def test_update_and_delete_item(self):
        created = self.client.post(
            "/inventory",
            json={"name": "Mouse", "quantity": 3, "price": 19.5},
        ).get_json()
        item_id = created["id"]

        updated = self.client.patch(
            f"/inventory/{item_id}",
            json={"quantity": 10, "price": 25.0},
        )
        self.assertEqual(updated.status_code, 200)
        self.assertEqual(updated.get_json()["quantity"], 10)
        self.assertEqual(updated.get_json()["price"], 25.0)

        deleted = self.client.delete(f"/inventory/{item_id}")
        self.assertEqual(deleted.status_code, 200)
        self.assertEqual(deleted.get_json()["message"], "Item deleted")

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

    @patch("app.fetch_product_details")
    def test_update_enriches_item_with_external_details(self, mock_fetch):
        mock_fetch.return_value = {
            "product_name": "Updated Item",
            "brands": "Brand X",
            "image_url": "https://example.com/updated.jpg",
            "categories": "Bakery",
        }

        created = self.client.post(
            "/inventory",
            json={"name": "Old Item", "quantity": 1, "price": 1.0},
        ).get_json()

        response = self.client.patch(
            f"/inventory/{created['id']}",
            json={"name": "Updated Item"},
        )

        self.assertEqual(response.status_code, 200)
        body = response.get_json()
        self.assertEqual(body["external_details"]["product_name"], "Updated Item")


if __name__ == "__main__":
    unittest.main()
