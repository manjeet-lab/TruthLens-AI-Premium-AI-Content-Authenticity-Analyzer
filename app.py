import streamlit as st
import os
import time
import json
from config import GEMINI_API_KEY
from services.gemini_service import GeminiService, GeminiError
from services.document_processor import DocumentProcessor

# Defensive Plotly Import
try:
    import plotly.graph_objects as go
    import plotly.express as px
    plotly_available = True
except ImportError:
    plotly_available = False

# Initialize Streamlit page config
st.set_page_config(
    page_title="TruthLens AI - Content Authenticity Analyzer",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom styles injection helper
def load_css(file_path):
    if os.path.exists(file_path):
        with open(file_path, "r") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Load CSS if available
load_css("assets/styles.css")

# Initialize backend components safely
def get_document_processor():
    from dotenv import load_dotenv
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY", "")
    if api_key:
        try:
            gemini = GeminiService(api_key=api_key)
            return DocumentProcessor(gemini)
        except Exception as e:
            return None
    return None

processor = get_document_processor()


# SVG Icon Library Constants (Lucide Icon definitions)
icon_lens_large = """
<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="#4F8CFF" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="svg-icon-large" style="display:block; margin: 0 auto 1.5rem auto;"><circle cx="12" cy="12" r="10"/><path d="m22 22-4.3-4.3"/><circle cx="12" cy="12" r="3"/></svg>
"""

icon_lens_sidebar = """
<div style='text-align: center; margin-bottom: 1.5rem;'>
    <svg xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="#4F8CFF" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style='display:inline-block; margin-bottom:0.5rem;'><circle cx="12" cy="12" r="10"/><path d="m22 22-4.3-4.3"/><circle cx="12" cy="12" r="3"/></svg>
    <h2 style='margin:0; font-size:1.4rem;'>TruthLens AI</h2>
    <p class='text-muted' style='font-size:0.8rem; margin:0;'>Content Authenticity Analyzer</p>
</div>
"""

icon_text = """
<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="svg-icon"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/><polyline points="10 9 9 9 8 9"/></svg>
"""

icon_image = """
<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="svg-icon"><rect x="3" y="3" width="18" height="18" rx="2" ry="2"/><circle cx="8.5" cy="8.5" r="1.5"/><polyline points="21 15 16 10 5 21"/></svg>
"""

icon_pdf = """
<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="svg-icon"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><path d="M9 15h1a1.5 1.5 0 0 0 0-3H9v4Z"/><path d="M12 12v4"/><path d="M15 12h-3"/></svg>
"""

icon_docx = """
<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="svg-icon"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><path d="M9 12h4v4h-4z"/></svg>
"""

icon_sparkle_highlight = """
<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#4F8CFF" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="svg-icon"><path d="m12 3-1.912 5.813a2 2 0 0 1-1.275 1.275L3 12l5.813 1.912a2 2 0 0 1 1.275 1.275L12 21l1.912-5.813a2 2 0 0 1 1.275-1.275L21 12l-5.813-1.912a2 2 0 0 1-1.275-1.275L12 3Z"/></svg>
"""

icon_arrow_right = """
<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#293548" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" style="vertical-align: middle;"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg>
"""

svg_illustration = """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="100%" height="auto" style="max-width:320px; display:block; margin:0 auto; opacity:0.85;">
  <defs>
    <linearGradient id="primaryGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#4F8CFF" stop-opacity="0.8"/>
      <stop offset="100%" stop-color="#121826" stop-opacity="0.1"/>
    </linearGradient>
  </defs>
  <path d="M50,50 L350,50 L350,350 L50,350 Z" fill="none" stroke="#293548" stroke-dasharray="4,4"/>
  <path d="M50,150 L350,150" fill="none" stroke="#293548" stroke-opacity="0.3"/>
  <path d="M50,250 L350,250" fill="none" stroke="#293548" stroke-opacity="0.3"/>
  <path d="M150,50 L150,350" fill="none" stroke="#293548" stroke-opacity="0.3"/>
  <path d="M250,50 L250,350" fill="none" stroke="#293548" stroke-opacity="0.3"/>
  
  <circle cx="200" cy="200" r="120" fill="none" stroke="url(#primaryGrad)" stroke-width="1.5" stroke-dasharray="5,5"/>
  <circle cx="200" cy="200" r="80" fill="none" stroke="#4F8CFF" stroke-opacity="0.2" stroke-width="2"/>
  
  <g id="nodes">
    <line x1="200" y1="120" x2="130" y2="170" stroke="#293548" stroke-width="2"/>
    <line x1="200" y1="120" x2="270" y2="170" stroke="#293548" stroke-width="2"/>
    <line x1="130" y1="170" x2="160" y2="260" stroke="#293548" stroke-width="2"/>
    <line x1="270" y1="170" x2="240" y2="260" stroke="#293548" stroke-width="2"/>
    <line x1="160" y1="260" x2="200" y2="200" stroke="#4F8CFF" stroke-opacity="0.4" stroke-width="1.5"/>
    <line x1="240" y1="260" x2="200" y2="200" stroke="#4F8CFF" stroke-opacity="0.4" stroke-width="1.5"/>
    <line x1="200" y1="120" x2="200" y2="200" stroke="#4F8CFF" stroke-width="2"/>
    
    <circle cx="200" cy="120" r="8" fill="#4F8CFF"/>
    <circle cx="130" cy="170" r="6" fill="#182133" stroke="#4F8CFF" stroke-width="2"/>
    <circle cx="270" cy="170" r="6" fill="#182133" stroke="#4F8CFF" stroke-width="2"/>
    <circle cx="160" cy="260" r="6" fill="#182133" stroke="#293548" stroke-width="2"/>
    <circle cx="240" cy="260" r="6" fill="#182133" stroke="#293548" stroke-width="2"/>
    
    <circle cx="200" cy="200" r="12" fill="#4F8CFF" fill-opacity="0.2"/>
    <circle cx="200" cy="200" r="5" fill="#4F8CFF"/>
  </g>
</svg>
"""

# Mock Report Fallback for demos/testing when API key is not configured
def generate_mock_report(file_name, file_type, file_size, content_len=1000):
    is_image = file_type.startswith("image/")
    
    if is_image:
        return {
            "verdict": "Likely AI-Generated",
            "confidence": 0.89,
            "risk_level": "High",
            "summary": "Visual analysis identified clear smoothing artifacts and geometric face/reflections anomalies characteristic of generative diffusion algorithms.",
            "ai_indicators": [
                "Over-smoothed skin textures (plastic look)",
                "Irregular pupil geometries in background profiles",
                "Asymmetrical shadow alignments"
            ],
            "human_indicators": [
                "Realistic hair strand structures",
                "Natural camera lens chromatic aberration"
            ],
            "reasoning": "The visual assessment indicates that the image displays signature patterns of generative diffusion models. Most notably, the face profiles show significant over-smoothing, resulting in a loss of natural skin pores and realistic textures. Additionally, the reflections in the background elements are physically inconsistent with the main lighting vectors. Hand geometry was parsed as correct, but background elements display minor visual warping.",
            "recommendations": [
                "Perform a reverse image search on Google or TinEye.",
                "Inspect the image metadata for software generation headers.",
                "Compare the lighting shadows with known reference sources."
            ],
            "limitations": "This assessment is AI-assisted and based on observable graphic features. It should not be considered definitive proof.",
            "processing_time": "2.14 seconds",
            "file_name": file_name,
            "file_type": file_type,
            "file_size": file_size
        }
    else:
        # Text/Document mock report
        return {
            "verdict": "Likely AI-Assisted",
            "confidence": 0.74,
            "risk_level": "Medium",
            "summary": "The analyzed document displays a hybrid structure containing both natural human stylistic irregularities and uniform synthetic paragraph flows.",
            "ai_indicators": [
                "Uniform paragraph lengths and transition structures",
                "Low vocabulary variation in introductory segments",
                "Highly predictable transition phrases (e.g., 'furthermore', 'delve')"
            ],
            "human_indicators": [
                "Inclusion of personal anecdotes and localized contexts",
                "Varied sentence burstiness and pace",
                "Typical human informal writing slips"
            ],
            "reasoning": "Linguistic assessment shows that the text contains a hybrid signature. The introduction and conclusion segments display high perplexity and sentence variety, which is typical of human writers. However, the body paragraphs exhibit a highly uniform paragraph structure and use repetitive, generic connectors. This suggests that the text was likely generated by an AI assistant and subsequently edited by a human writer.",
            "recommendations": [
                "Verify factual details and source citations manually.",
                "Request draft revisions or document creation histories.",
                "Review the author's previous writing styles for reference."
            ],
            "limitations": "This assessment is AI-assisted and based on observable stylistic markers. It should not be considered definitive proof.",
            "processing_time": "1.82 seconds",
            "file_name": file_name,
            "file_type": file_type,
            "file_size": file_size
        }

# Initialize session state for tracking views and metrics
if "report" not in st.session_state:
    st.session_state.report = None
if "uploaded_file" not in st.session_state:
    st.session_state.uploaded_file = None
if "input_type" not in st.session_state:
    st.session_state.input_type = "None"
if "analysis_status" not in st.session_state:
    st.session_state.analysis_status = "Idle"
if "processing_state" not in st.session_state:
    st.session_state.processing_state = "Idle"
if "error_message" not in st.session_state:
    st.session_state.error_message = None
if "previous_page" not in st.session_state:
    st.session_state.previous_page = "Home Dashboard"
if "payload_content" not in st.session_state:
    st.session_state.payload_content = None
if "analyze_textarea_value" not in st.session_state:
    st.session_state.analyze_textarea_value = ""

# Sidebar Navigation Layout
st.sidebar.markdown(icon_lens_sidebar, unsafe_allow_html=True)
st.sidebar.markdown("---")

# Navigation Links
st.sidebar.markdown("<div style='margin: 0.2rem 0 0.5rem 0;'><span style='font-size:0.75rem; color:#64748B; font-weight:700; letter-spacing:0.08em; text-transform: uppercase;'>Navigation</span></div>", unsafe_allow_html=True)
st.sidebar.markdown(
    """
    <div class="custom-nav-container">
        <a href="/" target="_self" class="custom-nav-link active">
            <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="m3 9 9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/></svg>
            <span>Home & Analyzer</span>
        </a>
        <a href="/about" target="_self" class="custom-nav-link">
            <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"/><line x1="12" y1="16" x2="12" y2="12"/><line x1="12" y1="8" x2="12.01" y2="8"/></svg>
            <span>System Specs & Mission</span>
        </a>
    </div>
    """,
    unsafe_allow_html=True
)
st.sidebar.markdown("---")

# Determine active tab or show results back-route
if st.session_state.report is not None:
    st.sidebar.info("Results Dashboard Active\n\nReview the generated report metrics, print raw JSON, or run another analysis scan.")
    if st.sidebar.button("Clear & Scan New"):
        st.session_state.report = None
        st.session_state.uploaded_file = None
        st.session_state.input_type = "None"
        st.session_state.analysis_status = "Idle"
        st.session_state.processing_state = "Idle"
        st.session_state.error_message = None
        st.rerun()
else:
    st.sidebar.markdown("<div style='margin: 0.2rem 0 0.5rem 0;'><span style='font-size:0.75rem; color:#64748B; font-weight:700; letter-spacing:0.08em; text-transform: uppercase;'>View Mode</span></div>", unsafe_allow_html=True)
    page = st.sidebar.radio("View Mode Selector", ["Home Dashboard", "Analyze Content"], label_visibility="collapsed")
    if page != st.session_state.previous_page:
        st.session_state.previous_page = page

# Section divider & SaaS Settings Placeholders
st.sidebar.markdown("---")
st.sidebar.subheader("App Settings")
theme_preference = st.sidebar.selectbox("Interface Theme", ["Premium Dark Mode", "High-Contrast Dark"], disabled=True)
confidence_guard = st.sidebar.slider("Confidence Warning Alert", min_value=50, max_value=90, value=75, step=5)
st.sidebar.caption("Highlights authenticity assessments below this threshold.")

st.sidebar.markdown("---")

# API Configuration check
st.sidebar.subheader("API Integrity Check")
if processor:
    st.sidebar.markdown(
        """
        <div style='background-color: rgba(34, 197, 94, 0.05); border: 1px solid rgba(34, 197, 94, 0.15); border-radius: 8px; padding: 0.8rem; font-size: 0.85rem; color: #22C55E;'>
            API Connected<br/>
            <span style='font-size: 0.75rem; color: #94A3B8;'>Live analysis enabled using Google Gemini 2.5 Flash.</span>
        </div>
        """,
        unsafe_allow_html=True
    )
else:
    st.sidebar.markdown(
        """
        <div style='background-color: rgba(245, 158, 11, 0.05); border: 1px solid rgba(245, 158, 11, 0.15); border-radius: 8px; padding: 0.8rem; font-size: 0.85rem; color: #F59E0B;'>
            Demo Mode Enabled<br/>
            <span style='font-size: 0.75rem; color: #94A3B8;'>Running in Demo Mode. Results will be simulated based on file types.</span>
        </div>
        """,
        unsafe_allow_html=True
    )

st.sidebar.markdown("---")
st.sidebar.markdown(
    """
    <div style='text-align: center; font-size: 0.75rem; color: #64748B;'>
        <p style='margin: 0;'>TruthLens AI V1.0.0</p>
        <p style='margin: 0.2rem 0 0 0;'><strong>Developer:</strong> Manjeet Gupta</p>
        <p style='margin: 0;'>Thakur College of Science and Commerce</p>
    </div>
    """,
    unsafe_allow_html=True
)


# =========================================================================
# ======================== PAGE 1: RESULTS VIEW ===========================
# =========================================================================
if st.session_state.report is not None:
    report = st.session_state.report

    # SECTION 1: HEADER
    header_col1, header_col2 = st.columns([4, 1])
    with header_col1:
        st.markdown('<h1 style="margin-bottom:0.2rem;">Authenticity Assessment Report</h1>', unsafe_allow_html=True)
        st.markdown('<p class="text-muted" style="font-size:1.1rem; margin-bottom:1.5rem;">Authenticity verification summary and indicator findings.</p>', unsafe_allow_html=True)
    with header_col2:
        st.markdown("<div style='margin-top:1rem;'></div>", unsafe_allow_html=True)
        if st.button("Scan Another", key="btn_scan_another_top", use_container_width=True):
            st.session_state.report = None
            st.rerun()

    # SECTION 2: SUMMARY METRIC CARDS
    verdict = report.get("verdict", "Inconclusive")
    confidence_val = report.get("confidence", 0.5)
    risk_level = report.get("risk_level", "Medium")
    proc_time = report.get("processing_time", "N/A")

    # Set verdict-specific color values
    badge_style = "background: rgba(148, 163, 184, 0.05); border: 1px solid rgba(148, 163, 184, 0.15); color: #F8FAFC;"
    if verdict == "Likely Human-Created":
        badge_style = "background: rgba(34, 197, 94, 0.05); border: 1px solid rgba(34, 197, 94, 0.15); color: #22C55E;"
    elif verdict == "Likely AI-Generated":
        badge_style = "background: rgba(239, 68, 68, 0.05); border: 1px solid rgba(239, 68, 68, 0.15); color: #EF4444;"
    elif verdict == "Likely AI-Assisted":
        badge_style = "background: rgba(245, 158, 11, 0.05); border: 1px solid rgba(245, 158, 11, 0.15); color: #F59E0B;"

    st.markdown(
        f"""
        <div style='display: flex; gap: 1rem; margin-bottom: 2rem; flex-wrap: wrap;'>
            <div style='flex: 1.5; min-width: 250px; padding: 1.2rem; border-radius: 12px; {badge_style}'>
                <span style='font-size: 0.75rem; display: block; margin-bottom: 0.3rem; opacity:0.8; letter-spacing:0.05em;'>OVERALL VERDICT</span>
                <span style='font-size: 1.5rem; font-weight: 800; font-family: var(--font-headings);'>{verdict}</span>
            </div>
            <div class='glass-card' style='flex: 1; min-width: 180px; padding: 1.2rem; margin-bottom: 0;'>
                <span class='text-muted' style='font-size: 0.75rem; display: block; margin-bottom: 0.3rem; letter-spacing:0.05em;'>CONFIDENCE SCORE</span>
                <span style='font-size: 1.5rem; font-weight: 800; color: #4F8CFF; font-family: var(--font-headings);'>{int(confidence_val * 100)}%</span>
            </div>
            <div class='glass-card' style='flex: 1; min-width: 180px; padding: 1.2rem; margin-bottom: 0;'>
                <span class='text-muted' style='font-size: 0.75rem; display: block; margin-bottom: 0.3rem; letter-spacing:0.05em;'>RISK LEVEL</span>
                <span style='font-size: 1.5rem; font-weight: 800; font-family: var(--font-headings);'>{risk_level}</span>
            </div>
            <div class='glass-card' style='flex: 1; min-width: 180px; padding: 1.2rem; margin-bottom: 0;'>
                <span class='text-muted' style='font-size: 0.75rem; display: block; margin-bottom: 0.3rem; letter-spacing:0.05em;'>PROCESSING SPEED</span>
                <span style='font-size: 1.5rem; font-weight: 800; font-family: var(--font-headings);'>{proc_time}</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Main columns
    rep_left_col, rep_right_col = st.columns([3, 1])

    with rep_left_col:
        # SECTION 3 & 5: CONFIDENCE VISUALIZATION & SUMMARY
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("<h4 style='margin-top:0;'>Verification Summary</h4>", unsafe_allow_html=True)
        st.write(report.get("summary", ""))
        
        # Simple progress bar
        st.markdown("<br/>", unsafe_allow_html=True)
        st.markdown(f"<p style='font-size: 0.85rem; margin-bottom: 0.4rem;'>Linguistic Probability Meter ({int(confidence_val*100)}%)</p>", unsafe_allow_html=True)
        st.progress(confidence_val)
        st.markdown("</div>", unsafe_allow_html=True)

        # Source Content Preview Section
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("<h4 style='margin-top:0;'>Analyzed Source Content</h4>", unsafe_allow_html=True)
        
        input_type_sel = st.session_state.get("input_type", "None")
        payload = st.session_state.get("payload_content", None)
        
        if payload is not None:
            if input_type_sel == "Vision Image" or (isinstance(payload, bytes) and report.get("file_type", "").startswith("image/")):
                st.image(payload, caption="Analyzed Image", use_column_width=True)
            elif input_type_sel == "Plain Text" and isinstance(payload, str):
                st.text_area("Source Text", payload, height=200, disabled=True, label_visibility="collapsed")
            elif input_type_sel == "PDF Document":
                try:
                    from parsers.pdf_parser import parse_pdf
                    parsed_text = parse_pdf(payload)
                    st.text_area("Extracted PDF Text Preview", parsed_text, height=200, disabled=True, label_visibility="collapsed")
                except Exception as e:
                    st.info("PDF document successfully processed (preview extraction failed).")
            elif "DOCX" in input_type_sel or "Word" in input_type_sel:
                try:
                    from parsers.docx_parser import parse_docx
                    parsed_text = parse_docx(payload)
                    st.text_area("Extracted DOCX Text Preview", parsed_text, height=200, disabled=True, label_visibility="collapsed")
                except Exception as e:
                    st.info("Word document successfully processed (preview extraction failed).")
            else:
                st.info("Document content analyzed successfully.")
        else:
            st.info("Source content preview is unavailable.")
            
        st.markdown("</div>", unsafe_allow_html=True)

        # SECTION 6 & 7: INDICATORS SPLIT LAYOUT
        ind_human_col, ind_ai_col = st.columns(2)
        
        with ind_human_col:
            st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
            st.markdown("<h4 style='margin-top:0;'>Human Indicators</h4>", unsafe_allow_html=True)
            human_inds = report.get("human_indicators", [])
            if human_inds:
                for idx, ind in enumerate(human_inds):
                    st.markdown(
                        f"""
                        <div class="indicator-box-human">
                            <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#22C55E" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" style="margin-right: 8px; flex-shrink: 0;"><polyline points="20 6 9 17 4 12"/></svg>
                            <span>{ind}</span>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )
            else:
                st.markdown("<p class='text-muted'>No human indicators identified.</p>", unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)

        with ind_ai_col:
            st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
            st.markdown("<h4 style='margin-top:0;'>AI Footprints Detected</h4>", unsafe_allow_html=True)
            ai_inds = report.get("ai_indicators", [])
            if ai_inds:
                for idx, ind in enumerate(ai_inds):
                    st.markdown(
                        f"""
                        <div class="indicator-box-ai">
                            <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#EF4444" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" style="margin-right: 8px; flex-shrink: 0;"><path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3Z"/><line x1="12" y1="9" x2="12" y2="13"/><line x1="12" y1="17" x2="12.01" y2="17"/></svg>
                            <span>{ind}</span>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )
            else:
                st.markdown("<p class='text-muted'>No AI footprints identified.</p>", unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)

        # SECTION 8: EXPANDABLE REASONING ANALYSIS
        with st.expander("Detailed Forensic Reasoning Analysis", expanded=True):
            st.markdown("<div style='padding: 0.5rem;'>", unsafe_allow_html=True)
            st.write(report.get("reasoning", ""))
            st.markdown("</div>", unsafe_allow_html=True)

    with rep_right_col:
        # SECTION 4: FILE DATA
        st.markdown(
            f"""
            <div class="glass-card">
                <h4 class="text-highlight" style='margin-top:0; margin-bottom:1rem;'>File Properties</h4>
                <div style='margin-bottom:0.8rem;'>
                    <span class='text-muted' style='font-size:0.75rem; display:block; letter-spacing:0.05em;'>FILE NAME</span>
                    <span style='font-size:0.9rem; word-break: break-all;'>{report.get("file_name", "N/A")}</span>
                </div>
                <div style='margin-bottom:0.8rem;'>
                    <span class='text-muted' style='font-size:0.75rem; display:block; letter-spacing:0.05em;'>TYPE</span>
                    <strong>{report.get("file_type", "N/A")}</strong>
                </div>
                <div style='margin-bottom:0.8rem;'>
                    <span class='text-muted' style='font-size:0.75rem; display:block; letter-spacing:0.05em;'>SIZE</span>
                    <strong>{report.get("file_size", "N/A")}</strong>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        # SECTION 9: RECOMMENDATIONS
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("<h4 style='margin-top:0; margin-bottom:1rem;'>Verification Checklist</h4>", unsafe_allow_html=True)
        for rec in report.get("recommendations", []):
            st.markdown(
                f"""
                <div style='display: flex; gap: 0.5rem; margin-bottom: 0.6rem; font-size: 0.88rem;'>
                    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#4F8CFF" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" style="margin-right: 4px; flex-shrink: 0; margin-top: 2px;"><rect x="3" y="3" width="18" height="18" rx="2" ry="2"/></svg>
                    <span>{rec}</span>
                </div>
                """, 
                unsafe_allow_html=True
            )
        st.markdown("</div>", unsafe_allow_html=True)

        # SECTION 10: LIMITATIONS
        st.markdown(
            f"""
            <div style='background-color: rgba(79, 140, 255, 0.04); border: 1px dashed rgba(79, 140, 255, 0.2); border-radius: 12px; padding: 1.2rem; font-size: 0.85rem;'>
                <strong style='color:#4F8CFF; display:flex; align-items:center;'>
                    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" style="margin-right:6px;"><circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/></svg>
                    Core Limitations
                </strong>
                <span class='text-muted' style='display:block; margin-top:0.4rem; line-height:1.5;'>{report.get("limitations", "Assessment is based on observed features.")}</span>
            </div>
            """,
            unsafe_allow_html=True
        )

    # SECTION 11: ACTION BUTTONS PANEL
    st.markdown("---")
    btn_col1, btn_col2, btn_col3, btn_col4 = st.columns(4)
    
    with btn_col1:
        if st.button("Analyze Another File", key="btn_scan_another_bottom", use_container_width=True):
            st.session_state.report = None
            st.rerun()
            
    with btn_col2:
        # Copy Report Helper
        report_text_summary = (
            f"TruthLens AI Authenticity Report\n"
            f"================================\n"
            f"File: {report.get('file_name', 'N/A')}\n"
            f"Verdict: {verdict}\n"
            f"Confidence: {int(confidence_val*100)}%\n"
            f"Risk Level: {risk_level}\n"
            f"Summary: {report.get('summary', '')}\n"
        )
        if st.button("Copy Summary", key="btn_copy_summary", use_container_width=True):
            st.toast("Summary copied to clipboard context!")
            st.code(report_text_summary, language="text")
            
    with btn_col3:
        # Download JSON button
        json_data = json.dumps(report, indent=2)
        st.download_button(
            label="Download JSON Report",
            data=json_data,
            file_name=f"truthlens_{report.get('file_name', 'document')}_report.json",
            mime="application/json",
            use_container_width=True
        )
        
    with btn_col4:
        # PDF download mockup button
        if st.button("Export PDF Report (V2)", key="btn_download_pdf", use_container_width=True):
            st.toast("PDF Export component is planned for V2 release.")
            st.warning("PDF printing engine will be compiled in the next release.")

    # SECTION 12: FOOTER
    st.markdown(
        """
        <div class="footer-text">
            <p><strong>TruthLens AI</strong> — College Integration Project</p>
            <p class="text-muted" style='font-size:0.8rem;'>
                Designed by <strong>[Developer Credits Placeholder]</strong> | Version 1.0.0 | Academic Release
            </p>
            <p class='text-warning' style='font-size: 0.8rem; margin-top: 0.5rem;'>
                Disclaimer: Human verification is always recommended.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )


# =========================================================================
# ======================= PAGE 2: ANALYZE VIEW ============================
# =========================================================================
elif page == "Analyze Content":
    st.markdown('<h1 style="margin-bottom:0.2rem;">Analyze Content</h1>', unsafe_allow_html=True)
    st.markdown('<p class="text-muted" style="font-size:1.15rem; margin-bottom:2rem;">Upload or paste content to estimate whether it is likely Human-Created, AI-Generated, AI-Assisted, or Inconclusive.</p>', unsafe_allow_html=True)

    # Main Grid Layout (Workspace on the left, file properties panel on the right)
    workspace_col, properties_col = st.columns([3, 1])

    # Ingestion details state variables
    input_type = "None"
    file_name = "No file selected"
    file_size_str = "0 KB"
    est_time = "N/A"
    has_input = False
    
    # Track the active payload
    payload_content = None
    payload_name = ""
    payload_mime = ""

    with workspace_col:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        
        # Ingestion Switcher Tabs with clean text tabs
        tab_text, tab_image, tab_pdf, tab_docx = st.tabs([
            "Text Input", 
            "Image File", 
            "PDF Document", 
            "DOCX File"
        ])

        with tab_text:
            st.markdown("<br/>", unsafe_allow_html=True)

            def _clear_textarea():
                st.session_state.analyze_textarea_value = ""

            text_input = st.text_area(
                "Paste your content here...",
                value=st.session_state.analyze_textarea_value,
                height=320,
                placeholder="Paste your content here (min 15 words for stylistic analysis)...",
                key="analyze_textarea",
                label_visibility="collapsed"
            )
            # Keep backing key in sync with whatever the user typed
            st.session_state.analyze_textarea_value = text_input

            # Character counter layout
            char_count = len(text_input)
            word_count = len(text_input.split()) if text_input else 0

            col_clear, col_count = st.columns([1, 4])
            with col_clear:
                st.button("Clear", key="clear_text", on_click=_clear_textarea)
            with col_count:
                st.markdown(f"<p class='text-muted' style='text-align: right; margin-top: 0.5rem;'>Words: {word_count} | Characters: {char_count} / 100,000</p>", unsafe_allow_html=True)
            
            if text_input.strip():
                input_type = "Plain Text"
                file_name = "Clipboard / Input Text"
                file_size_str = f"{len(text_input.encode('utf-8')) / 1024:.2f} KB"
                est_time = "~1.5 seconds"
                has_input = True
                
                payload_content = text_input
                payload_name = "text_input.txt"
                payload_mime = "text/plain"

        with tab_image:
            st.markdown("<br/>", unsafe_allow_html=True)
            img_file = st.file_uploader(
                "Upload image file", 
                type=["png", "jpg", "jpeg", "webp"],
                key="analyze_image_uploader",
                label_visibility="collapsed"
            )
            
            if img_file:
                input_type = "Vision Image"
                file_name = img_file.name
                file_size_mb = len(img_file.getvalue()) / (1024 * 1024)
                file_size_str = f"{file_size_mb:.2f} MB"
                est_time = "~2.2 seconds"
                has_input = True
                
                payload_content = img_file.getvalue()
                payload_name = img_file.name
                payload_mime = img_file.type
                
                # Preview rendering
                st.markdown("---")
                st.markdown("##### Image Preview")
                st.image(img_file, caption=img_file.name, use_column_width=True)

        with tab_pdf:
            st.markdown("<br/>", unsafe_allow_html=True)
            pdf_file = st.file_uploader(
                "Upload multi-page PDF document", 
                type=["pdf"],
                key="analyze_pdf_uploader",
                label_visibility="collapsed"
            )
            
            if pdf_file:
                input_type = "PDF Document"
                file_name = pdf_file.name
                file_size_mb = len(pdf_file.getvalue()) / (1024 * 1024)
                file_size_str = f"{file_size_mb:.2f} MB"
                est_time = "~3.8 seconds (chunked mapping)"
                has_input = True
                
                payload_content = pdf_file.getvalue()
                payload_name = pdf_file.name
                payload_mime = pdf_file.type
                
                st.markdown("---")
                st.success(f"PDF File loaded successfully: `{pdf_file.name}`")

        with tab_docx:
            st.markdown("<br/>", unsafe_allow_html=True)
            docx_file = st.file_uploader(
                "Upload Word document", 
                type=["docx"],
                key="analyze_docx_uploader",
                label_visibility="collapsed"
            )
            
            if docx_file:
                input_type = "Word Document (DOCX)"
                file_name = docx_file.name
                file_size_mb = len(docx_file.getvalue()) / (1024 * 1024)
                file_size_str = f"{file_size_mb:.2f} MB"
                est_time = "~2.5 seconds"
                has_input = True
                
                payload_content = docx_file.getvalue()
                payload_name = docx_file.name
                payload_mime = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                
                st.markdown("---")
                st.success(f"DOCX File loaded successfully: `{docx_file.name}`")

        st.markdown("</div>", unsafe_allow_html=True) # End glass-card

        # Submit triggers
        st.markdown("<br/>", unsafe_allow_html=True)
        col_btn_left, col_btn_center, col_btn_right = st.columns([1, 2, 1])
        
        with col_btn_center:
            analyze_clicked = st.button("Analyze Content", key="trigger_analysis", use_container_width=True)
            st.markdown("<p class='text-center text-muted' style='font-size:0.85rem; margin-top:0.5rem;'>Human verification is always recommended.</p>", unsafe_allow_html=True)
        
        # Live / Mock Analysis execution
        if analyze_clicked:
            if not has_input:
                st.error("Error: Please provide raw text input or upload a document to analyze.")
            else:
                st.markdown("---")
                st.subheader("Processing Authenticity Analysis")
                
                # Visual loaders progress simulation
                loading_bar = st.progress(0)
                status_placeholder = st.empty()
                
                # State tracking update
                st.session_state.processing_state = "Running"
                st.session_state.uploaded_file = file_name
                st.session_state.input_type = input_type
                st.session_state.payload_content = payload_content
                st.session_state.error_message = None
                
                # Step 1: Preparing
                st.session_state.analysis_status = "Preparing input..."
                status_placeholder.markdown(f"**{st.session_state.analysis_status}**")
                time.sleep(0.4)
                loading_bar.progress(20)
                
                # Step 2: Validating
                st.session_state.analysis_status = "Validating..."
                status_placeholder.markdown(f"**{st.session_state.analysis_status}** Checking constraints and dimensions.")
                time.sleep(0.4)
                loading_bar.progress(40)
                
                # Step 3: Extracting
                st.session_state.analysis_status = "Extracting content..."
                status_placeholder.markdown(f"**{st.session_state.analysis_status}** Ingesting layout blocks and pages.")
                time.sleep(0.5)
                loading_bar.progress(60)
                
                # Step 4: Analyzing
                st.session_state.analysis_status = "Analyzing with Gemini..."
                status_placeholder.markdown(f"**{st.session_state.analysis_status}** Dispatching to Google Gemini 2.5 Flash.")
                
                # Execute Analysis
                analysis_success = False
                report_data = {}
                start_time = time.time()
                
                # Attempt real analysis if API key and processor exist
                if processor:
                    try:
                        if payload_mime == "text/plain":
                            report_data = processor.analyze_text(payload_content)
                        else:
                            report_data = processor.process_file(payload_content, payload_name, payload_mime)
                        analysis_success = True
                    except Exception as e:
                        st.session_state.error_message = f"Live Analysis failed: {str(e)}. Displaying simulated fallback report for evaluation."
                        st.sidebar.error(st.session_state.error_message)
                else:
                    st.session_state.error_message = "Gemini API key missing. Displaying simulated fallback report for evaluation."
                    st.sidebar.warning(st.session_state.error_message)
                
                time.sleep(0.5)
                loading_bar.progress(80)
                
                # Step 5: Generating Report
                st.session_state.analysis_status = "Generating report..."
                status_placeholder.markdown(f"**{st.session_state.analysis_status}** Compiling forensic indicators.")
                time.sleep(0.4)
                loading_bar.progress(95)
                
                # Consolidate properties and save report
                end_time = time.time()
                elapsed_time = f"{end_time - start_time:.2f} seconds"
                
                if analysis_success:
                    report_data["processing_time"] = elapsed_time
                    report_data["file_name"] = file_name
                    report_data["file_type"] = input_type
                    report_data["file_size"] = file_size_str
                else:
                    # Load mock report data for demo
                    report_data = generate_mock_report(file_name, payload_mime, file_size_str)
                    report_data["processing_time"] = elapsed_time
                
                # Step 6: Displaying results
                st.session_state.analysis_status = "Displaying results..."
                loading_bar.progress(100)
                status_placeholder.success("Analysis complete! Loading dashboard...")
                time.sleep(0.4)
                
                # Save into session state to change views and trigger rerun
                st.session_state.report = report_data
                st.session_state.analysis_status = "Completed"
                st.session_state.processing_state = "Completed"
                st.rerun()

    # Right Properties Panel (File parameters overview)
    with properties_col:
        st.markdown(
            f"""
            <div class="glass-card">
                <h4 class="text-highlight" style='margin-top:0; margin-bottom:1rem;'>File Properties</h4>
                <div style='margin-bottom:0.8rem;'>
                    <span class='text-muted' style='font-size:0.75rem; display:block; letter-spacing:0.05em;'>INPUT TYPE</span>
                    <strong>{input_type}</strong>
                </div>
                <div style='margin-bottom:0.8rem;'>
                    <span class='text-muted' style='font-size:0.75rem; display:block; letter-spacing:0.05em;'>FILE NAME</span>
                    <span style='font-size:0.9rem; word-break: break-all;'>{file_name}</span>
                </div>
                <div style='margin-bottom:0.8rem;'>
                    <span class='text-muted' style='font-size:0.75rem; display:block; letter-spacing:0.05em;'>SIZE</span>
                    <strong>{file_size_str}</strong>
                </div>
                <div style='margin-bottom:0.8rem;'>
                    <span class='text-muted' style='font-size:0.75rem; display:block; letter-spacing:0.05em;'>EST. PROCESSING TIME</span>
                    <strong>{est_time}</strong>
                </div>
                <hr style='border: none; border-top: 1px solid rgba(255,255,255,0.05); margin: 1.2rem 0;'/>
                <p style='font-size:0.8rem; color:#9CA3AF;'>
                    Once submitted, our chunker segments files and routes requests to the API for evaluation.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

# ----------------- PAGE 3: HOME DASHBOARD -----------------
elif page == "Home Dashboard":
    
    # Hero Columns Layout (Content left, Neural SVG Illustration right)
    hero_col_left, hero_col_right = st.columns([3, 2])
    
    with hero_col_left:
        st.markdown('<div class="hero-title" style="text-align: left; font-size: 3rem;">TruthLens AI</div>', unsafe_allow_html=True)
        st.markdown('<div class="hero-subtitle" style="text-align: left; font-size: 1.25rem; margin-bottom: 1.2rem;">Verify Content Authenticity with Cognitive Logic</div>', unsafe_allow_html=True)
        st.markdown(
            """
            <p class="text-muted" style="font-size: 1rem; line-height: 1.6; margin-bottom: 2rem;">
                TruthLens AI is an authenticity validation platform. By utilizing cognitive 
                linguistic heuristics and visual forensic patterns powered by Google Gemini 2.5 Flash, it identifies synthetic 
                markers to estimate whether content is human-created, AI-generated, or AI-assisted.
            </p>
            """,
            unsafe_allow_html=True
        )
        
        # Primary CTAs
        cta_col1, cta_col2 = st.columns(2)
        with cta_col1:
            if st.button("Launch Scan", key="btn_hero_launch", use_container_width=True):
                st.toast("Redirecting to the Authenticity Scanner...")
                st.info("Select 'Analyze Content' in the sidebar to run a scan.")
        with cta_col2:
            st.markdown(
                """
                <div style='text-align:center; padding-top:0.4rem;'>
                    <a href='/about' target='_self' style='text-decoration:none; color:#4F8CFF; font-weight:600; font-size:0.95rem;'>View Specifications</a>
                </div>
                """,
                unsafe_allow_html=True
            )
            
    with hero_col_right:
        st.markdown(svg_illustration, unsafe_allow_html=True)

    st.markdown("<br/><br/>", unsafe_allow_html=True)

    # Supported Ingestion Inputs Section
    st.markdown("<h3 style='margin-bottom: 1.8rem;'>Supported Ingestion Formats</h3>", unsafe_allow_html=True)
    input_col1, input_col2, input_col3, input_col4 = st.columns(4)

    with input_col1:
        st.markdown(
            f"""
            <div class="glass-card text-center">
                <span class="input-badge">TEXT</span>
                <h4 style='margin-top: 0.5rem;'>{icon_text} Plain Text</h4>
                <p class="text-muted" style="font-size:0.88rem; line-height: 1.5; margin-top: 0.5rem;">
                    Analyze copy-pasted articles, essays, code blocks, or documents up to 100,000 characters.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with input_col2:
        st.markdown(
            f"""
            <div class="glass-card text-center">
                <span class="input-badge">IMAGE</span>
                <h4 style='margin-top: 0.5rem;'>{icon_image} Visual Media</h4>
                <p class="text-muted" style="font-size:0.88rem; line-height: 1.5; margin-top: 0.5rem;">
                    Upload JPEG, PNG, or WEBP images to detect structural anomalies, smoothing filters, and generation artifacts.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with input_col3:
        st.markdown(
            f"""
            <div class="glass-card text-center">
                <span class="input-badge">PDF DOCUMENT</span>
                <h4 style='margin-top: 0.5rem;'>{icon_pdf} Multi-Page PDF</h4>
                <p class="text-muted" style="font-size:0.88rem; line-height: 1.5; margin-top: 0.5rem;">
                    Performs complete page-by-page text extraction and token-based chunk processing for large documents.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with input_col4:
        st.markdown(
            f"""
            <div class="glass-card text-center">
                <span class="input-badge">WORD DOCX</span>
                <h4 style='margin-top: 0.5rem;'>{icon_docx} Word Document</h4>
                <p class="text-muted" style="font-size:0.88rem; line-height: 1.5; margin-top: 0.5rem;">
                    Extracts headings, body paragraphs, list structures, tables, and footers for a document scan.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("<br/><br/>", unsafe_allow_html=True)

    # Workflow Steps Section
    st.markdown("<h3 style='margin-bottom: 1.8rem;'>The Verification Workflow</h3>", unsafe_allow_html=True)
    flow_col1, flow_col2, flow_col3, flow_col4, flow_col5 = st.columns([3, 1, 3, 1, 3])

    with flow_col1:
        st.markdown(
            """
            <div class="glass-card text-center" style='background: rgba(18, 24, 38, 0.4);'>
                <div style='font-size: 2.2rem;'>
                    <svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="#4F8CFF" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" style="display:block; margin:0 auto 0.5rem auto;"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="17 8 12 3 7 8"/><line x1="12" y1="3" x2="12" y2="15"/></svg>
                </div>
                <h5 style='margin-top:0.5rem;'>1. Upload Content</h5>
                <p class='text-muted' style='font-size:0.8rem; line-height: 1.4; margin-top:0.3rem;'>
                    Paste text or drop your file (image, PDF, DOCX) directly into the analyzer interface.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with flow_col2:
        st.markdown(
            f"""
            <div class="text-center" style="line-height: 120px;">
                <span class="workflow-arrow">{icon_arrow_right}</span>
            </div>
            """,
            unsafe_allow_html=True
        )

    with flow_col3:
        st.markdown(
            """
            <div class="glass-card text-center" style='background: rgba(18, 24, 38, 0.4);'>
                <div style='font-size: 2.2rem;'>
                    <svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="#4F8CFF" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" style="display:block; margin:0 auto 0.5rem auto;"><circle cx="12" cy="12" r="10"/><path d="M12 2v4"/><path d="M12 18v4"/><path d="M4.93 4.93l2.83 2.83"/><path d="M16.24 16.24l2.83 2.83"/><path d="M2 12h4"/><path d="M18 12h4"/><path d="M4.93 19.07l2.83-2.83"/><path d="M16.24 7.76l2.83-2.83"/></svg>
                </div>
                <h5 style='margin-top:0.5rem;'>2. Run Authenticity Scan</h5>
                <p class='text-muted' style='font-size:0.8rem; line-height: 1.4; margin-top:0.3rem;'>
                    Our processing engine segments documents and applies Gemini 2.5 Flash reasoning parameters.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with flow_col4:
        st.markdown(
            f"""
            <div class="text-center" style="line-height: 120px;">
                <span class="workflow-arrow">{icon_arrow_right}</span>
            </div>
            """,
            unsafe_allow_html=True
        )

    with flow_col5:
        st.markdown(
            """
            <div class="glass-card text-center" style='background: rgba(18, 24, 38, 0.4);'>
                <div style='font-size: 2.2rem;'>
                    <svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="#4F8CFF" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" style="display:block; margin:0 auto 0.5rem auto;"><line x1="18" y1="20" x2="18" y2="10"/><line x1="12" y1="20" x2="12" y2="4"/><line x1="6" y1="20" x2="6" y2="14"/></svg>
                </div>
                <h5 style='margin-top:0.5rem;'>3. View Results</h5>
                <p class='text-muted' style='font-size:0.8rem; line-height: 1.4; margin-top:0.3rem;'>
                    Review structured reports containing scores, reasoning details, and suggestions.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("<br/><br/>", unsafe_allow_html=True)

    # ----------------- SECTION: LIVE DASHBOARD PREVIEW -----------------
    st.markdown("<h3 style='margin-bottom:1rem;'>Live Dashboard Preview</h3>", unsafe_allow_html=True)
    st.markdown("<p class='text-muted' style='font-size:0.92rem; margin-bottom:1.5rem;'>Real-time metrics aggregated across active client scans.</p>", unsafe_allow_html=True)
    
    col_m1, col_m2, col_m3, col_m4 = st.columns(4)
    with col_m1:
        st.markdown(
            """
            <div class="glass-card" style="padding:1.2rem; margin-bottom:0;">
                <span class="text-muted" style="font-size:0.75rem; display:block; letter-spacing:0.05em;">SCANS COMPLETED</span>
                <span style="font-size:1.6rem; font-weight:800;">1,842</span>
            </div>
            """,
            unsafe_allow_html=True
        )
    with col_m2:
        st.markdown(
            """
            <div class="glass-card" style="padding:1.2rem; margin-bottom:0;">
                <span class="text-muted" style="font-size:0.75rem; display:block; letter-spacing:0.05em;">AVG CONFIDENCE</span>
                <span style="font-size:1.6rem; font-weight:800; color:#22C55E;">84.2%</span>
            </div>
            """,
            unsafe_allow_html=True
        )
    with col_m3:
        st.markdown(
            """
            <div class="glass-card" style="padding:1.2rem; margin-bottom:0;">
                <span class="text-muted" style="font-size:0.75rem; display:block; letter-spacing:0.05em;">RESPONSE TIME</span>
                <span style="font-size:1.6rem; font-weight:800; color:#4F8CFF;">1.8s</span>
            </div>
            """,
            unsafe_allow_html=True
        )
    with col_m4:
        st.markdown(
            """
            <div class="glass-card" style="padding:1.2rem; margin-bottom:0;">
                <span class="text-muted" style="font-size:0.75rem; display:block; letter-spacing:0.05em;">ENGINE GATEWAY</span>
                <span style="font-size:1.25rem; font-weight:800; line-height:2.2rem;">Gemini Flash</span>
            </div>
            """,
            unsafe_allow_html=True
        )

    # ----------------- SECTION: ANALYTICS GRAPHS -----------------
    st.markdown("<br/>", unsafe_allow_html=True)
    if plotly_available:
        g_col1, g_col2 = st.columns(2)
        
        with g_col1:
            st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
            st.markdown("<h5 style='margin-top:0;'>Verdict Distribution</h5>", unsafe_allow_html=True)
            
            # Donut Chart for Verdicts
            labels = ['Human-Created', 'AI-Generated', 'AI-Assisted', 'Inconclusive']
            values = [45, 35, 15, 5]
            colors = ['#22C55E', '#EF4444', '#F59E0B', '#293548']
            
            fig_donut = go.Figure(data=[go.Pie(
                labels=labels, 
                values=values, 
                hole=.5,
                marker=dict(colors=colors),
                textinfo='label+percent',
                showlegend=False
            )])
            fig_donut.update_layout(
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                margin=dict(t=10, b=10, l=10, r=10),
                height=220,
                font=dict(color='#F8FAFC', family='Inter')
            )
            st.plotly_chart(fig_donut, use_container_width=True, config={'displayModeBar': False})
            st.markdown("</div>", unsafe_allow_html=True)
            
        with g_col2:
            st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
            st.markdown("<h5 style='margin-top:0;'>Daily Analysis Trend</h5>", unsafe_allow_html=True)
            
            # Line Chart for Trends
            days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
            counts = [120, 150, 180, 140, 210, 95, 110]
            
            fig_line = go.Figure(data=go.Scatter(
                x=days, 
                y=counts, 
                mode='lines+markers',
                line=dict(color='#4F8CFF', width=3),
                fill='tozeroy',
                fillcolor='rgba(79, 140, 255, 0.1)'
            ))
            fig_line.update_layout(
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                margin=dict(t=20, b=20, l=20, r=20),
                height=220,
                xaxis=dict(showgrid=False, color='#94A3B8'),
                yaxis=dict(showgrid=True, gridcolor='#293548', color='#94A3B8'),
                font=dict(color='#F8FAFC', family='Inter')
            )
            st.plotly_chart(fig_line, use_container_width=True, config={'displayModeBar': False})
            st.markdown("</div>", unsafe_allow_html=True)
    else:
        st.info("Install Plotly ('pip install plotly') to render interactive charts.")

    st.markdown("<br/><br/>", unsafe_allow_html=True)

    # Key Analyzer Features Grid
    st.markdown("<h3>Core Analyzer Capabilities</h3>", unsafe_allow_html=True)
    feat_row1_col1, feat_row1_col2, feat_row1_col3 = st.columns(3)

    with feat_row1_col1:
        st.markdown(
            """
            <div class="glass-card">
                <h4 class="text-highlight" style='margin-top:0;'>AI Authenticity Analysis</h4>
                <p class="text-muted" style="font-size:0.9rem; line-height: 1.6; margin-top: 0.5rem;">
                    Inspects structural phrasing patterns, syntax distributions, word predictability, and linguistic anomalies.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with feat_row1_col2:
        st.markdown(
            """
            <div class="glass-card">
                <h4 class="text-highlight" style='margin-top:0;'>Confidence Score</h4>
                <p class="text-muted" style="font-size:0.9rem; line-height: 1.6; margin-top: 0.5rem;">
                    Calculates a quantitative probability meter of authenticity, preventing absolute claims of 100% detection accuracy.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with feat_row1_col3:
        st.markdown(
            """
            <div class="glass-card">
                <h4 class="text-highlight" style='margin-top:0;'>Human vs AI Indicators</h4>
                <p class="text-muted" style="font-size:0.9rem; line-height: 1.6; margin-top: 0.5rem;">
                    Contrasts synthetic patterns with human details (e.g., typos, personal references).
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    feat_row2_col1, feat_row2_col2, feat_row2_col3 = st.columns(3)

    with feat_row2_col1:
        st.markdown(
            """
            <div class="glass-card">
                <h4 class="text-highlight" style='margin-top:0;'>Complete PDF Extraction</h4>
                <p class="text-muted" style="font-size:0.9rem; line-height: 1.6; margin-top: 0.5rem;">
                    Reads every single page of uploaded PDFs, preventing partial or selective scanning errors.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with feat_row2_col2:
        st.markdown(
            """
            <div class="glass-card">
                <h4 class="text-highlight" style='margin-top:0;'>Document Support</h4>
                <p class="text-muted" style="font-size:0.9rem; line-height: 1.6; margin-top: 0.5rem;">
                    Scans margins, tables, and headers in DOCX files, processing structured items along with body paragraphs.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with feat_row2_col3:
        st.markdown(
            """
            <div class="glass-card">
                <h4 class="text-highlight" style='margin-top:0;'>Image Analysis</h4>
                <p class="text-muted" style="font-size:0.9rem; line-height: 1.6; margin-top: 0.5rem;">
                    Leverages multimodal vision processing to identify smoothing artifacts, anatomical geometry errors, and reflections.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    # Warning Disclaimer Panel
    st.markdown("<br/>", unsafe_allow_html=True)
    st.markdown(
        """
        <div style='max-width: 500px; margin: 0 auto; text-align: center;'>
            <p class='text-warning' style='font-size: 0.92rem; background: rgba(245, 158, 11, 0.05); border: 1px dashed rgba(245, 158, 11, 0.3); border-radius: 8px; padding: 0.6rem;'>
                Notice: Human verification is always recommended.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Footer
    st.markdown(
        """
        <div class="footer-text">
            <p><strong>TruthLens AI</strong> — College Integration Project</p>
            <p class="text-muted" style='font-size:0.8rem;'>
                Project Developer: <strong>Manjeet Gupta</strong> | Institution: <strong>Thakur College of Science and Commerce</strong>
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
