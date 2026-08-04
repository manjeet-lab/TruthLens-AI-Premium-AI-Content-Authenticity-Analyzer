"""
TruthLens AI - Chunker Module
Responsible for dividing long documents into logical text chunks with context overlap,
respecting paragraph and sentence boundaries where possible.
"""

import logging

logger = logging.getLogger("TruthLensAI.Chunker")

def split_text(text: str, chunk_size: int = 12000, overlap: int = 1500) -> list[str]:
    """
    Splits text content into semantic boundaries of chunk_size with overlap margins.
    
    Args:
        text: Raw text string to split.
        chunk_size: Maximum target character size per chunk.
        overlap: Character count overlap between consecutive chunks.
        
    Returns:
        List of text chunks.
    """
    text = text.strip()
    if not text:
        return []
    
    # If content fits in a single chunk, return it directly
    if len(text) <= chunk_size:
        return [text]
        
    chunks = []
    start = 0
    text_len = len(text)
    
    while start < text_len:
        end = start + chunk_size
        
        # If remaining text fits in the current chunk, grab it all and finish
        if end >= text_len:
            chunks.append(text[start:])
            break
            
        # Search for a clean break point (paragraph, newline, sentence, or space)
        # Scan backward from the end point up to half the chunk size
        boundary = text.rfind("\n\n", start, end)
        if boundary == -1 or boundary < start + (chunk_size // 2):
            boundary = text.rfind("\n", start, end)
        if boundary == -1 or boundary < start + (chunk_size // 2):
            boundary = text.rfind(". ", start, end)
        if boundary == -1 or boundary < start + (chunk_size // 2):
            boundary = text.rfind(" ", start, end)
            
        # If a valid break point was found, split there
        if boundary != -1 and boundary > start:
            chunks.append(text[start:boundary].strip())
            # Backtrack start point by the overlap limit
            start = boundary - overlap
        else:
            # Fallback to hard split
            chunks.append(text[start:end].strip())
            start = end - overlap
            
        # Safeguard against infinite loops (if start doesn't progress)
        if start < 0:
            start = 0
        if end - start <= overlap:
            start = end  # Force progress
            
    logger.info(f"Successfully segmented document of {text_len} characters into {len(chunks)} chunks.")
    return chunks
