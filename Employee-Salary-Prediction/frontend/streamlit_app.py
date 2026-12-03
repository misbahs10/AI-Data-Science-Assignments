import os
import textwrap
import requests
import streamlit as st


# =========================================
# PAGE CONFIGURATION
# =========================================

st.set_page_config(
    page_title="SalaryIQ | AI Salary Predictor",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="expanded"
)

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")


# =========================================
# HTML RENDER HELPER
# =========================================


def render_html(content):
    """
    Render HTML directly instead of processing it through Markdown.
    """
    st.html(textwrap.dedent(content).strip())



# =========================================
# CUSTOM CSS
# =========================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #0B1020;
    color: #F1F5F9;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1250px;
}

/* SIDEBAR */

section[data-testid="stSidebar"] {
    background: #10182B;
    border-right: 1px solid #26334D;
}

section[data-testid="stSidebar"] .block-container {
    padding-top: 2rem;
}

.brand {
    font-size: 25px;
    font-weight: 800;
    color: #FFFFFF;
    letter-spacing: -1px;
}

.brand span {
    color: #818CF8;
}

.sidebar-caption {
    color: #94A3B8;
    font-size: 12px;
    margin-top: 5px;
}

.sidebar-label {
    color: #64748B;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
    margin-top: 30px;
    margin-bottom: 12px;
}

/* Sidebar radio navigation */

