"""
TruthLens AI - PDF Processing Module
Responsible for parsing PDF bytes, validation, checking password protection,
and extracting sequential text page-by-page.
"""

import io
import logging

try:
    from pypdf import PdfReader
    pypdf_available = True
except ImportError:
    pypdf_available = False

logger = logging.getLogger("TruthLensAI.PDFParser")

def parse_pdf(file_bytes: bytes) -> str:
    """
    Extracts text from all pages of a PDF document sequentially.
    
    Args:
        file_bytes: Raw binary bytes of the PDF file.
        
    Returns:
        Combined string of extracted text.
        
    Raises:
        ImportError: If pypdf library is not installed.
        ValueError: If PDF is encrypted, corrupted, or contains no readable text.
    """
    if not pypdf_available:
        raise ImportError(
            "The pypdf library is missing. Please run 'pip install pypdf' to enable PDF document parsing."
        )

    if not file_bytes:
        raise ValueError("PDF document data is empty.")


    try:
        pdf_stream = io.BytesIO(file_bytes)
        reader = PdfReader(pdf_stream)
        
        # Check for encryption / password security
        if reader.is_encrypted:
            raise ValueError("The uploaded PDF is password-protected or encrypted. Please remove encryption and try again.")
            
        total_pages = len(reader.pages)
        if total_pages == 0:
            raise ValueError("The PDF document contains zero pages.")

        logger.info(f"PDF parsed successfully. Found {total_pages} pages.")

        extracted_text_blocks = []
        
        # Iterate page-by-page sequentially to preserve reading flow
        for page_num in range(total_pages):
            page = reader.pages[page_num]
            text = page.extract_text()
            if text and text.strip():
                extracted_text_blocks.append(text.strip())
            else:
                logger.warning(f"No readable text on PDF page {page_num + 1}. Skipping page.")

        final_text = "\n\n".join(extracted_text_blocks).strip()
        
        if not final_text:
            raise ValueError("The PDF document contains no extractable text content. It may contain only scanned images.")
            
        return final_text

    except ValueError as val_err:
        raise val_err
    except Exception as e:
        logger.error(f"Error parsing PDF file: {e}")
        raise ValueError(f"Failed to read the PDF document. File may be corrupted: {str(e)}")
