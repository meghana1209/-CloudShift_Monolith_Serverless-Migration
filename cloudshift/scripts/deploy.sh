#!/bin/bash
set -e

REGION="ap-south-1"
TABLE_NAME="Products"
FUNCTIONS=("get_products" "add_product" "delete_product")

echo ">>> Creating DynamoDB table..."
aws dynamodb create-table \
  --cli-input-json file://serverless/dynamodb/table_schema.json \
  --region $REGION 2>/dev/null || echo "Table already exists, skipping."

echo ">>> Deploying Lambda functions..."
for FUNC in "${FUNCTIONS[@]}"; do
  echo "  Packaging $FUNC..."
  cd serverless/functions
  zip -q "${FUNC}.zip" "${FUNC}.py"
  
  echo "  Deploying $FUNC..."
  aws lambda create-function \
    --function-name "cloudshift-${FUNC}" \
    --runtime python3.12 \
    --role arn:aws:iam::${AWS_ACCOUNT_ID}:role/cloudshift-lambda-role \
    --handler "${FUNC}.handler" \
    --zip-file "fileb://${FUNC}.zip" \
    --environment "Variables={TABLE_NAME=${TABLE_NAME},AWS_REGION=${REGION}}" \
    --region $REGION 2>/dev/null || \
  aws lambda update-function-code \
    --function-name "cloudshift-${FUNC}" \
    --zip-file "fileb://${FUNC}.zip" \
    --region $REGION

  rm "${FUNC}.zip"
  cd ../..
done

echo ">>> Deployment complete!"
