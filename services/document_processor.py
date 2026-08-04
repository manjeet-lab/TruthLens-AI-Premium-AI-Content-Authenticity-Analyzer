"""
TruthLens AI - Document Processing & Text Analysis Module
Orchestrates text parsing, chunk segmentation, Map-Reduce chunk analyses, 
and consolidated report generation using the Gemini integration service.
"""

import logging
from typing import List, Dict, Any
from services.chunker import split_text
from services.gemini_service import GeminiService, GeminiError
from parsers.image_parser import parse_and_validate_image
from parsers.pdf_parser import parse_pdf
from parsers.docx_parser import parse_docx

logger = logging.getLogger("TruthLensAI.DocumentProcessor")

class DocumentProcessor:
    """
    Coordinates multi-format document text extraction, boundary chunking, 
    and Map-Reduce report aggregation for content verification.
    """
    def __init__(self, gemini_service: GeminiService):
        """
        Initializes the document processor with a configured Gemini Service.
        """
        self.gemini_service = gemini_service
        self.chunk_size = 12000
        self.overlap = 1500

    def process_file(self, file_bytes: bytes, filename: str, mime_type: str) -> Dict[str, Any]:
        """
        Public orchestrator to validate and process any supported file ingestion format.
        
        Args:
            file_bytes: Raw binary content of the file.
            filename: Original uploaded file name.
            mime_type: File MIME type context.
            
        Returns:
            Dict report matching the authenticity JSON schema.
            
        Raises:
            ValueError: If file is corrupted, encrypted, empty, or unsupported format.
            GeminiError: If an API timeout, quota, or network exception occurs.
        """
        if not file_bytes:
            raise ValueError("The uploaded file contains no data.")

        ext = filename.split(".")[-1].lower() if "." in filename else ""

        # Route PDF Ingestion
        if ext == "pdf" or mime_type == "application/pdf":
            logger.info(f"Routing file '{filename}' to PDF parser...")
            extracted_text = parse_pdf(file_bytes)
            return self.analyze_text(extracted_text)

        # Route DOCX Ingestion
        elif ext == "docx" or mime_type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
            logger.info(f"Routing file '{filename}' to DOCX parser...")
            extracted_text = parse_docx(file_bytes)
            return self.analyze_text(extracted_text)

        # Route Image Ingestion
        elif ext in ["png", "jpg", "jpeg", "webp"] or mime_type.startswith("image/"):
            logger.info(f"Routing file '{filename}' to Image analysis...")
            return self.analyze_image(file_bytes, filename)

        # Fallback for plain text uploads or unrecognized extensions
        elif ext == "txt" or mime_type == "text/plain":
            try:
                text_content = file_bytes.decode("utf-8")
            except UnicodeDecodeError:
                text_content = file_bytes.decode("latin-1")
            return self.analyze_text(text_content)

        else:
            raise ValueError(
                f"Unsupported file format '.{ext}'. Supported types: PDF, DOCX, PNG, JPG, JPEG, WEBP, TXT."
            )


    def analyze_image(self, file_bytes: bytes, filename: str = "uploaded_file") -> Dict[str, Any]:
        """
        Analyzes uploaded visual media for authenticity markers using Gemini Vision.
        
        Args:
            file_bytes: Raw binary bytes of the image.
            filename: Original name of the uploaded image file.
            
        Returns:
            Dict containing the structured report JSON object.
            
        Raises:
            ValueError: If the file type is unsupported, empty, or corrupted.
            GeminiError: If an API timeout, quota, or network exception occurs.
        """
        # 1. Parse and validate image structure/limits
        processed_bytes, mime_type = parse_and_validate_image(file_bytes, filename)
        
        # 2. Invoke reusable Gemini Service Vision channel
        logger.info(f"Forwarding image '{filename}' ({mime_type}) to Gemini Vision client...")
        return self.gemini_service.analyze_content(processed_bytes, mime_type)


    def analyze_text(self, text: str) -> Dict[str, Any]:
        """
        Analyzes plain text input for authenticity, automatically handling 
        chunking and report aggregation for large files.
        
        Args:
            text: Raw input text from textarea.
            
        Returns:
            Dict containing the final consolidated structured report matching schema.
            
        Raises:
            ValueError: If input text is empty or invalid.
            GeminiError: For Gemini API network/quota/timeout failures.
        """
        # 1. Validation & Input Sanitization
        text = text.strip()
        if not text:
            raise ValueError("Input text is empty. Please provide content to analyze.")
            
        word_count = len(text.split())
        if word_count < 15:
            # Stylistic analysis requires at least 15 words to be meaningful
            logger.warning("Submitted text is extremely short.")

        # 2. Decide processing route based on character length boundaries
        if len(text) <= self.chunk_size:
            logger.info("Content fits in single request window. Executing single-stage analysis.")
            return self.gemini_service.analyze_content(text, "text")
            
        # 3. Multi-chunk processing (Map-Reduce Flow)
        logger.info(f"Content length ({len(text)} chars) exceeds single request limit. Initializing chunked analysis.")
        chunks = split_text(text, chunk_size=self.chunk_size, overlap=self.overlap)
        
        chunk_reports = []
        for index, chunk in enumerate(chunks):
            logger.info(f"Analyzing chunk {index + 1} of {len(chunks)}...")
            try:
                report = self.gemini_service.analyze_content(chunk, "text")
                chunk_reports.append(report)
            except GeminiError as e:
                logger.error(f"Failed to analyze chunk {index + 1}: {e}")
                # Propagate the error so the UI can notify the user
                raise e

        # 4. Consolidate chunk-level outputs into a single master report
        logger.info("Consolidating chunk reports into master authenticity report...")
        return self._consolidate_reports(chunk_reports)

    def _consolidate_reports(self, reports: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Aggregates multiple chunk-level report outputs into one unified JSON report.
        Uses a consolidation prompt call to Gemini for professional synthesis.
        """
        if not reports:
            raise ValueError("No analysis reports available to consolidate.")
            
        # If only one chunk ended up being analyzed, return it directly
        if len(reports) == 1:
            return reports[0]

        # Compile summaries and indicators from all chunks into a structured summary prompt
        consolidation_payload = []
        for idx, r in enumerate(reports):
            summary_block = (
                f"--- Chunk {idx + 1} Analysis ---\n"
                f"Verdict: {r.get('verdict', 'Inconclusive')}\n"
                f"Confidence: {r.get('confidence', 0.0)}\n"
                f"Risk Level: {r.get('risk_level', 'Medium')}\n"
                f"AI Indicators: {', '.join(r.get('ai_indicators', []))}\n"
                f"Human Indicators: {', '.join(r.get('human_indicators', []))}\n"
                f"Reasoning: {r.get('reasoning', '')}\n"
            )
            consolidation_payload.append(summary_block)

        compiled_summaries = "\n".join(consolidation_payload)

        # Build consolidation prompt
        consolidation_prompt = (
            "You are TruthLens AI. You are a senior digital forensics inspector. Your task is to review and "
            "consolidate the following individual chunk-level authenticity reports of a single long document "
            "into one unified, master report.\n\n"
            "[INPUT CHUNK REPORTS]\n"
            f"{compiled_summaries}\n\n"
            "[CONSOLIDATION INSTRUCTIONS]\n"
            "1. Determine a single unified 'verdict' and 'risk_level' reflecting the entire document.\n"
            "   - If the majority of chunks agree on a verdict (e.g., 3 chunks are Likely Human-Created), assign that dominant verdict. Assign 'Likely AI-Assisted' ONLY when there is a strong, balanced presence of both human-authored and AI-generated sections across the document.\n"
            "2. Average the confidence scores or adjust based on consistency (mixed signals across chunks should lower confidence).\n"
            "3. Deduplicate AI and human indicators, compiling them into clean, concise master lists.\n"
            "4. Write a unified summary and a comprehensive 'reasoning' section that synthesizes findings across all chunks.\n"
            "5. Ensure the response strictly matches the required structured JSON schema.\n"
            "6. Never state 100% certainty or use absolute accusatory language."
        )

        try:
            master_report = self.gemini_service.analyze_content(consolidation_prompt, "text")
            return master_report
        except Exception as e:
            logger.error(f"Failed during Gemini consolidation call: {e}. Falling back to programmatic merge.")
            return self._fallback_programmatic_merge(reports)

    def _fallback_programmatic_merge(self, reports: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Programmatic merge fallback if the LLM consolidation call fails.
        Handles mixed human/AI signals gracefully using weighted majority voting.
        """
        logger.info("Executing programmatic merge fallback.")
        
        total_confidence = 0.0
        ai_indicators_set = set()
        human_indicators_set = set()
        recommendations_set = set()
        verdicts = []
        risks = []
        reasonings = []

        for r in reports:
            total_confidence += r.get("confidence", 0.5)
            ai_indicators_set.update(r.get("ai_indicators", []))
            human_indicators_set.update(r.get("human_indicators", []))
            recommendations_set.update(r.get("recommendations", []))
            verdicts.append(r.get("verdict", "Inconclusive"))
            risks.append(r.get("risk_level", "Medium"))
            reasonings.append(r.get("reasoning", ""))

        avg_confidence = total_confidence / len(reports)
        
        # Majority count voting
        human_count = verdicts.count("Likely Human-Created")
        ai_count = verdicts.count("Likely AI-Generated")
        total_verdicts = len(verdicts)

        if human_count / total_verdicts >= 0.6:
            final_verdict = "Likely Human-Created"
            final_risk = "Low" if avg_confidence >= 0.65 else "Medium"
        elif ai_count / total_verdicts >= 0.6:
            final_verdict = "Likely AI-Generated"
            final_risk = "High" if avg_confidence >= 0.70 else "Medium"
        elif human_count > 0 and ai_count > 0:
            final_verdict = "Likely AI-Assisted"
            final_risk = "Medium"
            avg_confidence = min(avg_confidence, 0.68)
        elif verdicts:
            final_verdict = max(set(verdicts), key=verdicts.count)
            final_risk = max(set(risks), key=risks.count)
        else:
            final_verdict = "Inconclusive"
            final_risk = "Medium"
        
        return {
            "verdict": final_verdict,
            "confidence": round(avg_confidence, 2),
            "risk_level": final_risk,
            "summary": f"Merged master report aggregated programmatically from {len(reports)} document chunks.",
            "ai_indicators": list(ai_indicators_set)[:8],
            "human_indicators": list(human_indicators_set)[:8],
            "limitations": "Report assembled using fallback programmatic merger.",
            "recommendations": list(recommendations_set)[:5],
            "reasoning": " ".join(reasonings)[:800] + "..."
        }

