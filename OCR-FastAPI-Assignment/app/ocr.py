
import os
import base64
from io import BytesIO

from dotenv import load_dotenv
from groq import AsyncGroq
from PIL import (
    Image,
    ImageOps,
    ImageEnhance,
    ImageFilter,
    UnidentifiedImageError
)


# =====================================================
# CONFIGURATION
# =====================================================

load_dotenv()

GROQ_MODEL = os.getenv("GROQ_MODEL", "qwen/qwen3.8-27b")

SUPPORTED_FORMATS = ("PNG", "JPEG")

SUPPORTED_CONTENT_TYPES = (
    "image/png",
    "image/jpeg"
)

MAX_IMAGE_PIXELS = 30_000_000


# =====================================================
# OCR PROMPT
# =====================================================

OCR_PROMPT = """
You are a highly accurate OCR engine specialized in receipts
and document text extraction.

TASK:
Extract ALL visible text from the provided image.

IMPORTANT INSTRUCTIONS:

1. Read the document from TOP TO BOTTOM.
2. Follow the original reading order.
3. Preserve original wording, spelling, capitalization,
   numbers, dates, punctuation and symbols.
4. Do not correct spelling mistakes or rewrite text.
5. Keep each receipt item and its corresponding price
   together on the SAME LINE.
6. Do not separate item names from their prices.
7. Preserve headings, addresses, telephone numbers,
   dates, totals, subtotals, taxes and balance values.
8. Maintain the original document structure using line breaks.
9. Do not repeat any text.
10. Do not invent missing or unclear text.
11. If text is genuinely unreadable, write [UNCLEAR].
12. Ignore decorative borders and background patterns.
13. Do not describe the image.

OUTPUT RULES:
- Return plain text only.
- One receipt entry per line.
- Keep item names and prices together.
- Do not add explanations, introductions or conclusions.
"""


# =====================================================
# IMAGE VALIDATION
# =====================================================

def validate_image(image_bytes: bytes) -> None:
    """
    Validate uploaded PNG or JPEG image.
    """

    if not image_bytes:
        raise ValueError("Uploaded image is empty.")

    try:
        with Image.open(BytesIO(image_bytes)) as image:

            if image.format not in SUPPORTED_FORMATS:
                raise ValueError(
                    "Only PNG, JPG and JPEG images are supported."
                )

            image.verify()

    except (UnidentifiedImageError, OSError):
        raise ValueError("Invalid or corrupted image file.")


# =====================================================
# IMAGE PREPROCESSING
# =====================================================

def preprocess_image(image_bytes: bytes) -> bytes:
    """
    Enhance image readability and keep it within
    Groq's maximum image pixel limit.
    """

    try:
        with Image.open(BytesIO(image_bytes)) as original:

            # Correct image orientation
            image = ImageOps.exif_transpose(original)

            # Convert to grayscale
            image = image.convert("L")

            # Improve contrast
            image = ImageOps.autocontrast(
                image,
                cutoff=1
            )

            image = ImageEnhance.Contrast(
                image
            ).enhance(1.5)

            # Check image dimensions
            width, height = image.size
            total_pixels = width * height

            # Resize only when image exceeds pixel limit
            if total_pixels > MAX_IMAGE_PIXELS:

                scale = (
                    MAX_IMAGE_PIXELS / total_pixels
                ) ** 0.5

                new_width = int(width * scale)
                new_height = int(height * scale)

                image = image.resize(
                    (new_width, new_height),
                    Image.Resampling.LANCZOS
                )

            # Improve text sharpness
            image = image.filter(
                ImageFilter.UnsharpMask(
                    radius=2,
                    percent=150,
                    threshold=3
                )
            )

            # Convert to RGB for API compatibility
            image = image.convert("RGB")

            # Save processed image as PNG
            output = BytesIO()

            image.save(
                output,
                format="PNG",
                optimize=True
            )

            return output.getvalue()

    except (UnidentifiedImageError, OSError):
        raise ValueError(
            "Unable to preprocess uploaded image."
        )


# =====================================================
# OCR EXTRACTION
# =====================================================

async def extract_text(
    image_bytes: bytes,
    content_type: str
) -> str:
    """
    Extract text from an image using Groq Vision API.
    """

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY is not configured."
        )

    if content_type not in SUPPORTED_CONTENT_TYPES:
        raise ValueError(
            "Only PNG, JPG and JPEG images are supported."
        )

    if not image_bytes:
        raise ValueError("Uploaded image is empty.")

    # Validate original image
    validate_image(image_bytes)

    # Preprocess image
    processed_image = preprocess_image(image_bytes)

    # Convert processed image to Base64
    base64_image = base64.b64encode(
        processed_image
    ).decode("utf-8")

    # Preprocessing always outputs PNG
    image_url = f"data:image/png;base64,{base64_image}"

    client = AsyncGroq(api_key=api_key)

    try:

        response = await client.chat.completions.create(
            model=GROQ_MODEL,

            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": OCR_PROMPT
                        },
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": image_url
                            }
                        }
                    ]
                }
            ],

            temperature=0,
            max_tokens=900
        )

        extracted_text = (
            response.choices[0].message.content
        )

        return extracted_text.strip() if extracted_text else ""

    finally:
        await client.close()
