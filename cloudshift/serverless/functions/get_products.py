import boto3
import json
import os

dynamodb = boto3.resource("dynamodb", region_name=os.getenv("AWS_REGION", "ap-south-1"))
table = dynamodb.Table(os.getenv("TABLE_NAME", "Products"))

def handler(event, context):
    try:
        result = table.scan()
        products = result.get("Items", [])
        return {
            "statusCode": 200,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps(products, default=str)
        }
    except Exception as e:
        return {
            "statusCode": 500,
            "body": json.dumps({"error": str(e)})
        }