section[data-testid="stSidebar"] div[role="radiogroup"] {
    gap: 12px;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label {
    color: #CBD5E1 !important;
    font-size: 13px;
    font-weight: 500;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label p {
    color: #CBD5E1 !important;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label:hover p {
    color: #A5B4FC !important;
}

/* Main headings */

.eyebrow {
    color: #818CF8;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.main-heading {
    font-size: 36px;
    font-weight: 800;
    color: #F8FAFC;
    letter-spacing: -1.5px;
    margin-top: 8px;
}

.sub-heading {
    color: #94A3B8;
    font-size: 14px;
    margin-top: 5px;
    margin-bottom: 28px;
}

/* Hero */

.hero {
    background: linear-gradient(120deg, #172554, #312E81, #4338CA);
    border: 1px solid #4F46E5;
    border-radius: 20px;
    padding: 30px;
    margin-bottom: 25px;
}

.hero-tag {
    display: inline-block;
    background: rgba(255,255,255,0.12);
    color: #C7D2FE;
    padding: 7px 12px;
    border-radius: 20px;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1px;
}

.hero h2 {
    color: white;
    font-size: 28px;
    font-weight: 800;
    margin: 18px 0 8px 0;
}

.hero p {
    color: #CBD5E1;
    font-size: 14px;
    margin: 0;
    line-height: 1.7;
}

/* Metric cards */

.metric-card {
    background: #141E33;
    border: 1px solid #273651;
    border-radius: 16px;
    padding: 21px;
    min-height: 125px;
}

.metric-label {
    color: #94A3B8;
    font-size: 12px;
    font-weight: 600;
}

.metric-value {
    color: #F8FAFC;
    font-size: 25px;
    font-weight: 800;
    margin-top: 12px;
}

.metric-note {
    color: #818CF8;
    font-size: 11px;
    margin-top: 5px;
}

/* Content panels */

.panel {
    background: #141E33;
    border: 1px solid #273651;
    border-radius: 18px;
    padding: 25px;
    margin-top: 18px;
}

.panel-title {
    color: #F8FAFC;
    font-size: 18px;
    font-weight: 700;
    margin-bottom: 5px;
}

.panel-description {
    color: #94A3B8;
    font-size: 12px;
    margin-bottom: 20px;
}

/* Prediction result */

.result-card {
    background: linear-gradient(135deg, #172554, #25205C);
    border: 1px solid #6366F1;
    border-radius: 20px;
    padding: 30px;
    text-align: center;
    margin-top: 20px;
}

.result-label {
    color: #C7D2FE;
    font-size: 13px;
    font-weight: 600;
}

.result-amount {
    color: #FFFFFF;
    font-size: 40px;
    font-weight: 800;
    margin: 12px 0;
    letter-spacing: -1px;
}

.result-note {
    color: #A5B4FC;
    font-size: 12px;
}

/* Buttons */

.stButton > button {
    background: linear-gradient(90deg, #6366F1, #818CF8);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 12px 20px;
    font-weight: 700;
    min-height: 48px;
    transition: 0.2s;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #4F46E5, #6366F1);
    color: white;
    border: none;
    transform: translateY(-2px);
}

/* Slider */

.stSlider [data-baseweb="slider"] {
    margin-top: 10px;
}

/* Alerts */

div[data-testid="stAlert"] {
    border-radius: 12px;
}

section[data-testid="stSidebar"] div[data-testid="stAlert"] {
    background: #172B35;
    border: 1px solid #285B4A;
    color: #A7F3D0;
}

/* Footer */

.footer {
    border-top: 1px solid #26334D;
    margin-top: 45px;
    padding-top: 20px;
    text-align: center;
    color: #94A3B8;
    font-size: 11px;
    line-height: 1.8;
}

</style>
""", unsafe_allow_html=True)


# =========================================
# API FUNCTIONS
# =========================================

def check_api():
    try:
        response = requests.get(
            f"{API_URL}/health",
            timeout=5
        )
        return response.status_code == 200

    except requests.RequestException:
        return False


def get_prediction(experience):
    try:
        response = requests.post(
            f"{API_URL}/predict",
            json={"years_experience": experience},
            timeout=15
        )

        response.raise_for_status()
        return response.json(), None

    except requests.exceptions.ConnectionError:
        return None, (
            "FastAPI server se connection nahi ho saka. "
            "Backend server check karein."
        )

    except requests.exceptions.Timeout:
        return None, (
            "API response mein timeout ho gaya. "
            "Dobara try karein."
        )

    except requests.exceptions.HTTPError:
        return None, (
            f"API Error: {response.status_code} - {response.text}"
        )

    except (requests.RequestException, ValueError) as error:
        return None, f"Request failed: {error}"


# =========================================
# SESSION STATE
# =========================================

if "prediction_result" not in st.session_state:
    st.session_state["prediction_result"] = None


# =========================================
# SIDEBAR
# =========================================

with st.sidebar:

    render_html("""
        <div class="brand">Salary<span>IQ</span> 💎</div>
        <div class="sidebar-caption">
            AI-Powered Salary Intelligence
        </div>
        <div class="sidebar-label">WORKSPACE</div>
    """)

    if "page_request" in st.session_state:
        st.session_state["navigation"] = st.session_state.pop(
            "page_request"
        )

    page = st.radio(
        "Navigation",
        ["Dashboard", "Salary Predictor", "About Model"],
        key="navigation",
        label_visibility="collapsed"
    )

    st.markdown("---")

    api_status = check_api()

    if api_status:
        st.success("● API Connected")
    else:
        st.error("● API Disconnected")

    render_html("""
        <div class="sidebar-label">PROJECT INFO</div>

        <div style="color:#CBD5E1;font-size:12px;line-height:2.1;">

            <b style="color:#FFFFFF;">Model</b><br>
            Linear Regression<br><br>

            <b style="color:#FFFFFF;">Backend</b><br>
            FastAPI<br><br>

            <b style="color:#FFFFFF;">Frontend</b><br>
            Streamlit<br><br>

            <b style="color:#FFFFFF;">ML Library</b><br>
            Scikit-learn

        </div>
    """)


# =========================================
# DASHBOARD PAGE
# =========================================

if page == "Dashboard":

    render_html("""
        <div class="eyebrow">WELCOME TO SALARYIQ</div>

        <div class="main-heading">
            Salary Intelligence Dashboard
        </div>

        <div class="sub-heading">
            Understand salary predictions through machine learning.
        </div>

        <div class="hero">
            <div class="hero-tag">✦ MACHINE LEARNING POWERED</div>

            <h2>Predict your potential earnings.</h2>

            <p>
                Explore estimated annual salary based on professional
                experience. Our Linear Regression model transforms
                experience data into meaningful salary predictions.
            </p>
        </div>
    """)

    col1, col2, col3 = st.columns(3)

    with col1:
        render_html("""
            <div class="metric-card">
                <div class="metric-label">MODEL TYPE</div>
                <div class="metric-value">Linear ML</div>
                <div class="metric-note">Regression algorithm</div>
            </div>
        """)

    with col2:
        render_html("""
            <div class="metric-card">
                <div class="metric-label">MODEL R² SCORE</div>
                <div class="metric-value">95.09%</div>
                <div class="metric-note">Held-out test set</div>
            </div>
        """)

    with col3:
        render_html("""
            <div class="metric-card">
                <div class="metric-label">CROSS VALIDATION</div>
                <div class="metric-value">97.28%</div>
                <div class="metric-note">5-fold average R²</div>
            </div>
        """)

    render_html("""
        <div class="panel">

            <div class="panel-title">How SalaryIQ Works</div>

            <div class="panel-description">
                A simple machine learning prediction pipeline
            </div>

            <div style="color:#CBD5E1;font-size:13px;line-height:2.2;">

                <b style="color:#A5B4FC;">01 — Input</b><br>
                Enter your years of professional experience.<br>

                <b style="color:#A5B4FC;">02 — Prediction</b><br>
                FastAPI processes your request using the trained model.<br>

                <b style="color:#A5B4FC;">03 — Result</b><br>
                View your estimated annual salary in USD.

            </div>
        </div>
    """)

    if st.button(
        "Explore Salary Predictor →",
        use_container_width=True
    ):
        st.session_state["page_request"] = "Salary Predictor"
        st.rerun()


# =========================================
# SALARY PREDICTOR PAGE
# =========================================

elif page == "Salary Predictor":

    render_html("""
        <div class="eyebrow">AI PREDICTION ENGINE</div>

        <div class="main-heading">Discover Your Salary</div>

        <div class="sub-heading">
            Enter your experience to generate an estimated salary prediction.
        </div>
    """)

    left, right = st.columns(
        [1.15, 0.85],
        gap="large"
    )

    with left:

        render_html("""
            <div class="panel">

                <div class="panel-title">Experience Details</div>

                <div class="panel-description">
                    Provide your professional experience below.
                </div>

            </div>
        """)

        # Live slider: updates immediately
        experience = st.slider(
            "Years of Experience",
            min_value=0.0,
            max_value=50.0,
            value=5.0,
            step=0.1,
            key="experience_slider"
        )

        render_html(f"""
            <div style="
                background:#1E293B;
                padding:15px;
                border-radius:12px;
                border:1px solid #334155;
                margin:10px 0 20px 0;
            ">

                <div style="color:#94A3B8;font-size:11px;">
                    SELECTED EXPERIENCE
                </div>

                <div style="
                    color:#A5B4FC;
                    font-size:27px;
                    font-weight:800;
                ">
                    {experience:.1f} Years
                </div>

            </div>
        """)

        submitted = st.button(
            "✦ Generate Salary Prediction",
            use_container_width=True
        )

        if submitted:

            st.session_state["prediction_result"] = None

            with st.spinner(
                "AI model is analyzing your experience..."
            ):

                result, error = get_prediction(experience)

            if error:
                st.error(error)

            else:
                st.session_state["prediction_result"] = result
                st.success("Salary prediction generated successfully!")

    with right:

        render_html("""
            <div class="panel">

                <div class="panel-title">Prediction Insights</div>

                <div class="panel-description">
                    About this prediction model
                </div>

                <div style="color:#CBD5E1;font-size:13px;line-height:2.1;">

                    <b style="color:#A5B4FC;">Algorithm</b><br>
                    Linear Regression<br>

                    <b style="color:#A5B4FC;">Input Feature</b><br>
                    Years of Experience<br>

                    <b style="color:#A5B4FC;">Output</b><br>
                    Estimated Annual Salary<br>

                    <b style="color:#A5B4FC;">Currency</b><br>
                    USD ($)

                </div>
            </div>
        """)

    # Display prediction
    result = st.session_state.get("prediction_result")

    if result:

        salary = float(result["predicted_salary"])
        years = float(result["years_experience"])
        currency = result.get("currency", "USD")

        render_html(f"""
            <div class="result-card">

                <div class="result-label">
                    ✦ YOUR PREDICTED ANNUAL SALARY
                </div>

                <div class="result-amount">
                    {currency} {salary:,.2f}
                </div>

                <div class="result-note">
                    Estimated salary for {years:.1f} years of experience
                </div>

            </div>
        """)

        st.markdown("")

        a, b = st.columns(2)

        with a:
            render_html(f"""
                <div class="metric-card">

                    <div class="metric-label">EXPERIENCE</div>

                    <div class="metric-value">
                        {years:.1f} Years
                    </div>

                    <div class="metric-note">
                        Your selected input
                    </div>

                </div>
            """)

        with b:
            render_html(f"""
                <div class="metric-card">

                    <div class="metric-label">MONTHLY ESTIMATE</div>

                    <div class="metric-value">
                        {currency} {salary / 12:,.2f}
                    </div>

                    <div class="metric-note">
                        Annual prediction divided by 12
                    </div>

                </div>
            """)

        st.info(
            "Note: This is an educational estimate from a model trained "
            "on synthetic data. It is not a real-world salary benchmark "
            "or job offer."
        )


# =========================================
# ABOUT MODEL PAGE
# =========================================

elif page == "About Model":

    render_html("""
        <div class="eyebrow">BEHIND THE INTELLIGENCE</div>

        <div class="main-heading">About the ML Model</div>

        <div class="sub-heading">
            Understanding the technology powering SalaryIQ.
        </div>

        <div class="hero">

            <div class="hero-tag">LINEAR REGRESSION</div>

            <h2>Simple. Explainable. Predictive.</h2>

            <p>
                SalaryIQ uses a trained Linear Regression model to estimate
                annual salary based on years of experience.
            </p>

        </div>

        <div class="panel">

            <div class="panel-title">Model Equation</div>

            <div class="panel-description">
                Learn how the prediction is calculated.
            </div>

            <div style="
                background:#0B1020;
                padding:20px;
                border-radius:12px;
                color:#A5B4FC;
                font-size:20px;
                font-weight:700;
                text-align:center;
            ">
                Salary = 27,741.56 + (8,814.97 × Experience)
            </div>

        </div>
    """)

    st.markdown("")

    c1, c2 = st.columns(2)

    with c1:
        render_html("""
            <div class="metric-card">

                <div class="metric-label">TEST R² SCORE</div>

                <div class="metric-value">95.09%</div>

                <div class="metric-note">
                    Test dataset performance
                </div>

            </div>
        """)

    with c2:
        render_html("""
            <div class="metric-card">

                <div class="metric-label">MEAN ABSOLUTE ERROR</div>

                <div class="metric-value">$5,597.94</div>

                <div class="metric-note">
                    Test dataset error
                </div>

            </div>
        """)

    render_html("""
        <div class="panel">

            <div class="panel-title">Technology Stack</div>

            <div class="panel-description">
                Tools and technologies used in this project.
            </div>

            <div style="color:#CBD5E1;font-size:13px;line-height:2.2;">
                Python · Scikit-learn · Pandas · NumPy<br>
                FastAPI · Pydantic · Streamlit<br>
                Joblib · Docker · Docker Compose
            </div>

        </div>
    """)

    st.warning(
        "The model was trained on a synthetic educational dataset. "
        "Its evaluation scores do not establish real-world salary "
        "prediction accuracy."
    )


# =========================================
# FOOTER
# =========================================

render_html("""
    <div class="footer">

        SALARYIQ · AI-POWERED SALARY PREDICTION<br>

        Built with Python, Machine Learning, FastAPI & Streamlit

    </div>
""")