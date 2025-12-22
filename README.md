# plp-verifier-worker

AWS Lambda worker function for inmate verification.

## Overview

This project contains an AWS Lambda function built with Python 3.11 that processes inmate verification requests. The function is designed to be deployed using AWS SAM (Serverless Application Model).

## Project Structure

```
plp-verifier-worker/
├── lambda_function.py       # Main Lambda handler
├── requirements.txt         # Production dependencies
├── requirements-dev.txt     # Development dependencies
├── template.yaml           # AWS SAM template
├── pyproject.toml          # Python project configuration
├── setup.cfg               # Pytest configuration
├── Makefile                # Build and deployment commands
├── events/                 # Sample event files for testing
│   └── example-event.json
└── tests/                  # Unit tests
    ├── __init__.py
    └── test_lambda_function.py
```

## Prerequisites

- Python 3.11 or higher
- AWS CLI configured with appropriate credentials
- AWS SAM CLI (for local testing and deployment)
- pip (Python package manager)

## Installation

### Install Production Dependencies

```bash
pip install -r requirements.txt
```

### Install Development Dependencies

```bash
pip install -r requirements-dev.txt
```

Or using make:

```bash
make install-dev
```

## Testing

### Run Unit Tests

```bash
pytest tests/
```

Or using make:

```bash
make test
```

### Run Tests with Coverage

```bash
pytest --cov=. --cov-report=html --cov-report=term tests/
```

Or using make:

```bash
make coverage
```

## Local Development

### Invoke Function Locally

Test the Lambda function locally with SAM CLI:

```bash
sam local invoke VerifierWorkerFunction --event events/example-event.json
```

Or using make:

```bash
make invoke-local
```

### Start Local API Gateway

Run a local API Gateway for testing:

```bash
sam local start-api
```

Then test with curl:

```bash
curl -X POST http://localhost:3000/verify \
  -H "Content-Type: application/json" \
  -d '{"inmate_id": "12345", "first_name": "John", "last_name": "Doe"}'
```

## Code Quality

### Format Code

```bash
black lambda_function.py tests/
```

Or using make:

```bash
make format
```

### Lint Code

```bash
flake8 lambda_function.py tests/
pylint lambda_function.py tests/
```

Or using make:

```bash
make lint
```

## Deployment

### Build the Application

```bash
sam build
```

Or using make:

```bash
make build
```

### Deploy to AWS

For first-time deployment (guided):

```bash
sam deploy --guided
```

For subsequent deployments:

```bash
sam deploy
```

Or using make:

```bash
make deploy
```

### Deployment Configuration

The deployment will:
- Create a Lambda function named `plp-verifier-worker`
- Set up API Gateway with a POST endpoint at `/verify`
- Configure CloudWatch Logs with 7-day retention
- Allocate 256 MB memory with 30-second timeout

## Environment Variables

The Lambda function uses the following environment variables (configured in `template.yaml`):

- `LOG_LEVEL`: Logging level (default: INFO)

## API Endpoints

### POST /verify

Processes an inmate verification request.

**Request Body:**
```json
{
  "inmate_id": "12345",
  "first_name": "John",
  "last_name": "Doe"
}
```

**Response (Success):**
```json
{
  "statusCode": 200,
  "body": {
    "message": "Verification processed successfully",
    "result": {
      "verified": true,
      "timestamp": "2025-12-22T05:26:04.848454+00:00",
      "data": {
        "inmate_id": "12345",
        "first_name": "John",
        "last_name": "Doe"
      }
    }
  }
}
```

**Response (Invalid JSON):**
```json
{
  "statusCode": 400,
  "body": {
    "message": "Invalid JSON in request body"
  }
}
```

**Response (Error):**
```json
{
  "statusCode": 500,
  "body": {
    "message": "Internal server error"
  }
}
```

## Development Workflow

1. **Make changes** to `lambda_function.py`
2. **Write tests** in `tests/test_lambda_function.py`
3. **Run tests** with `make test`
4. **Format code** with `make format`
5. **Lint code** with `make lint`
6. **Test locally** with `make invoke-local`
7. **Build** with `make build`
8. **Deploy** with `make deploy`

## Troubleshooting

### Common Issues

1. **SAM CLI not found**: Install AWS SAM CLI following the [official guide](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/install-sam-cli.html)

2. **Python version mismatch**: Ensure you're using Python 3.11 or higher

3. **AWS credentials not configured**: Run `aws configure` to set up your credentials

## License

This project is proprietary software.
