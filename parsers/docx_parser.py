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

        # 1. Extract Running Headers (from all document sections)
        headers = []
        for index, section in enumerate(doc.sections):
            header = section.header
            if header and header.text.strip():
                headers.append(header.text.strip())
        if headers:
            extracted_sections.append("=== Headers ===\n" + "\n".join(set(headers)))

        # 2. Extract Body Paragraphs & List Structures
        # Paragraph styles identify headings, lists, or normal text automatically in python-docx
        body_text = []
        for paragraph in doc.paragraphs:
            text = paragraph.text.strip()
            if not text:
                continue
                
            style_name = paragraph.style.name.lower()
            
            # Format headings, lists and normal paragraphs differently to preserve context
            if "heading" in style_name:
                body_text.append(f"\n[Heading] {text}\n")
            elif "list" in style_name or paragraph.style.name.startswith("List"):
                body_text.append(f"• {text}")
            else:
                body_text.append(text)
                
        if body_text:
            extracted_sections.append("=== Document Body ===\n" + "\n".join(body_text))

        # 3. Extract Tables
        table_text = []
        for t_index, table in enumerate(doc.tables):
            table_rows = []
            for row in table.rows:
                row_cells = [cell.text.strip() for cell in row.cells if cell.text.strip()]
                if row_cells:
                    table_rows.append(" | ".join(row_cells))
            if table_rows:
                table_text.append(f"\n[Table {t_index + 1}]\n" + "\n".join(table_rows))
        if table_text:
            extracted_sections.append("=== Tabular Data ===\n" + "\n".join(table_text))

        # 4. Extract Running Footers
        footers = []
        for index, section in enumerate(doc.sections):
            footer = section.footer
            if footer and footer.text.strip():
                footers.append(footer.text.strip())
        if footers:
            extracted_sections.append("=== Footers ===\n" + "\n".join(set(footers)))

        # Combine all sections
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
