"""
TruthLens AI - Image Parsing & Preprocessing Module
Responsible for validating format headers, checking for corruption, resizing large images,
and preparing visual media bytes for Gemini Vision API ingestion.
"""

import io
import logging

try:
    from PIL import Image
    pil_available = True
except ImportError:
    pil_available = False

logger = logging.getLogger("TruthLensAI.ImageParser")

SUPPORTED_FORMATS = {"PNG", "JPEG", "JPG", "WEBP"}
MAX_DIMENSION = 2048  # Prevent API timeout issues from extremely high-res images

def parse_and_validate_image(file_bytes: bytes, filename: str = "uploaded_file") -> tuple[bytes, str]:
    """
    Validates image structure, format, checks for corruption, and prepares it.
    
    Args:
        file_bytes: Raw bytes of the uploaded image.
        filename: Name of the uploaded file for format extraction fallback.
        
    Returns:
        Tuple of (processed_bytes, mime_type).
        
    Raises:
        ImportError: If Pillow (PIL) is not installed.
        ValueError: If file type is unsupported, empty, or corrupted.
    """
    if not pil_available:
        raise ImportError(
            "The Pillow (PIL) library is missing. Please run 'pip install Pillow' to enable image parsing."
        )

    if not file_bytes:
        raise ValueError("Uploaded image file is empty.")


    try:
        # Load image with PIL to verify integrity
        image = Image.open(io.BytesIO(file_bytes))
        image.verify()  # Check for file corruption
        
        # Re-open after verify() since verify() closes the stream or invalidates state
        image = Image.open(io.BytesIO(file_bytes))
    except Exception as e:
        logger.error(f"Image corruption check failed: {e}")
        raise ValueError("The uploaded image file appears to be corrupted or invalid.")

    # Validate image format
    img_format = image.format
    if not img_format or img_format.upper() not in SUPPORTED_FORMATS:
        raise ValueError(
            f"Unsupported image format '{img_format}'. Supported types: PNG, JPG, JPEG, WEBP."
        )

    # Determine MIME type
    mime_type = f"image/{img_format.lower()}"
    if img_format == "JPG":
        mime_type = "image/jpeg"

    # Resize image if dimensions are extremely large
    width, height = image.size
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        logger.info(f"Image dimensions ({width}x{height}) exceed limit. Downscaling image...")
        
        # Calculate aspect ratio preserving dimensions
        if width > height:
            new_width = MAX_DIMENSION
            new_height = int(height * (MAX_DIMENSION / width))
        else:
            new_height = MAX_DIMENSION
            new_width = int(width * (MAX_DIMENSION / height))
            
        image = image.resize((new_width, new_height), Image.Resampling.LANCZOS)
        
        # Save rescaled image back into bytes
        output_buffer = io.BytesIO()
        image.save(output_buffer, format=img_format)
        file_bytes = output_buffer.getvalue()
        logger.info(f"Resized image successfully to {new_width}x{new_height}.")

    return file_bytes, mime_type
