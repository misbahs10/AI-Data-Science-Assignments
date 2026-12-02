# VisionText | AI OCR Studio

An AI-powered OCR application that extracts editable text from images using Groq Vision AI, FastAPI, and Streamlit.

## Overview

VisionText is an intelligent OCR application designed to extract text from uploaded document images and receipts. It uses Groq's Vision-capable language model to process images and return readable text.

## Features

- Upload PNG and JPEG images.
- AI-powered text extraction.
- Image preprocessing for improved readability.
- FastAPI backend for OCR processing.
- Streamlit frontend with an interactive interface.
- Docker and Docker Compose support.
- Environment-based API key configuration.

## Tech Stack

- Python
- FastAPI
- Streamlit
- Groq API
- Pillow (PIL)
- Docker
- Docker Compose

## Project Structure

```text
OCR-FastAPI-Assignment/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   └── ocr.py
│
├── frontend/
│   └── streamlit_app.py
│
├── .dockerignore
├── .env.example
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/misbahs10/AI-Data-Science-Assignments.git
cd AI-Data-Science-Assignments/OCR-FastAPI-Assignment
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file using `.env.example`:

```env
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=qwen/qwen3.8-27b
```

Replace the placeholder with your own Groq API key.

**Never upload your actual `.env` file or API key to GitHub.**

## Run Locally

Start the FastAPI backend:

```bash
uvicorn app.main:app --reload
```

Start the Streamlit frontend in another terminal:

```bash
streamlit run frontend/streamlit_app.py
```

Open the application:

- Frontend: http://localhost:8501
- Backend: http://localhost:8000
- API Documentation: http://localhost:8000/docs

## Docker Deployment

Build and start both containers:

```bash
docker compose build
docker compose up -d
```

Check container status:

```bash
docker compose ps
```

Access the application:

- Streamlit: http://localhost:8501
- FastAPI: http://localhost:8000
- Swagger Docs: http://localhost:8000/docs

Stop containers:

```bash
docker compose down
```

## Docker Hub

Published Docker images:

- Backend: `misbahsajjad/visiontext-ocr-studio:backend-1.0`
- Frontend: `misbahsajjad/visiontext-ocr-studio:frontend-1.0`

[View Docker Hub Repository](https://hub.docker.com/r/misbahsajjad/visiontext-ocr-studio)

## API Endpoint

| Method | Endpoint | Description |
|---|---|---|
| POST | `/ocr` | Extract text from an uploaded image |

For API testing, visit the FastAPI Swagger documentation at `/docs`.

## Author

**Misbah Sajjad**

GitHub: [misbahs10](https://github.com/misbahs10)

LinkedIn: [Misbah Sajjad](https://linkedin.com/in/misbahsajjad23)

---

*VisionText — Turning images into intelligent text.*
