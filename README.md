# TruthLens AI – Premium AI Content Authenticity Analyzer

TruthLens AI is an advanced, multimodal authenticity validation platform designed for researchers, content creators, and academic institutions to verify whether digital text, images, PDFs, or Word (DOCX) documents are **Human-Created**, **AI-Generated**, **AI-Assisted**, or **Inconclusive**.

The platform is designed as an academic integration project leveraging Google Gemini's cognitive linguistic reasoning and computer vision analysis.

---

## 🎓 Academic Project Details

* **Project Developer:** Manjeet Gupta
* **Institution:** Thakur College of Science and Commerce
* **Version:** 1.0.0 (Academic Release)
* **Design Category:** Senior College Integration Project

---

## 🔍 Core Features

- **Multi-Format Ingestion:** Seamless support for:
  - **Plain Text:** Copy-paste input up to 100,000 characters.
  - **Vision Images:** Analysis of PNG, JPG, JPEG, and WEBP files for generation artifacts.
  - **PDF Documents:** Comprehensive page-by-page text extraction.
  - **DOCX Word Files:** Processing of headers, body paragraphs, and list elements.
- **Map-Reduce Semantic Chunking:** Automatically segments large documents using boundary overlap algorithms, runs individual chunk verification, and leverages Gemini synthesis to compile a single master report.
- **Linguistic and Visual Indicators:**
  - Identifies AI footprints (e.g. over-smoothed textures, predictable transition words like *delve* or *furthermore*, structural uniformity).
  - Highlights human markers (e.g. personal anecdotes, localized context, typos, sentence pace variation).
- **Interactive Source Previews:** Displays the processed source image or text directly alongside the forensic report layout to verify layout structures.
- **Premium Dark-Theme Interface:** Modern, unified glassmorphic design system utilizing custom CSS and responsive layouts.

---

## 🛠️ Technology Stack

* **Frontend Framework:** Streamlit (Python-driven web application)
* **Custom Styling:** Vanilla CSS (`assets/styles.css`) for animations, dark mode variables, and glass cards
* **Core AI SDK:** Google Gemini API (leveraging the fast, highly accurate `Gemini 2.5 Flash` model)
* **Linguistic Parsers:** `pypdf` (PDF extraction) & `python-docx` (Word document parsing)
* **Vision Processing:** Pillow (PIL) for image buffer manipulations
* **Data Visualization:** Plotly Graphing Libraries for verdict distributions and trend metrics

---

## 📂 Project Structure

```text
truthlens_ai/
│
├── .streamlit/
│   └── config.toml            # Streamlit configurations (hides default navigation)
│
├── assets/
│   └── styles.css             # Premium stylesheet overrides (custom nav, badges, glass-cards)
│
├── pages/
│   └── about.py               # System Specifications, Mission, & Project Credits page
│
├── services/
│   ├── __init__.py
│   ├── gemini_service.py      # Google Gemini client API connection and schemas
│   ├── document_processor.py  # Orchestrates parsing routing, chunking, and Map-Reduce synthesis
│   └── chunker.py             # Splitting algorithms to maintain sentence structure boundaries
│
├── parsers/
│   ├── __init__.py
│   ├── pdf_parser.py          # Extractor logic for PDF structures
│   ├── docx_parser.py         # Extractor logic for DOCX structures
│   └── image_parser.py        # Image preprocessor for validation & resizing
│
├── prompts/
│   ├── __init__.py
│   ├── text_prompts.py        # Structured JSON prompt instructions for linguistic scans
│   └── image_prompts.py       # Structured JSON prompt instructions for vision scans
│
├── utils/
│   ├── __init__.py
│   └── validators.py          # Standard validator helper checks
│
├── app.py                     # Main dashboard entrypoint (Home & Analyzer views)
├── config.py                  # API Key loader and system constant parameters
├── requirements.txt           # Required Python packages
├── .env.example               # Configuration template file for local environment
└── README.md                  # Comprehensive project documentation
```

---

## ⚡ Installation & Setup

### 1. Clone or Copy Files
Navigate to the root directory containing the project:
```bash
cd "/path/to/TruthLens AI"
```

### 2. Set Up a Virtual Environment (Recommended)
Isolate dependencies using Python's virtual environment wrapper:
```bash
# Create virtual environment
python -m venv venv

# Activate on Windows:
venv\Scripts\activate

# Activate on macOS/Linux:
source venv/bin/activate
```

### 3. Install Core Dependencies
Install all required libraries specified in the manifest:
```bash
pip install -r requirements.txt
```

### 4. Configure API Credentials
1. Duplicate the template environment file:
   ```bash
   # Windows PowerShell / CMD:
   copy .env.example .env
   
   # macOS / Linux:
   cp .env.example .env
   ```
2. Open the newly created `.env` file and insert your Google Gemini API Key:
   ```text
   GEMINI_API_KEY=your_actual_gemini_api_key_here
   ```

---

## 🚀 Running the Project

To boot up the Streamlit web dashboard:

```bash
streamlit run app.py
```

The application will run locally and automatically open in your default browser at:
`http://localhost:8501`

Use the sidebar custom SVG navigation bar to switch between:
* **Home & Analyzer:** Select **Home Dashboard** to view capabilities, daily analysis trends, and support cards, or select **Analyze Content** to perform direct scans.
* **System Specs & Mission:** Learn about the decoupled architecture, pipeline steps, system limits, and project developer credits.
