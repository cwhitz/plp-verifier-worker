FROM public.ecr.aws/lambda/python:3.11

# Install uv
RUN pip install uv

# Copy project files
COPY pyproject.toml uv.lock* ${LAMBDA_TASK_ROOT}/
COPY src/ ${LAMBDA_TASK_ROOT}/src/

# Install dependencies with uv
RUN uv sync --frozen

# Set the CMD to the handler
CMD ["src.lambda_handler.handler"]
