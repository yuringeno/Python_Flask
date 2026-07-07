import unittest

from app import create_app


class InventoryCrudTests(unittest.TestCase):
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
        item = response.get_json()
        self.assertEqual(item["name"], "Keyboard")

        fetch_response = self.client.get(f"/inventory/{item['id']}")
        self.assertEqual(fetch_response.status_code, 200)
        self.assertEqual(fetch_response.get_json()["id"], item["id"])


if __name__ == "__main__":
    unittest.main()
