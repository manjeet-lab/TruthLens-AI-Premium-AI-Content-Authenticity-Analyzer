import streamlit as st
import os

# Set page configurations
st.set_page_config(
    page_title="TruthLens AI - System Specifications & Mission",
    page_icon="🔍",
    layout="wide",
)

# Custom styles injection helper
def load_css(file_path):
    if os.path.exists(file_path):
        with open(file_path, "r") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Load CSS if available
load_css("assets/styles.css")

# SVG Illustrations Definitions
icon_lens_sidebar = """
<div style='text-align: center; margin-bottom: 1.5rem;'>
    <svg xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="#4F8CFF" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style='display:inline-block; margin-bottom:0.5rem;'><circle cx="12" cy="12" r="10"/><path d="m22 22-4.3-4.3"/><circle cx="12" cy="12" r="3"/></svg>
    <h2 style='margin:0; font-size:1.4rem;'>TruthLens AI</h2>
    <p class='text-muted' style='font-size:0.8rem; margin:0;'>Content Authenticity Analyzer</p>
</div>
"""

# Render Sidebar Navigation
st.sidebar.markdown(icon_lens_sidebar, unsafe_allow_html=True)
st.sidebar.markdown("---")
st.sidebar.markdown("<div style='margin: 0.2rem 0 0.5rem 0;'><span style='font-size:0.75rem; color:#64748B; font-weight:700; letter-spacing:0.08em; text-transform: uppercase;'>Navigation</span></div>", unsafe_allow_html=True)
st.sidebar.markdown(
    """
    <div class="custom-nav-container">
        <a href="/" target="_self" class="custom-nav-link">
            <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="m3 9 9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/></svg>
            <span>Home & Analyzer</span>
        </a>
        <a href="/about" target="_self" class="custom-nav-link active">
            <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"/><line x1="12" y1="16" x2="12" y2="12"/><line x1="12" y1="8" x2="12.01" y2="8"/></svg>
            <span>System Specs & Mission</span>
        </a>
    </div>
    """,
    unsafe_allow_html=True
)
st.sidebar.markdown("---")
st.sidebar.markdown(
    """
    <div style='text-align: center; font-size: 0.75rem; color: #64748B; margin-top: 2rem;'>
        <p style='margin: 0;'>TruthLens AI V1.0.0</p>
        <p style='margin: 0.2rem 0 0 0;'><strong>Developer:</strong> Manjeet Gupta</p>
        <p style='margin: 0;'>Thakur College of Science and Commerce</p>
    </div>
    """,
    unsafe_allow_html=True
)

svg_architecture = """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 200" width="100%" height="auto" style="display:block; margin:1.5rem auto; opacity:0.85;">
  <!-- Component Cards -->
  <rect x="20" y="50" width="120" height="80" rx="10" fill="#121826" stroke="#293548" stroke-width="1.5"/>
  <text x="80" y="90" fill="#F8FAFC" font-size="12" font-family="'Inter', sans-serif" text-anchor="middle" font-weight="600">Streamlit UI</text>
  <text x="80" y="105" fill="#94A3B8" font-size="10" font-family="'Inter', sans-serif" text-anchor="middle">app.py</text>
  
  <rect x="180" y="50" width="120" height="80" rx="10" fill="#121826" stroke="#293548" stroke-width="1.5"/>
  <text x="240" y="90" fill="#F8FAFC" font-size="12" font-family="'Inter', sans-serif" text-anchor="middle" font-weight="600">Ingestion Router</text>
  <text x="240" y="105" fill="#94A3B8" font-size="10" font-family="'Inter', sans-serif" text-anchor="middle">parsers/</text>

  <rect x="340" y="50" width="120" height="80" rx="10" fill="#121826" stroke="#293548" stroke-width="1.5"/>
  <text x="400" y="90" fill="#F8FAFC" font-size="12" font-family="'Inter', sans-serif" text-anchor="middle" font-weight="600">Orchestrator</text>
  <text x="400" y="105" fill="#94A3B8" font-size="10" font-family="'Inter', sans-serif" text-anchor="middle">document_processor</text>

  <rect x="500" y="50" width="80" height="80" rx="10" fill="#121826" stroke="#4F8CFF" stroke-width="1.5"/>
  <text x="540" y="90" fill="#4F8CFF" font-size="12" font-family="'Inter', sans-serif" text-anchor="middle" font-weight="600">Gemini V2.5</text>
  <text x="540" y="105" fill="#94A3B8" font-size="10" font-family="'Inter', sans-serif" text-anchor="middle">Flash API</text>

  <!-- Connectors -->
  <line x1="140" y1="90" x2="180" y2="90" stroke="#4F8CFF" stroke-width="2" stroke-dasharray="4,4"/>
  <line x1="300" y1="90" x2="340" y2="90" stroke="#4F8CFF" stroke-width="2" stroke-dasharray="4,4"/>
  <line x1="460" y1="90" x2="500" y2="90" stroke="#4F8CFF" stroke-width="2"/>
</svg>
"""

