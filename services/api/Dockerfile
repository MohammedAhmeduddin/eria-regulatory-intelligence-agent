FROM python:3.11-slim

WORKDIR /app

# Copy app code
COPY ./app /app/app

# Install dependencies (simple for now)
RUN pip install --no-cache-dir fastapi "uvicorn[standard]" pydantic-settings python-json-logger

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
