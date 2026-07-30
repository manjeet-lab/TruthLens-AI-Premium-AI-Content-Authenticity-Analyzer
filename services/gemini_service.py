"""
TruthLens AI - Google Gemini API Integration Service
Handles secure configuration, API client initialization, retry logic, 
error mitigation, and JSON validation using Google Gemini 2.5 Flash.
"""

import os
import time
import json
import logging
from typing import List, Dict, Union, Any
from pydantic import BaseModel, Field

# Setup simple logger
logger = logging.getLogger("TruthLensAI.GeminiService")
logging.basicConfig(level=logging.INFO)

# Google GenAI imports
try:
    from google import genai
    from google.genai import types
    from google.genai.errors import APIError
except ImportError:
    logger.error("Failed to import google-genai. Ensure 'google-genai' is installed.")

# Prompt configurations imports
try:
    from prompts.text_prompts import TEXT_SYSTEM_INSTRUCTION
    from prompts.image_prompts import IMAGE_SYSTEM_INSTRUCTION
except ImportError:
    TEXT_SYSTEM_INSTRUCTION = "You are TruthLens AI. Analyze text authenticity and return JSON."
    IMAGE_SYSTEM_INSTRUCTION = "You are TruthLens AI. Analyze image authenticity and return JSON."


# --- CUSTOM SERVICE EXCEPTIONS ---

class GeminiError(Exception):
    """Base exception class for TruthLens Gemini integration service."""
    pass


class GeminiAPIKeyError(GeminiError):
    """Raised when the API key is invalid, missing, or unauthorized."""
    pass


class GeminiQuotaError(GeminiError):
    """Raised when the API quota or rate limits are exceeded."""
    pass


class GeminiTimeoutError(GeminiError):
    """Raised when the API connection request times out."""
    pass


class GeminiResponseError(GeminiError):
    """Raised when the API returns an invalid format or JSON parsing fails."""
    pass


# --- STRUCTURED JSON OUTPUT SCHEMAS ---

class AuthenticityReport(BaseModel):
    """
    Pydantic schema representing the forced structured JSON response from Gemini.
    Matches prompt-specific outputs exactly.
    """
    verdict: str = Field(
        description="Linguistic estimation score. Must be one of: 'Likely Human-Created', 'Likely AI-Generated', 'Likely AI-Assisted', or 'Inconclusive'"
    )
    confidence: float = Field(
        description="Confidence estimation of the verdict representing values from 0.0 (low) to 1.0 (high)"
    )
    risk_level: str = Field(
        description="Calculated risk estimation of presence of synthetic generation. Must be 'Low', 'Medium', or 'High'"
    )
    summary: str = Field(
        description="A 1-2 sentence overall summary of the content verification assessment"
    )
    ai_indicators: List[str] = Field(
        description="List of specific observed synthetic indicators, footprints, stylistic repetitions, or visual artifacts"
    )
    human_indicators: List[str] = Field(
        description="List of specific observed human indicators, formatting mistakes, unique context details, or personal details"
    )
    limitations: str = Field(
        description="Text describing the limitations of this scan (e.g. content length limits, resolution limits)"
    )
    recommendations: List[str] = Field(
        description="Next steps recommended for manual human validation"
    )
    reasoning: str = Field(
        description="Detailed forensic explanation outlining the stylistic, semantic, or structural signals used to make the verdict"
    )


# --- CORE SERVICE IMPLEMENTATION ---