# Header
st.markdown("<h1 style='margin-bottom:0.2rem;'>System Specifications & Mission</h1>", unsafe_allow_html=True)
st.markdown("<p class='text-muted' style='font-size:1.15rem; margin-bottom:2.5rem;'>Technical architecture, goals, stack configurations, and development workflow.</p>", unsafe_allow_html=True)

# Grid Layout 1: Mission & Goals
col_g1, col_g2 = st.columns(2)

with col_g1:
    st.markdown(
        """
        <div class="glass-card">
            <h3 style='margin-top:0; color:#4F8CFF !important;'>Our Mission</h3>
            <p class="text-muted" style="font-size:0.95rem; line-height:1.6; margin-top:0.8rem;">
                TruthLens AI is an authenticity validation platform built for researchers, content creators, and academic institutions. 
                Our mission is to counter visual and textual synthetic disinformation by providing a transparent, probability-based 
                analytical framework. The system flags footprints left by generative AI platforms while preserving and emphasizing 
                human stylistic parameters.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

with col_g2:
    st.markdown(
        """
        <div class="glass-card">
            <h3 style='margin-top:0; color:#4F8CFF !important;'>Project Goals</h3>
            <p class="text-muted" style="font-size:0.95rem; line-height:1.6; margin-top:0.8rem;">
                Our core goal is to provide a reliable, modular authenticity check pipeline. Instead of relying on local 
                classification models that fall out of sync with generative techniques, TruthLens AI utilizes a robust, zero-shot and 
                few-shot instruction set deployed to modern foundation models, ensuring scale, adaptability, and high accuracy.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

# SECTION: ARCHITECTURE OVERVIEW
st.markdown("<h3 style='margin-top:2.5rem; margin-bottom:1rem;'>Architecture Overview</h3>", unsafe_allow_html=True)
st.markdown("<div class='glass-card' style='margin-bottom: 2rem;'>", unsafe_allow_html=True)
st.markdown(svg_architecture, unsafe_allow_html=True)
st.markdown(
    """
    <p class="text-muted" style="font-size:0.92rem; line-height:1.5; text-align: center; margin-top:1rem;">
        TruthLens AI follows a decoupled architecture where the frontend client passes uploaded content to format-specific validation parsers. 
        Extracted text is processed via a paragraph-aware semantic chunker before executing a Map-Reduce loop on the Gemini 2.5 Flash gateway.
    </p>
    """,
    unsafe_allow_html=True
)
st.markdown("</div>", unsafe_allow_html=True)

# Grid Layout 2: Tech Stack & Workflow
col_tech, col_flow = st.columns(2)

with col_tech:
    st.markdown(
        """
        <div class="glass-card">
            <h3 style='margin-top:0; color:#4F8CFF !important;'>Technology Stack</h3>
            <div style='margin-top:1rem; font-size:0.95rem;'>
                <div style='margin-bottom: 0.6rem;'><strong style='color:#F8FAFC;'>Frontend Framework:</strong> <span class='text-muted'>Streamlit (Python-driven)</span></div>
                <div style='margin-bottom: 0.6rem;'><strong style='color:#F8FAFC;'>Core AI SDK:</strong> <span class='text-muted'>google-genai (Gemini 2.5 Flash Model)</span></div>
                <div style='margin-bottom: 0.6rem;'><strong style='color:#F8FAFC;'>Linguistic Parsers:</strong> <span class='text-muted'>pypdf, python-docx</span></div>
                <div style='margin-bottom: 0.6rem;'><strong style='color:#F8FAFC;'>Vision Processing:</strong> <span class='text-muted'>Pillow (PIL)</span></div>
                <div style='margin-bottom: 0.6rem;'><strong style='color:#F8FAFC;'>Data Visualization:</strong> <span class='text-muted'>Plotly Graphing Libraries</span></div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col_flow:
    st.markdown(
        """
        <div class="glass-card">
            <h3 style='margin-top:0; color:#4F8CFF !important;'>AI Analysis Workflow</h3>
            <div style='margin-top:1rem; font-size:0.95rem;'>
                <div style='margin-bottom: 0.6rem;'><strong style='color:#F8FAFC;'>1. Ingestion:</strong> <span class='text-muted'>Extract and parse text/image metadata.</span></div>
                <div style='margin-bottom: 0.6rem;'><strong style='color:#F8FAFC;'>2. Segmentation:</strong> <span class='text-muted'>Semantic chunking for large documents.</span></div>
                <div style='margin-bottom: 0.6rem;'><strong style='color:#F8FAFC;'>3. Zero-Shot Scan:</strong> <span class='text-muted'>Inspect vocabulary burstiness & texture smoothing.</span></div>
                <div style='margin-bottom: 0.6rem;'><strong style='color:#F8FAFC;'>4. Reduction:</strong> <span class='text-muted'>Consolidate chunk scores into a unified Pydantic JSON report.</span></div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

# Grid Layout 3: Future Scope & Dev Info
col_scope, col_dev = st.columns(2)

with col_scope:
    st.markdown(
        """
        <div class="glass-card">
            <h3 style='margin-top:0; color:#4F8CFF !important;'>Future Scope</h3>
            <ul class="text-muted" style="font-size:0.95rem; line-height:1.6; padding-left:1.2rem; margin-top:0.8rem;">
                <li>Integrate Local OCR engine for flat scanned PDF documents.</li>
                <li>Add audio visual multimodal support (scanning MP3/MP4 payloads).</li>
                <li>Develop a Chrome browser extension for real-time online verification.</li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True
    )

with col_dev:
    st.markdown(
        """
        <div class="glass-card">
            <h3 style='margin-top:0; color:#4F8CFF !important;'>Project Credits</h3>
            <p class="text-muted" style="font-size:0.95rem; line-height:1.6; margin-top:0.8rem;">
                <strong>TruthLens AI</strong> is designed as a senior academic engineering project. 
                All components are structured to ensure security, offline parsing, and modular scalability.
            </p>
            <div style='margin-top:0.8rem; font-size:0.9rem;'>
                <span class='text-muted'>Project Developer:</span> <strong style='color:#F8FAFC;'>Manjeet Gupta</strong><br/>
                <span class='text-muted'>Institution:</span> <strong style='color:#F8FAFC;'>Thakur College of Science and Commerce</strong>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

# Footer
st.markdown(
    """
    <div class="footer-text">
        <p><strong>TruthLens AI</strong> — About & System Specifications</p>
        <p class="text-muted" style='font-size:0.8rem;'>
            Academic Release | Version 1.0.0
        </p>
        <p class='text-warning' style='font-size: 0.8rem; margin-top: 0.5rem;'>
            Disclaimer: Human verification is always recommended.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)
