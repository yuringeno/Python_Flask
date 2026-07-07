import unittest

from app import create_app


class InventoryUpdateDeleteTests(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.client = self.app.test_client()
        self.app.config.update(TESTING=True)
        self.app.config["STORE"] = []
        self.app.config["NEXT_ID"] = 1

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


if __name__ == "__main__":
    unittest.main()
