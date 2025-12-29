.PHONY: build test deploy clean

AWS_REGION ?= us-east-1
AWS_ACCOUNT_ID ?= $(shell aws sts get-caller-identity --query Account --output text)
IMAGE_REPO_NAME := plp-verifier-worker
IMAGE_TAG := latest
ECR_URI := $(AWS_ACCOUNT_ID).dkr.ecr.$(AWS_REGION).amazonaws.com/$(IMAGE_REPO_NAME)

build:
	@echo "Building Docker image..."
	docker build -t $(IMAGE_REPO_NAME):$(IMAGE_TAG) .

test:
	@echo "Running tests..."
	python -m pytest tests/ -v

deploy:
	@echo "Deploying Lambda function..."
	sam deploy --guided

push-image: build
	@echo "Creating ECR repository if it doesn't exist..."
	aws ecr create-repository --repository-name $(IMAGE_REPO_NAME) --region $(AWS_REGION) || true
	@echo "Logging into ECR..."
	aws ecr get-login-password --region $(AWS_REGION) | docker login --username AWS --password-stdin $(ECR_URI)
	@echo "Tagging and pushing image to ECR..."
	docker tag $(IMAGE_REPO_NAME):$(IMAGE_TAG) $(ECR_URI):$(IMAGE_TAG)
	docker push $(ECR_URI):$(IMAGE_TAG)

local-invoke: build
	@echo "Running Lambda locally with SAM..."
	sam local start-api

run-container: build
	@echo "Running container locally..."
	docker run -p 9000:8080 $(IMAGE_REPO_NAME):$(IMAGE_TAG)

clean:
	@echo "Cleaning up..."
	docker rmi $(IMAGE_REPO_NAME):$(IMAGE_TAG) || true
	rm -rf .aws-sam
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete || true

help:
	@echo "Available targets:"
	@echo "  make build          - Build Docker image"
	@echo "  make test           - Run tests"
	@echo "  make deploy         - Deploy using SAM"
	@echo "  make push-image     - Push image to ECR"
	@echo "  make local-invoke   - Run Lambda locally with SAM"
	@echo "  make run-container  - Run container locally"
	@echo "  make clean          - Clean up artifacts"
