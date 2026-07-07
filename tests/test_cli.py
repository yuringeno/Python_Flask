import io
import json
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import cli


class CliTests(unittest.TestCase):
    def test_list_inventory_prints_items(self):
        class DummyResponse:
            def raise_for_status(self):
                return None

            def json(self):
                return [{"id": 1, "name": "Keyboard", "quantity": 5}]

        with patch("cli.requests.get", return_value=DummyResponse()):
            output = io.StringIO()
            with redirect_stdout(output):
                cli.list_inventory()

        self.assertIn("Keyboard", output.getvalue())

    def test_add_item_sends_expected_payload(self):
        class DummyResponse:
            def raise_for_status(self):
                return None

            def json(self):
                return {"id": 7, "name": "Mouse", "quantity": 2, "price": 15.0}

        with patch("cli.requests.post", return_value=DummyResponse()) as mock_post:
            output = io.StringIO()
            with redirect_stdout(output):
                cli.add_item("Mouse", 2, 15.0, barcode="123")

        sent_payload = mock_post.call_args.kwargs["json"]
        self.assertEqual(sent_payload["name"], "Mouse")
        self.assertEqual(sent_payload["barcode"], "123")
        self.assertIn("Mouse", output.getvalue())

    def test_update_item_sends_patch_request(self):
        class DummyResponse:
            def raise_for_status(self):
                return None

            def json(self):
                return {"id": 3, "name": "Monitor", "quantity": 4, "price": 200.0}

        with patch("cli.requests.patch", return_value=DummyResponse()) as mock_patch:
            output = io.StringIO()
            with redirect_stdout(output):
                cli.update_item(3, quantity=4, price=200.0)

        sent_payload = mock_patch.call_args.kwargs["json"]
        self.assertEqual(sent_payload["quantity"], 4)
        self.assertEqual(sent_payload["price"], 200.0)
        self.assertIn("Monitor", output.getvalue())

    def test_delete_item_reports_success(self):
        class DummyResponse:
            def raise_for_status(self):
                return None

            def json(self):
                return {"message": "Item deleted"}

        with patch("cli.requests.delete", return_value=DummyResponse()):
            output = io.StringIO()
            with redirect_stdout(output):
                cli.delete_item(5)

        self.assertIn("Item deleted", output.getvalue())


if __name__ == "__main__":
    unittest.main()
