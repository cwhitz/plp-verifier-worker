# Makefile for plp-verifier-worker

.PHONY: help install install-dev test clean build deploy invoke-local

help:
	@echo "Available commands:"
	@echo "  make install       - Install production dependencies"
	@echo "  make install-dev   - Install development dependencies"
	@echo "  make test          - Run tests"
	@echo "  make coverage      - Run tests with coverage report"
	@echo "  make lint          - Run code linting"
	@echo "  make format        - Format code with black"
	@echo "  make clean         - Remove build artifacts"
	@echo "  make build         - Build SAM application"
	@echo "  make deploy        - Deploy to AWS"
	@echo "  make invoke-local  - Invoke function locally"

install:
	pip install -r requirements.txt

install-dev:
	pip install -r requirements-dev.txt

test:
	pytest tests/

coverage:
	pytest --cov=. --cov-report=html --cov-report=term tests/

lint:
	flake8 lambda_function.py tests/
	pylint lambda_function.py tests/

format:
	black lambda_function.py tests/

clean:
	rm -rf .pytest_cache .coverage htmlcov __pycache__ tests/__pycache__
	rm -rf .aws-sam build dist *.egg-info
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

build:
	sam build

deploy:
	sam deploy --guided

invoke-local:
	sam local invoke VerifierWorkerFunction --event events/example-event.json

start-api:
	sam local start-api
