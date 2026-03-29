import boto3
import json
import os

dynamodb = boto3.resource("dynamodb", region_name=os.getenv("AWS_REGION", "ap-south-1"))
table = dynamodb.Table(os.getenv("TABLE_NAME", "Products"))

def handler(event, context):
    try:
        product_id = event.get("pathParameters", {}).get("productId")
        if not product_id:
            return {
                "statusCode": 400,
                "body": json.dumps({"error": "productId is required"})
            }

        response = table.delete_item(
            Key={"productId": product_id},
            ReturnValues="ALL_OLD"
        )

        if "Attributes" not in response:
            return {
                "statusCode": 404,
                "body": json.dumps({"error": "Product not found"})
            }

        return {
            "statusCode": 200,
            "body": json.dumps({"message": "Product deleted", "productId": product_id})
        }
    except Exception as e:
        return {
            "statusCode": 500,
            "body": json.dumps({"error": str(e)})
        }
