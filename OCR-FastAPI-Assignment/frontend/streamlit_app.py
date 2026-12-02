
import os
import html
import hashlib
import requests
import streamlit as st


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="VisionText | AI OCR Studio",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="collapsed"
)

API_URL = os.getenv(
    "API_URL",
    "http://127.0.0.1:8000/ocr"
)

MAX_FILE_SIZE = 10 * 1024 * 1024


# =====================================================
# SESSION STATE
# =====================================================

defaults = {
    "ocr_text": "",
    "ocr_filename": "",
    "editable_ocr_text": "",
    "current_file_hash": ""
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


def reset_ocr():
    st.session_state.ocr_text = ""
    st.session_state.ocr_filename = ""
    st.session_state.editable_ocr_text = ""


# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

/* Main Background */

.stApp {
    background:
        radial-gradient(circle at 5% 5%, rgba(196,181,253,.22), transparent 30%),
        radial-gradient(circle at 95% 15%, rgba(147,197,253,.20), transparent 30%),
        #F8F8FC;
    color: #292744;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Hide Streamlit Branding */

#MainMenu, footer {
    visibility: hidden;
}

header[data-testid="stHeader"] {
    background: transparent;
}

/* Typography */

h1, h2, h3 {
    color: #292744;
}

.section-title {
    font-size: 23px;
    font-weight: 750;
    color: #302C50;
    margin-bottom: 5px;
}

.section-caption {
    color: #85829C;
    font-size: 13px;
    margin-bottom: 18px;
}

/* Hero Section */

.hero {
    position: relative;
    overflow: hidden;
    background: linear-gradient(125deg, #282344, #51417E 60%, #7666A9);
    padding: 48px 25px;
    border-radius: 25px;
    text-align: center;
    color: white;
    margin-bottom: 28px;
    box-shadow: 0 15px 40px rgba(63, 49, 105, .17);
}

.hero::before {
    content: "";
    position: absolute;
    width: 230px;
    height: 230px;
    border-radius: 50%;
    background: rgba(255,255,255,.07);
    top: -120px;
    right: -45px;
}

.hero::after {
    content: "";
    position: absolute;
    width: 170px;
    height: 170px;
    border-radius: 50%;
    background: rgba(255,255,255,.06);
    bottom: -100px;
    left: -35px;
}

.hero-tag {
    display: inline-block;
    background: rgba(255,255,255,.13);
    border: 1px solid rgba(255,255,255,.22);
    padding: 8px 17px;
    border-radius: 30px;
    color: #E9E3FF;
    font-size: 11px;
    font-weight: 650;
    letter-spacing: 1.8px;
    margin-bottom: 17px;
}

.hero h1 {
    color: #FFFFFF !important;
    font-size: 48px;
    font-weight: 850;
    letter-spacing: -1.5px;
    margin: 0;
    line-height: 1.2;
}

.hero p {
    color: #E6E2F5;
    font-size: 15px;
    margin: 13px 0 0;
}

/* Feature Cards */

.feature-card {
    background: rgba(255,255,255,.90);
    border: 1px solid #ECEAF5;
    border-radius: 17px;
    padding: 20px 14px;
    text-align: center;
    box-shadow: 0 5px 20px rgba(48,44,80,.04);
    min-height: 115px;
}

.feature-icon {
    font-size: 25px;
    margin-bottom: 8px;
}

.feature-title {
    color: #373253;
    font-size: 14px;
    font-weight: 750;
}

.feature-description {
    color: #9692AA;
    font-size: 12px;
    margin-top: 5px;
}

/* Containers */

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(255,255,255,.94);
    border: 1px solid #EBE9F4;
    border-radius: 19px;
    padding: 19px;
    box-shadow: 0 6px 25px rgba(48,44,80,.045);
}

/* Upload Widget */

div[data-testid="stFileUploader"] {
    background: #F5F2FF;
    border: 1.5px dashed #B9A9E8;
    border-radius: 15px;
    padding: 13px;
}

div[data-testid="stFileUploader"]:hover {
    border-color: #8069C4;
    background: #F0EBFF;
}

/* Buttons */

.stButton > button,
.stDownloadButton > button {
    background: linear-gradient(110deg, #6652A5, #8874C7);
    color: white;
    border: none;
    border-radius: 11px;
    min-height: 46px;
    font-weight: 650;
    transition: all .25s ease;
    box-shadow: 0 5px 13px rgba(102,82,165,.16);
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background: linear-gradient(110deg, #51417E, #705BAE);
    color: white;
    border: none;
    transform: translateY(-2px);
}

/* Text Area */

div[data-testid="stTextArea"] textarea {
    background: #FCFBFF;
    color: #302C50;
    border: 1px solid #E4E0F0;
    border-radius: 12px;
    font-size: 14px;
    line-height: 1.7;
}

div[data-testid="stTextArea"] textarea:focus {
    border-color: #8874C7;
    box-shadow: 0 0 0 2px rgba(136,116,199,.13);
}

/* Image */

div[data-testid="stImage"] img {
    border-radius: 13px;
    border: 1px solid #EAE7F2;
}

/* File Details */

.file-info {
    background: #F4F1FC;
    border: 1px solid #EAE5F8;
    border-radius: 12px;
    padding: 13px 15px;
    color: #625A82;
    font-size: 13px;
    line-height: 1.9;
    margin-top: 13px;
}

/* Empty State */

.empty-state {
    background: linear-gradient(135deg, #F6F2FF, #F1F6FF);
    border: 1px dashed #D9D2ED;
    border-radius: 15px;
    padding: 35px 15px;
    text-align: center;
    margin-top: 12px;
}

.empty-icon {
    font-size: 35px;
}

.empty-title {
    color: #51417E;
    font-size: 16px;
    font-weight: 750;
    margin-top: 10px;
}

.empty-description {
    color: #928CA8;
    font-size: 12px;
    margin-top: 6px;
}

/* Footer */

.footer {
    background: #292442;
    border-radius: 17px;
    text-align: center;
    padding: 25px 15px;
    color: #D8D2EA;
    font-size: 13px;
    margin-top: 35px;
}

.footer-brand {
    color: #FFFFFF;
    font-size: 17px;
    font-weight: 800;
}

.footer-tech {
    color: #C8B9F0;
    margin-top: 12px;
}

.footer-note {
    color: #A9A2BF;
    font-size: 11px;
    margin-top: 12px;
}

/* Responsive Design */

@media (max-width: 768px) {

    .hero {
        padding: 35px 15px;
    }

    .hero h1 {
        font-size: 34px;
    }

    .hero p {
        font-size: 13px;
    }

    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }

}

</style>
""", unsafe_allow_html=True)


# =====================================================
# HERO SECTION
# =====================================================

st.html("""
<div class="hero">
    <div class="hero-tag">
        ✦ AI POWERED DOCUMENT INTELLIGENCE
    </div>

    <h1>✨ VisionText</h1>

    <p>
        Transform your images into editable text
        with intelligent OCR technology.
    </p>
</div>
""")


# =====================================================
# FEATURE HIGHLIGHTS
# =====================================================

feature1, feature2, feature3 = st.columns(3, gap="medium")

with feature1:
    st.html("""
    <div class="feature-card">
        <div class="feature-icon">🖼️</div>
        <div class="feature-title">Smart Image Upload</div>
        <div class="feature-description">JPG · JPEG · PNG</div>
    </div>
    """)

with feature2:
    st.html("""
    <div class="feature-card">
        <div class="feature-icon">🤖</div>
        <div class="feature-title">AI Text Extraction</div>
        <div class="feature-description">Powered by Groq Vision</div>
    </div>
    """)

with feature3:
    st.html("""
    <div class="feature-card">
        <div class="feature-icon">📝</div>
        <div class="feature-title">Editable Results</div>
        <div class="feature-description">Edit and download your text</div>
    </div>
    """)


st.write("")
st.write("")


# =====================================================
# UPLOAD SECTION
# =====================================================

st.markdown(
    '<div class="section-title">📤 Upload Your Image</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-caption">'
    'Choose an image and let AI extract its text.'
    '</div>',
    unsafe_allow_html=True
)

uploaded_file = st.file_uploader(
    "Drag and drop your image here",
    type=["jpg", "jpeg", "png"],
    help="Supported formats: JPG, JPEG and PNG. Maximum size: 10 MB."
)


# =====================================================
# IMAGE PROCESSING
# =====================================================

if uploaded_file is not None:

    image_bytes = uploaded_file.getvalue()

    file_hash = hashlib.sha256(image_bytes).hexdigest()

    # Clear old results when a different image is uploaded
    if file_hash != st.session_state.current_file_hash:

        reset_ocr()

        st.session_state.current_file_hash = file_hash

    col1, col2 = st.columns([1, 1], gap="large")


    # -------------------------------------------------
    # IMAGE PREVIEW
    # -------------------------------------------------

    with col1:

        with st.container(border=True):

            st.markdown(
                '<div class="section-title">🖼️ Image Preview</div>',
                unsafe_allow_html=True
            )

            st.image(
                image_bytes,
                width="stretch"
            )

            safe_filename = html.escape(uploaded_file.name)

            safe_file_type = html.escape(
                uploaded_file.type or "Unknown"
            )

            st.html(f"""
            <div class="file-info">
                <b>📄 Filename:</b> {safe_filename}<br>
                <b>📦 Size:</b> {len(image_bytes) / 1024:.2f} KB<br>
                <b>🏷️ Format:</b> {safe_file_type}
            </div>
            """)


    # -------------------------------------------------
    # OCR EXTRACTION
    # -------------------------------------------------

    with col2:

        with st.container(border=True):

            st.markdown(
                '<div class="section-title">✨ AI Text Extraction</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                '<div class="section-caption">'
                'Extract text from your uploaded image using AI.'
                '</div>',
                unsafe_allow_html=True
            )

            if st.button(
                "✨ Extract Text with AI",
                width="stretch",
                type="primary"
            ):

                if len(image_bytes) > MAX_FILE_SIZE:

                    st.error(
                        "Image size must not exceed 10 MB."
                    )

                else:

                    with st.spinner(
                        "🤖 AI is analyzing your image..."
                    ):

                        try:

                            files = {
                                "file": (
                                    uploaded_file.name,
                                    image_bytes,
                                    uploaded_file.type
                                )
                            }

                            response = requests.post(
                                API_URL,
                                files=files,
                                timeout=120
                            )

                            if response.status_code == 200:

                                result = response.json()

                                extracted = result.get(
                                    "extracted_text",
                                    ""
                                )

                                st.session_state.ocr_text = extracted

                                st.session_state.ocr_filename = result.get(
                                    "filename",
                                    uploaded_file.name
                                )

                                st.session_state.editable_ocr_text = extracted

                                st.success(
                                    "🎉 Text extracted successfully!"
                                )

                            else:

                                try:

                                    error = response.json().get(
                                        "detail",
                                        "OCR processing failed."
                                    )

                                except ValueError:

                                    error = response.text

                                st.error(f"API Error: {error}")

                        except requests.exceptions.ConnectionError:

                            st.error(
                                "Cannot connect to FastAPI. "
                                "Please start the backend server."
                            )

                        except requests.exceptions.Timeout:

                            st.error(
                                "Request timed out. Please try again."
                            )

                        except requests.exceptions.RequestException as error:

                            st.error(
                                f"Request failed: {error}"
                            )

                        except (KeyError, ValueError) as error:

                            st.error(
                                f"Unexpected API response: {error}"
                            )


            # Empty State

            if not st.session_state.ocr_text:

                st.html("""
                <div class="empty-state">

                    <div class="empty-icon">📝</div>

                    <div class="empty-title">
                        Your extracted text will appear here
                    </div>

                    <div class="empty-description">
                        Upload an image and click Extract Text with AI.
                    </div>

                </div>
                """)


    # =================================================
    # EXTRACTED TEXT EDITOR
    # =================================================

    if st.session_state.ocr_text:

        st.write("")
        st.divider()

        st.markdown(
            '<div class="section-title">'
            '📝 Extracted Text Editor'
            '</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="section-caption">'
            'Review, edit and download your extracted text.'
            '</div>',
            unsafe_allow_html=True
        )

        extracted_text = st.text_area(
            "Edit your extracted text below",
            height=300,
            key="editable_ocr_text"
        )


        # Statistics

        word_count = len(extracted_text.split())

        character_count = len(extracted_text)

        stat1, stat2, stat3 = st.columns(3)

        stat1.metric("📝 Words", word_count)

        stat2.metric("🔤 Characters", character_count)

        stat3.metric("📄 File Format", "TXT")

        st.write("")


        # Download and Reset

        action1, action2 = st.columns(2)

        with action1:

            st.download_button(
                label="⬇️ Download Extracted Text",
                data=extracted_text,
                file_name="extracted_text.txt",
                mime="text/plain",
                width="stretch"
            )

        with action2:

            st.button(
                "🔄 Reset Results",
                on_click=reset_ocr,
                width="stretch"
            )


# =====================================================
# FOOTER
# =====================================================

st.html("""
<div class="footer">

    <div class="footer-brand">
        ✨ VisionText | AI OCR Studio
    </div>

    <div class="footer-tech">
        Powered by FastAPI · Groq Vision AI · Streamlit
    </div>

    <div class="footer-note">
        Turning images into intelligent text ✨
    </div>

</div>
""")
