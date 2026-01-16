import streamlit as st
import joblib
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Stage-1: Risk Screening",
    layout="centered"
)

# ---------------------------
# Load CSS for Learn page
# ---------------------------
with open("assets/risk_screening_style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ---------------------------
# Page Config
# ---------------------------
st.set_page_config(
    page_title="Stage-1: Breast Cancer Risk Screening",
    layout="centered"
)

# ---------------------------
# Header
# ---------------------------
st.markdown("""
<h2 style="text-align:center;">🎯 Stage-1: Breast Cancer Risk Screening</h2>
<p style="text-align:center; color:#666;">
Please fill in the details below to calculate your risk score:
</p>
<hr>
""", unsafe_allow_html=True)

# ---------------------------
# Load Model
# ---------------------------
model = joblib.load("models/risk_screening_model.pkl")
scaler = joblib.load("models/risk_screening_scaler.pkl")

# ---------------------------
# Questionnaire
# ---------------------------
col1, col2 = st.columns(2, gap="large")

with col1:
    age_label = st.selectbox(
        "🧓 Age Group",
        ["30-39", "40-49", "50-59", "60-69", "70-79"]
    )
    menopause_label = st.selectbox(
        "🌸 Menopause Status",
        ["Pre-menopause", "Less than 40", "Greater than 40"]
    )

with col2:
    tumor_label = st.selectbox(
        "📏 Tumor Size (cm range)",
        ["0-4", "5-9", "10-14", "15-19", "20-24",
         "25-29", "30-34", "35-39", "40-44"]
    )
    irradiat = st.radio("💡 Radiation Therapy?", ["No", "Yes"], horizontal=True)
    irradiat = 1 if irradiat == "Yes" else 0

st.markdown("<br>", unsafe_allow_html=True)

# Center the button
c1, c2, c3 = st.columns([1, 1, 1])
with c2:
    submitted = st.button("Check Risk Score")

# ---------------------------
# Result (ONLY after click)
# ---------------------------
if submitted:

    # Feature mapping
    age = {"30-39": 1, "40-49": 2, "50-59": 3, "60-69": 4, "70-79": 5}[age_label]
    menopause = {"Pre-menopause": 0, "Less than 40": 1, "Greater than 40": 2}[menopause_label]
    tumor_size = {
        "0-4": 0, "5-9": 1, "10-14": 2, "15-19": 3, "20-24": 4,
        "25-29": 5, "30-34": 6, "35-39": 7, "40-44": 8
    }[tumor_label]

    # Prediction
    X = scaler.transform([[age, menopause, tumor_size, irradiat]])
    prob = model.predict_proba(X)[0][1]
    pct = prob * 100

    # Determine risk class and marker color
    if pct < 30:
        risk_class = "Low Risk"
        marker_color = "#2ecc71"
        marker_left = (pct / 30) * 33.33  # Position within Low section (0-33.33%)
    elif pct < 60:
        risk_class = "Moderate Risk"
        marker_color = "#f39c12"
        marker_left = 33.33 + ((pct - 30) / 30) * 33.33  # Position within Moderate section (33.33-66.66%)
    else:
        risk_class = "High Risk"
        marker_color = "#e74c3c"
        marker_left = 66.66 + ((pct - 60) / 40) * 33.34  # Position within High section (66.66-100%)

    # Clamp to safe bounds
    marker_left = min(max(marker_left, 3), 97)

    # ---------------------------
    # Risk Bar with Sliding Pill Marker
    # ---------------------------
    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
    <style>
    body {{
        margin: 0;
        font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif;
    }}

    .risk-container {{
        width: 100%;
        text-align: center;
        margin-top: 20px;
        padding: 0 10px;
    }}

    .risk-label {{
        font-size: 16px;
        font-weight: 600;
        color: #555;
        margin-bottom: 8px;
    }}

    .risk-percent {{
        font-size: 48px;
        font-weight: 800;
        color: #2c3e50;
        margin-bottom: 8px;
        line-height: 1;
    }}

    .risk-divider {{
        width: 90%;
        height: 1px;
        background-color: #ddd;
        margin: 12px auto 55px;
    }}

    .risk-bar-wrapper {{
        position: relative;
        width: 100%;
        margin: 0 auto;
    }}

    .risk-marker {{
        position: absolute;
        top: -42px;
        left: {marker_left}%;
        transform: translateX(-50%);
        transition: left 0.6s cubic-bezier(0.4, 0, 0.2, 1);
        z-index: 10;
    }}

    .risk-marker-pill {{
        background: {marker_color};
        color: white;
        font-size: 13px;
        font-weight: 700;
        padding: 6px 14px;
        border-radius: 6px;
        white-space: nowrap;
        box-shadow: 0 2px 8px rgba(0,0,0,0.2);
    }}

    .risk-marker-triangle {{
        width: 0;
        height: 0;
        margin: 0 auto;
        border-left: 7px solid transparent;
        border-right: 7px solid transparent;
        border-top: 8px solid {marker_color};
    }}

    .risk-bar {{
        position: relative;
        width: 100%;
        height: 50px;
        display: flex;
        border-radius: 10px;
        overflow: hidden;
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }}

    .low {{
        flex: 1;
        background: linear-gradient(to right, #27ae60,  #2ecc71);
        color: white;
        font-weight: 700;
        font-size: 15px;
        display: flex;
        align-items: center;
        justify-content: center;
    }}

    .moderate {{
        flex: 1;
        background: linear-gradient(to right, #f1c40f, #f39c12);
        color: #000;
        font-weight: 700;
        font-size: 15px;
        display: flex;
        align-items: center;
        justify-content: center;
    }}

    .high {{
        flex: 1;
        background: linear-gradient(to right, #e74c3c, #c0392b);
        color: white;
        font-weight: 700;
        font-size: 15px;
        display: flex;
        align-items: center;
        justify-content: center;
    }}

    @keyframes slideIn {{
        from {{
            opacity: 0;
            transform: translateX(-50%) translateY(-10px);
        }}
        to {{
            opacity: 1;
            transform: translateX(-50%) translateY(0);
        }}
    }}

    .risk-marker {{
        animation: slideIn 0.5s ease-out;
    }}
    </style>
    </head>

    <body>
        <div class="risk-container">
            <div class="risk-label">Risk Probability:</div>
            <div class="risk-percent">{pct:.2f}%</div>
            <div class="risk-divider"></div>

            <div class="risk-bar-wrapper">
                <div class="risk-marker">
                    <div class="risk-marker-pill">{risk_class}</div>
                    <div class="risk-marker-triangle"></div>
                </div>

                <div class="risk-bar">
                    <div class="low">Low</div>
                    <div class="moderate">Moderate</div>
                    <div class="high">High</div>
                </div>
            </div>
        </div>
    </body>
    </html>
    """

    components.html(html, height=220)

    st.markdown('<div class="risk-divider"></div>', unsafe_allow_html=True)

    # ---------------------------
    # Risk Warning
    # ---------------------------

    if pct >= 30:
        st.markdown("""
        <div class="warning-box">
            <span class="warning-icon"></span>
            <span class="warning-text">Proceed to Clinical Evaluation</span>
        </div>
        <div class="btn-center">
            <a class="stage2-btn" href="Clinical_Diagnosis">Go to Stage-2 Diagnosis ➜</a>
        </div>
        """, unsafe_allow_html=True)

