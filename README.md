# Flask Inventory Management API

This project is a Flask-based Inventory Management API that supports CRUD operations for inventory items, integrates with the OpenFoodFacts API to retrieve product information, and includes a Python CLI client for interacting with the API.

## Features

- Create, read, update, and delete inventory items
- Retrieve product information from the OpenFoodFacts API using a product name or barcode
- Interact with the API through a Python CLI
- Unit tests covering the main API functionality

## Prerequisites

- Python 3.x
- pip

## Installation

1. Clone the repository.

2. Navigate to the project directory:

```bash
cd Python_Flask
```

3. Create a virtual environment:

```bash
python3 -m venv venv
```

4. Activate the virtual environment:

```bash
source venv/bin/activate
```

5. Install the project dependencies:

```bash
pip install -r requirements.txt
```

## Running the API

With the virtual environment activated, start the Flask application:

```bash
python app.py
```

The API will be available at:

```
http://127.0.0.1:5000
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | Health check |
| GET | `/inventory` | Retrieve all inventory items |
| POST | `/inventory` | Create a new inventory item |
| GET | `/inventory/<id>` | Retrieve a single inventory item |
| PATCH | `/inventory/<id>` | Update an inventory item |
| DELETE | `/inventory/<id>` | Delete an inventory item |
| GET | `/products/lookup` | Lookup product details by name or barcode |

## Using the CLI

```bash
python cli.py list
python cli.py add --name "Milk" --quantity 10 --price 2.50
python cli.py lookup --query "banana"
```

## Example API Requests

### Create an item
```bash
curl -X POST http://127.0.0.1:5000/inventory \
  -H "Content-Type: application/json" \
  -d '{"name":"Milk","quantity":10,"price":2.50}'
```

### Get all items
```bash
curl http://127.0.0.1:5000/inventory
```

### Update an item
```bash
curl -X PATCH http://127.0.0.1:5000/inventory/1 \
  -H "Content-Type: application/json" \
  -d '{"quantity":15}'
```

## Running the Tests

```bash
python -m pytest -q
```

## Project Structure

```
Python_Flask/
├── app.py
├── cli.py
├── requirements.txt
├── README.md
├── tests/
└── __pycache__/
```