FROM public.ecr.aws/lambda/python:3.11

# Copy requirements.txt
COPY requirements.txt ${LAMBDA_TASK_ROOT}

# Install dependencies
RUN pip install -r ${LAMBDA_TASK_ROOT}/requirements.txt

# Copy the lambda handler
COPY src/ ${LAMBDA_TASK_ROOT}/

# Set the CMD to the handler
CMD ["lambda_handler.handler"]
