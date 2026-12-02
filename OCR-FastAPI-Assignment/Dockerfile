
FROM python:3.12-slim

WORKDIR /app

# Copy and install dependencies
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Copy backend and frontend
COPY app/ ./app/
COPY frontend/ ./frontend/

# Expose application ports
EXPOSE 8000 8501

# Default command for FastAPI
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
