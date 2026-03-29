import json
import pytest
from unittest.mock import patch, MagicMock

# ── get_products ────────────────────────────────────────────────────

@patch("serverless.functions.get_products.table")
def test_get_products_returns_200(mock_table):
    mock_table.scan.return_value = {
        "Items": [{"productId": "abc", "name": "Laptop", "price": "999.99", "stock": 10}]
    }
    from serverless.functions.get_products import handler
    response = handler({}, None)
    assert response["statusCode"] == 200
    body = json.loads(response["body"])
    assert len(body) == 1
    assert body[0]["name"] == "Laptop"

@patch("serverless.functions.get_products.table")
def test_get_products_empty(mock_table):
    mock_table.scan.return_value = {"Items": []}
    from serverless.functions.get_products import handler
    response = handler({}, None)
    assert response["statusCode"] == 200
    assert json.loads(response["body"]) == []

# ── add_product ─────────────────────────────────────────────────────

@patch("serverless.functions.add_product.table")
def test_add_product_success(mock_table):
    mock_table.put_item.return_value = {}
    from serverless.functions.add_product import handler
    event = {"body": json.dumps({"name": "Mouse", "price": 29.99, "stock": 100})}
    response = handler(event, None)
    assert response["statusCode"] == 201
    body = json.loads(response["body"])
    assert body["name"] == "Mouse"
    assert "productId" in body

@patch("serverless.functions.add_product.table")
def test_add_product_missing_fields(mock_table):
    from serverless.functions.add_product import handler
    event = {"body": json.dumps({"name": "Mouse"})}
    response = handler(event, None)
    assert response["statusCode"] == 400

# ── delete_product ───────────────────────────────────────────────────

@patch("serverless.functions.delete_product.table")
def test_delete_product_success(mock_table):
    mock_table.delete_item.return_value = {"Attributes": {"productId": "abc"}}
    from serverless.functions.delete_product import handler
    event = {"pathParameters": {"productId": "abc"}}
    response = handler(event, None)
    assert response["statusCode"] == 200

@patch("serverless.functions.delete_product.table")
def test_delete_product_not_found(mock_table):
    mock_table.delete_item.return_value = {}
    from serverless.functions.delete_product import handler
    event = {"pathParameters": {"productId": "xyz"}}
    response = handler(event, None)
    assert response["statusCode"] == 404
