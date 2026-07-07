# Flask Inventory Management API

This project implements a Flask-based inventory management system with CRUD endpoints, OpenFoodFacts integration, and a Python CLI client.

## Features
- Create, read, update, and delete inventory items
- Lookup external product information using a barcode or name
- Interact with the API through a Python CLI
- Unit tests covering the main API flows

## Run the API
```bash
source venv/bin/activate
python app.py
```

The API will be available at http://127.0.0.1:5000.

## API Endpoints
- GET /inventory
- POST /inventory
- GET /inventory/<id>
- PATCH /inventory/<id>
- DELETE /inventory/<id>
- GET /products/lookup
- GET /health

## Run the CLI
```bash
source venv/bin/activate
python cli.py list
python cli.py add --name "Milk" --quantity 10 --price 2.50
python cli.py lookup --query "banana"
```

## Run tests
```bash
source venv/bin/activate
python -m unittest discover -s tests -v
```