class GeminiService:
    """
    Reusable integration client wrapping Google Gemini 2.5 Flash SDK.
    Handles secure ingestion, network retries, and strict schema validation.
    """
    def __init__(self, api_key: str = ""):
        # Load API Key dynamically, fall back to environment variable
        self.api_key = api_key or os.getenv("GEMINI_API_KEY", "")
        self.model_name = "gemini-2.5-flash"
        
        # Disable client loading if no API key is available
        self.client = None
        if self.api_key:
            try:
                self.client = genai.Client(api_key=self.api_key)
            except Exception as e:
                logger.error(f"Failed to initialize Gemini Client: {e}")

    def analyze_content(self, content: Union[str, bytes], content_type: str) -> Dict[str, Any]:
        """
        Public reusable gateway to run content verification scans.
        
        Args:
            content: Raw text string (for text, pdf, docx) or raw bytes (for images).
            content_type: Ingestion indicator tag. Supported tags: "text", "image/png", "image/jpeg", "image/webp".
            
        Returns:
            Dict containing parsed structured authenticity parameters.
            
        Raises:
            GeminiAPIKeyError, GeminiQuotaError, GeminiTimeoutError, GeminiResponseError
        """
        # 1. API Key Validation
        if not self.api_key:
            raise GeminiAPIKeyError("No API Key detected. Please configure GEMINI_API_KEY in your settings.")
        
        if not self.client:
            try:
                self.client = genai.Client(api_key=self.api_key)
            except Exception as e:
                raise GeminiAPIKeyError(f"Failed to initialize API client: {str(e)}")

        # 2. Content Payload Routing Setup
        is_image = content_type.startswith("image/")
        
        if is_image:
            if not isinstance(content, bytes):
                raise ValueError("Image content must be passed as raw bytes.")
            
            # Format visual binary payload block
            content_parts = [
                types.Part.from_bytes(
                    data=content,
                    mime_type=content_type
                )
            ]
            system_instruction = IMAGE_SYSTEM_INSTRUCTION
        else:
            if not isinstance(content, str):
                raise ValueError("Text, PDF, and DOCX contents must be extracted into standard string strings.")
            
            content_parts = [content]
            system_instruction = TEXT_SYSTEM_INSTRUCTION

        # 3. Configure generation options with strict schema parameters
        config = types.GenerateContentConfig(
            system_instruction=system_instruction,
            temperature=0.1,  # Set low temperature for deterministic forensic results
            response_mime_type="application/json",
            response_schema=AuthenticityReport,  # Force Gemini to return valid JSON matching Pydantic
        )

        # 4. Request API call execution with retry logic
        max_attempts = 3
        backoff_delay = 2.0
        
        for attempt in range(1, max_attempts + 1):
            try:
                logger.info(f"Dispatching content analysis request to Gemini (Attempt {attempt}/{max_attempts})...")
                
                # Make API Call
                response = self.client.models.generate_content(
                    model=self.model_name,
                    contents=content_parts,
                    config=config
                )
                
                # Verify response contents
                if not response or not response.text:
                    raise GeminiResponseError("Gemini API returned an empty or structural null response text.")

                # Extract and parse response
                parsed_json = json.loads(response.text)
                
                # Return successfully parsed validation structure
                logger.info("Content authenticity report parsed and validated successfully.")
                return parsed_json

            except APIError as api_err:
                logger.warning(f"Google API Error encountered: Code {api_err.code} - {api_err.message}")
                
                # Match error status codes
                if api_err.code == 403:
                    raise GeminiAPIKeyError("Unauthorized API Request. The provided Gemini API Key is invalid or expired.")
                elif api_err.code == 429:
                    if attempt == max_attempts:
                        raise GeminiQuotaError("API Limit reached. Gemini quota exceeded. Please try again later.")
                elif api_err.code in [408, 504]:
                    if attempt == max_attempts:
                        raise GeminiTimeoutError("Connection timed out. Gemini API failed to respond within time boundaries.")
                else:
                    if attempt == max_attempts:
                        raise GeminiError(f"API Connection error: {api_err.message}")

            except json.JSONDecodeError as json_err:
                logger.warning(f"Failed to parse Gemini response as JSON: {json_err}")
                if attempt == max_attempts:
                    raise GeminiResponseError("Failed to parse analysis response. Gemini output was structurally invalid JSON.")

            except Exception as e:
                logger.error(f"Unexpected connection exception during API execution: {e}")
                if attempt == max_attempts:
                    raise GeminiError(f"Unexpected API integration failure: {str(e)}")

            # Wait before retry with simple backoff delay
            time.sleep(backoff_delay)
            backoff_delay *= 2.0

        raise GeminiError("API Request failed to complete after multiple configuration attempts.")
