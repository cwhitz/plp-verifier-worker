# PLP Verifier Worker

Worker for inmate verification built as an AWS Lambda function.

## Overview

This Lambda function processes inmate verification requests from various sources including API Gateway, SQS, and direct invocations.

## Prerequisites

- Python 3.11+
- AWS CLI configured with appropriate credentials
- AWS SAM CLI (for local testing and deployment)

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Install development dependencies (for testing):
```bash
pip install -r requirements-dev.txt
```

## Local Development

### Running Tests

Run all tests:
```bash
python -m pytest test_lambda_function.py -v
```

Run tests with coverage:
```bash
python -m pytest test_lambda_function.py --cov=lambda_function --cov-report=html
```

### Local Testing with SAM

Test the function locally with SAM CLI:

```bash
# Test with a sample event
sam local invoke VerifierWorkerFunction -e event_examples/api_gateway_event.json

# Start API Gateway locally
sam local start-api
```

Then test the endpoint:
```bash
curl -X POST http://127.0.0.1:3000/verify \
  -H "Content-Type: application/json" \
  -d '{"inmate_id": "INM12345"}'
```

## Deployment

### Using AWS SAM

1. Build the application:
```bash
sam build
```

2. Deploy to AWS:
```bash
sam deploy --guided
```

Follow the prompts to configure:
- Stack name
- AWS Region
- Environment (dev/staging/prod)
- Confirm changes before deploy

For subsequent deployments:
```bash
sam deploy
```

### Using AWS CLI

Package the function:
```bash
zip -r function.zip lambda_function.py requirements.txt
```

Update the function:
```bash
aws lambda update-function-code \
  --function-name plp-verifier-worker \
  --zip-file fileb://function.zip
```

## Architecture

### Event Sources

The Lambda function supports multiple event sources:

1. **API Gateway**: HTTP POST requests to `/verify` endpoint
2. **SQS**: Batch processing of verification requests from an SQS queue
3. **Direct Invocation**: Programmatic invocation from other AWS services

### Request Format

```json
{
  "inmate_id": "INM12345",
  "first_name": "John",
  "last_name": "Doe",
  "date_of_birth": "1990-01-01",
  "facility": "County Jail"
}
```

### Response Format

Success response:
```json
{
  "statusCode": 200,
  "body": {
    "message": "Verification processed successfully",
    "result": {
      "inmate_id": "INM12345",
      "status": "pending",
      "message": "Verification initiated"
    }
  }
}
```

Error response:
```json
{
  "statusCode": 400,
  "body": {
    "error": "Invalid request",
    "message": "Missing required field: inmate_id"
  }
}
```

## Environment Variables

Configure the following environment variables in `template.yaml` or AWS Lambda console:

- `LOG_LEVEL`: Logging level (default: INFO)

## Monitoring

The function logs all processing activities to CloudWatch Logs. Monitor:

- Function invocations
- Error rates
- Duration
- Memory usage

## Security

- Function uses IAM roles for AWS service access
- API Gateway can be configured with API keys or AWS IAM authorization
- All sensitive data should be encrypted at rest and in transit

## Future Enhancements

- [ ] Add DynamoDB integration for storing verification results
- [ ] Implement actual verification logic against inmate databases
- [ ] Add retry mechanisms for failed verifications
- [ ] Implement dead letter queue for failed messages
- [ ] Add API authentication and authorization
- [ ] Implement rate limiting
- [ ] Add metrics and alarms

## License

[Add your license here]
