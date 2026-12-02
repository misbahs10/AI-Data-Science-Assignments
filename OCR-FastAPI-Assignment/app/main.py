
from fastapi import FastAPI, UploadFile, File, HTTPException
from groq import APIError

from app.ocr import extract_text, validate_image


# =====================================================
# FASTAPI CONFIGURATION
# =====================================================

app = FastAPI(
    title="VisionText OCR API",
    description="AI-powered OCR API using FastAPI and Groq Vision.",
    version="1.0.0"
)

MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB


# =====================================================
# HOME ROUTE
# =====================================================

@app.get("/")
async def home():
    return {
        "message": "VisionText OCR API is running!",
        "status": "success",
        "docs": "/docs"
    }


# =====================================================
# HEALTH CHECK
# =====================================================

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "OCR API"
    }


# =====================================================
# OCR ENDPOINT
# =====================================================

@app.post("/ocr")
async def perform_ocr(file: UploadFile = File(...)):

    try:

        # -----------------------------------------
        # Validate MIME type
        # -----------------------------------------

        if file.content_type not in ("image/png", "image/jpeg"):
            raise HTTPException(
                status_code=400,
                detail="Only PNG, JPG and JPEG images are supported."
            )

        # -----------------------------------------
        # Read uploaded image
        # -----------------------------------------

        image_bytes = await file.read(MAX_FILE_SIZE + 1)

        if not image_bytes:
            raise HTTPException(
                status_code=400,
                detail="Uploaded image is empty."
            )

        # -----------------------------------------
        # Check file size
        # -----------------------------------------

        if len(image_bytes) > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=413,
                detail="Image size must not exceed 10 MB."
            )

        # -----------------------------------------
        # Validate image content
        # -----------------------------------------

        validate_image(image_bytes)

        # -----------------------------------------
        # Extract text using Groq Vision
        # -----------------------------------------

        extracted_text = await extract_text(
            image_bytes,
            file.content_type
        )

        # -----------------------------------------
        # Return successful response
        # -----------------------------------------

        return {
            "status": "success",
            "filename": file.filename,
            "extracted_text": extracted_text
        }

    # =============================================
    # EXCEPTION HANDLING
    # =============================================

    except HTTPException:
        raise

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except RuntimeError as error:
        print("SERVER CONFIGURATION ERROR:", str(error))

        raise HTTPException(
            status_code=500,
            detail="Server configuration error."
        )

    except APIError as error:

        print("\n========== GROQ API ERROR ==========")
        print("Status Code:", error.status_code)
        print("Error:", str(error))
        print("====================================\n")

        raise HTTPException(
            status_code=502,
            detail="Groq API request failed. Check backend terminal."
        )

    finally:

        await file.close()
