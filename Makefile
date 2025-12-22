.PHONY: help install install-dev test test-coverage clean build deploy local-api local-invoke lint

help: ## Show this help message
	@echo 'Usage: make [target]'
	@echo ''
	@echo 'Available targets:'
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "  %-20s %s\n", $$1, $$2}'

install: ## Install production dependencies
	pip install -r requirements.txt

install-dev: install ## Install development dependencies
	pip install -r requirements-dev.txt

test: ## Run unit tests
	python -m pytest test_lambda_function.py -v

test-coverage: ## Run tests with coverage report
	python -m pytest test_lambda_function.py --cov=lambda_function --cov-report=term --cov-report=html

lint: ## Run linting checks
	@which ruff > /dev/null 2>&1 || pip install ruff
	ruff check lambda_function.py test_lambda_function.py

format: ## Format code
	@which ruff > /dev/null 2>&1 || pip install ruff
	ruff format lambda_function.py test_lambda_function.py

clean: ## Clean build artifacts
	rm -rf .pytest_cache
	rm -rf htmlcov
	rm -rf .coverage
	rm -rf .aws-sam
	rm -rf __pycache__
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

build: ## Build SAM application
	sam build

deploy: build ## Deploy to AWS
	sam deploy

local-api: ## Run API Gateway locally
	sam local start-api

local-invoke: ## Invoke function locally with sample event
	sam local invoke VerifierWorkerFunction -e event_examples/api_gateway_event.json

package: ## Package Lambda function
	zip -r function.zip lambda_function.py requirements.txt
