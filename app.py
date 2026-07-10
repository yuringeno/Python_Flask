import requests
from flask import Flask, jsonify, request


app = Flask(__name__)
app.config["STORE"] = []
app.config["NEXT_ID"] = 1


def fetch_product_details(query=None, barcode=None):
    try:
        if barcode:
            url = f"https://world.openfoodfacts.org/api/v2/product/{barcode}.json"
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            data = response.json()
            if data.get("status") == 1:
                product = data.get("product", {})
                return {
                    "product_name": product.get("product_name") or product.get("product_name_en"),
                    "brands": product.get("brands"),
                    "image_url": product.get("image_url"),
                    "categories": product.get("categories"),
                }
            return {}

        if query:
            url = "https://world.openfoodfacts.org/cgi/search.pl"
            params = {"search_terms": query, "search_simple": 1, "action": "process", "json": 1}
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            products = data.get("products", [])
            if products:
                product = products[0]
                return {
                    "product_name": product.get("product_name") or product.get("product_name_en"),
                    "brands": product.get("brands"),
                    "image_url": product.get("image_url"),
                    "categories": product.get("categories"),
                }
    except requests.RequestException:
        return {}
    return {}


def enrich_item(payload):
    if payload.get("barcode"):
        return fetch_product_details(barcode=payload["barcode"])
    if payload.get("name"):
        return fetch_product_details(query=payload["name"])
    return {}


def get_item_by_id(item_id):
    for item in app.config["STORE"]:
        if item["id"] == item_id:
            return item
    return None


@app.get("/health")
def health_check():
    return jsonify({"status": "ok"})


@app.get("/inventory")
def get_inventory():
    return jsonify(app.config["STORE"])


@app.post("/inventory")
def create_item():
    payload = request.get_json(silent=True) or {}
    item = {
        "id": app.config["NEXT_ID"],
        "name": payload.get("name"),
        "quantity": payload.get("quantity", 0),
        "price": payload.get("price", 0.0),
    }
    item["external_details"] = enrich_item(payload)

    app.config["STORE"].append(item)
    app.config["NEXT_ID"] += 1
    return jsonify(item), 201


@app.get("/inventory/<int:item_id>")
def get_item(item_id):
    item = get_item_by_id(item_id)
    if item is None:
        return jsonify({"error": "Item not found"}), 404
    return jsonify(item)


@app.patch("/inventory/<int:item_id>")
def update_item(item_id):
    payload = request.get_json(silent=True) or {}
    item = get_item_by_id(item_id)
    if item is None:
        return jsonify({"error": "Item not found"}), 404

    for key in ["name", "quantity", "price"]:
        if key in payload:
            item[key] = payload[key]

    if "name" in payload:
        item["external_details"] = enrich_item({"name": payload["name"]})
    elif "barcode" in payload:
        item["external_details"] = enrich_item({"barcode": payload["barcode"]})

    return jsonify(item)


@app.delete("/inventory/<int:item_id>")
def delete_item(item_id):
    for index, item in enumerate(app.config["STORE"]):
        if item["id"] == item_id:
            app.config["STORE"].pop(index)
            return jsonify({"message": "Item deleted"})
    return jsonify({"error": "Item not found"}), 404


@app.get("/products/lookup")
def lookup_product():
    query = request.args.get("query", "").strip()
    barcode = request.args.get("barcode", "").strip()
    if not query and not barcode:
        return jsonify({"error": "Provide a barcode or product name"}), 400

    details = fetch_product_details(query=query or None, barcode=barcode or None)
    return jsonify(details)


def create_app():
    return app


if __name__ == "__main__":
    app.run(debug=True)
