# ADR-001: Migrate Monolithic Flask App to Serverless Architecture on AWS

## Status
Accepted

## Context
The original product API was built as a monolithic Flask application running on EC2 with a MySQL database. While functional, this architecture had several limitations:
- Fixed EC2 cost regardless of traffic volume
- Tight coupling between routes made independent scaling impossible
- Manual deployment process with no automated testing
- Single point of failure with no automatic recovery

## Decision
Migrate the monolithic application to a serverless architecture using:
- **AWS Lambda** — one function per API route (get, add, delete)
- **Amazon API Gateway** — HTTP routing and request validation
- **Amazon DynamoDB** — NoSQL replacement for MySQL
- **AWS IAM** — least-privilege role per Lambda function
- **AWS CloudWatch** — monitoring and alerting

## Alternatives Considered

| Option | Pros | Cons |
|--------|------|------|
| Keep EC2 monolith | Simple, familiar | Fixed cost, no auto-scale, manual ops |
| Containerise with ECS | Portable, scalable | Higher ops overhead, still always-on cost |
| Serverless (chosen) | Pay-per-use, auto-scale, low ops | Cold start latency, DynamoDB learning curve |

## Consequences

**Positive:**
- Pay only per invocation — zero cost at zero traffic
- Each Lambda function scales independently
- Deployment is automated via scripts and CI/CD
- IAM roles enforce security boundaries between functions

**Trade-offs:**
- Cold start latency (~200ms) on first invocation after idle period
- MySQL relational queries replaced by DynamoDB access patterns — requires schema redesign
- Debugging distributed functions is more complex than a single app

## Cost Analysis

| | Monolith (EC2 t3.micro) | Serverless (Lambda + DynamoDB) |
|-|------------------------|-------------------------------|
| Monthly base cost | ~$8.50 | $0 (free tier covers most usage) |
| Scaling | Manual | Automatic |
| Ops effort | High | Low |

## References
- [AWS Serverless Best Practices](https://docs.aws.amazon.com/lambda/latest/dg/best-practices.html)
- [12-Factor App Methodology](https://12factor.net)
