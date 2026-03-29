

# CloudShift — Monolith to Serverless Migration on AWS

## Overview
CloudShift demonstrates the migration of a monolithic Flask + MySQL e-commerce product API to a fully serverless architecture on AWS using Lambda, API Gateway, and DynamoDB. The project documents architecture decisions, trade-offs, and measurable outcomes.

## Architecture

### Before (Monolith)
```
Client → Flask App (EC2) → MySQL DB
```

### After (Serverless)
```
Client → API Gateway → Lambda Functions → DynamoDB
```

## Tech Stack
| Layer      | Monolith     | Serverless         |
|------------|--------------|--------------------|
| Compute    | Flask on EC2 | AWS Lambda         |
| Storage    | MySQL        | Amazon DynamoDB    |
| API        | Flask routes | Amazon API Gateway |
| Security   | Basic auth   | AWS IAM            |
| Monitoring | Manual       | AWS CloudWatch     |

## Key Design Decisions
- See [ADR-001](architecture/decisions/ADR-001-monolith-to-serverless.md)

## Project Structure
```
cloudshift/
├── monolith/           # Original Flask + MySQL app
├── serverless/         # Migrated Lambda functions + DynamoDB
├── tests/              # Unit tests for both versions
├── scripts/            # Deployment scripts
└── architecture/       # Diagrams and ADRs
```

## How to Run (Monolith)
```bash
cd monolith
pip install -r requirements.txt
# Set up MySQL and update DB_CONFIG in app.py
python app.py
```

## How to Deploy (Serverless)
```bash
cd serverless
pip install -r requirements.txt -t .
zip -r function.zip .
bash ../scripts/deploy.sh
```

## Outcomes
- Eliminated fixed EC2 cost — Lambda charges only on invocation
- Reduced average response latency by decoupling services
- Enabled independent scaling per function
- Improved security posture via IAM least-privilege per function
