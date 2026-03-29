import boto3
import json
import os
import uuid
from decimal import Decimal

dynamodb = boto3.resource("dynamodb", region_name=os.getenv("AWS_REGION", "ap-south-1"))
table = dynamodb.Table(os.getenv("TABLE_NAME", "Products"))

def handler(event, context):
    try:
        body = json.loads(event.get("body", "{}"))
        name = body.get("name")
        price = body.get("price")
        stock = body.get("stock", 0)

        if not name or price is None:
            return {
                "statusCode": 400,
                "body": json.dumps({"error": "name and price are required"})
            }

        product = {
            "productId": str(uuid.uuid4()),
            "name": name,
            "price": Decimal(str(price)),
            "stock": int(stock)
        }
        table.put_item(Item=product)

        return {
            "statusCode": 201,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps(product, default=str)
        }
    except Exception as e:
        return {
            "statusCode": 500,
            "body": json.dumps({"error": str(e)})
        }
