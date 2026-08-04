"""
TruthLens AI - DOCX Processing Module
Responsible for parsing Microsoft Word (DOCX) files, extracting paragraphs,
headings, tables, headers, footers, and formatting lists.
"""

import io
import logging

try:
    from docx import Document
    docx_available = True
except ImportError:
    docx_available = False

logger = logging.getLogger("TruthLensAI.DOCXParser")

def parse_docx(file_bytes: bytes) -> str:
    """
    Extracts text from paragraphs, tables, lists, headers, and footers in Word documents.
    
    Args:
        file_bytes: Raw binary bytes of the DOCX file.
        
    Returns:
        Combined string of extracted text.
        
    Raises:
        ImportError: If python-docx library is not installed.
        ValueError: If file is corrupted, empty, or unreadable.
    """
    if not docx_available:
        raise ImportError(
            "The python-docx library is missing. Please run 'pip install python-docx' to enable DOCX document parsing."
        )

    if not file_bytes:
        raise ValueError("DOCX document data is empty.")


    try:
        docx_stream = io.BytesIO(file_bytes)
        doc = Document(docx_stream)
        
        extracted_sections = []

        # 1. Extract Running Headers safely via paragraphs
        headers = []
        for section in doc.sections:
            try:
                header = section.header
                if header and not header.is_linked_to_previous:
                    h_text = "\n".join(p.text.strip() for p in header.paragraphs if p.text.strip())
                    if h_text:
                        headers.append(h_text)
            except Exception:
                pass
        if headers:
            extracted_sections.append("\n".join(set(headers)))

        # 2. Extract Body Paragraphs & Lists
        body_text = []
        for paragraph in doc.paragraphs:
            text = paragraph.text.strip()
            if not text:
                continue
                
            style_name = paragraph.style.name.lower() if paragraph.style and paragraph.style.name else ""
            
            # Format lists and paragraphs cleanly without artificial headers
            if "list" in style_name or (paragraph.style and paragraph.style.name.startswith("List")):
                body_text.append(f"• {text}")
            else:
                body_text.append(text)
                
        if body_text:
            extracted_sections.append("\n".join(body_text))

        # 3. Extract Tables
        table_text = []
        for table in doc.tables:
            table_rows = []
            for row in table.rows:
                row_cells = [cell.text.strip() for cell in row.cells if cell.text.strip()]
                if row_cells:
                    table_rows.append(" | ".join(row_cells))
            if table_rows:
                table_text.append("\n".join(table_rows))
        if table_text:
            extracted_sections.append("\n".join(table_text))

        # 4. Extract Running Footers safely via paragraphs
        footers = []
        for section in doc.sections:
            try:
                footer = section.footer
                if footer and not footer.is_linked_to_previous:
                    f_text = "\n".join(p.text.strip() for p in footer.paragraphs if p.text.strip())
                    if f_text:
                        footers.append(f_text)
            except Exception:
                pass
        if footers:
            extracted_sections.append("\n".join(set(footers)))

        # Combine all sections into clean natural text
        final_text = "\n\n".join(extracted_sections).strip()
        
        if not final_text:
            raise ValueError("The Word document contains no readable text content.")

        logger.info("DOCX document parsed and structured successfully.")
        return final_text


    except ValueError as val_err:
        raise val_err
    except Exception as e:
        logger.error(f"Error parsing DOCX file: {e}")
        raise ValueError(f"Failed to read the Word document. File may be corrupted: {str(e)}")
