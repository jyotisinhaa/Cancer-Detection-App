import streamlit as st
import joblib
import numpy as np


st.set_page_config(
    page_title="Stage-2: Clinical Diagnosis",
    layout="centered"
)

# ---------------------------
# Page Config
# ---------------------------
st.set_page_config(
    page_title="Stage-2: Clinical Breast Cancer Diagnosis",
    layout="centered"
)


# ---------------------------
# Load CSS for Learn page
# ---------------------------
def load_css(file_name):
    with open(file_name, encoding='utf-8') as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

load_css("assets/clinical_diagnosis_style.css")


# ---------------------------
# Header
# ---------------------------
st.markdown("""
<div class="page-header">
    <h2>🎗️ Stage-2: Clinical Breast Cancer Diagnosis</h2>
    <p>Please enter the diagnostic features below for further evaluation:</p>
</div>
""", unsafe_allow_html=True)


# ---------------------------
# Load Model
# ---------------------------
model = joblib.load("models/clinical_diagnosis_model.pkl")
scaler = joblib.load("models/clinical_diagnosis_scaler.pkl")
FEATURE_ORDER = joblib.load("models/clinical_diagnosis_feature_order.pkl")
# ---------------------------
# Mean Values Section (Collapsible)
# ---------------------------
with st.expander("📊 Mean Values", expanded=True):
    st.markdown(
        '<div class="helper-text"><span class="info-icon">ℹ️</span> <strong>Average measurement values used to assess tumor characteristics.</strong></div>',
        unsafe_allow_html=True)

    col1, col2 = st.columns(2, gap="medium")

    with col1:
        st.markdown('<div class="input-label orange-dot">Radius Mean</div>', unsafe_allow_html=True)
        radius_mean = st.number_input("", key="radius_mean", placeholder="Enter value", label_visibility="collapsed")
        st.markdown('<div class="range-text">✓ Typical benign range: 8.0 - 14.0</div>', unsafe_allow_html=True)

        st.markdown('<div class="input-label orange-dot">Texture Mean</div>', unsafe_allow_html=True)
        texture_mean = st.number_input("", key="texture_mean", placeholder="Enter value",label_visibility="collapsed")
        st.markdown('<div class="range-text">✓ Typical benign range: 10.0 - 20.0</div>', unsafe_allow_html=True)

        st.markdown('<div class="input-label orange-dot">Perimeter Mean</div>', unsafe_allow_html=True)
        perimeter_mean = st.number_input("", key="perimeter_mean", placeholder="Enter value", label_visibility="collapsed")
        st.markdown('<div class="range-text">✓ Typical benign range: 50.0 - 90.0</div>', unsafe_allow_html=True)

        st.markdown('<div class="input-label orange-dot">Area Mean</div>', unsafe_allow_html=True)
        area_mean = st.number_input("", key="area_mean", placeholder="Enter value", label_visibility="collapsed")
        st.markdown('<div class="range-text">✓ Typical benign range: 200.0 - 700.0</div>', unsafe_allow_html=True)

        st.markdown('<div class="input-label pink-dot">Fractal Dimension Mean</div>', unsafe_allow_html=True)
        fractal_dimension_mean = st.number_input("", key="fractal_dimension_mean", placeholder="Enter value",label_visibility="collapsed")
        st.markdown('<div class="range-text">✓ Typical benign range: 0.05 - 0.07</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="input-label cyan-dot">Smoothness Mean</div>', unsafe_allow_html=True)
        smoothness_mean = st.number_input("", key="smoothness_mean", placeholder="Enter value", label_visibility="collapsed")
        st.markdown('<div class="range-text">✓ Typical benign range: 0.07 - 0.10</div>', unsafe_allow_html=True)

        st.markdown('<div class="input-label cyan-dot">Compactness Mean</div>', unsafe_allow_html=True)
        compactness_mean = st.number_input("", key="compactness_mean", placeholder="Enter value", label_visibility="collapsed")
        st.markdown('<div class="range-text">✓ Typical benign range: 0.02 - 0.10</div>', unsafe_allow_html=True)

        st.markdown('<div class="input-label cyan-dot">Concavity Mean</div>', unsafe_allow_html=True)
        concavity_mean = st.number_input("", key="concavity_mean", placeholder="Enter value",label_visibility="collapsed")
        st.markdown('<div class="range-text">✓ Typical benign range: 0.00 - 0.10</div>', unsafe_allow_html=True)

        st.markdown('<div class="input-label pink-dot">Concave Points Mean</div>', unsafe_allow_html=True)
        concave_points_mean = st.number_input("", key="concave_points_mean", placeholder="Enter value",label_visibility="collapsed")
        st.markdown('<div class="range-text">✓ Typical benign range: 0.00 - 0.05</div>', unsafe_allow_html=True)

        st.markdown('<div class="input-label pink-dot">Symmetry Mean</div>', unsafe_allow_html=True)
        symmetry_mean = st.number_input("", key="symmetry_mean", placeholder="Enter value", label_visibility="collapsed")
        st.markdown('<div class="range-text">✓ Typical benign range: 0.15 - 0.20</div>', unsafe_allow_html=True)

# ---------------------------
# Standard Errors Section (Collapsible)
# ---------------------------
with st.expander("🔺 Standard Error (SE)", expanded=False):
    st.markdown(
        '<div class="helper-text"><span class="info-icon">ℹ️</span> <Strong>Standard deviations to measure variability around the mean.</strong> </div>',
        unsafe_allow_html=True)

    col1, col2 = st.columns(2, gap="medium")

    with col1:
        st.markdown('<div class="input-label blue-dot">Radius SE</div>', unsafe_allow_html=True)
        radius_se = st.number_input("", key="radius_se", placeholder="Enter value", label_visibility="collapsed")
        st.markdown('<div class="range-text">✓ Typical benign range: 0.10 - 0.50</div>', unsafe_allow_html=True)

        st.markdown('<div class="input-label blue-dot">Texture SE</div>', unsafe_allow_html=True)
        texture_se = st.number_input("", key="texture_se", placeholder="Enter value", label_visibility="collapsed")
        st.markdown('<div class="range-text">✓ Typical benign range: 0.50 - 1.50</div>', unsafe_allow_html=True)

        st.markdown('<div class="input-label orange-dot">Perimeter SE</div>', unsafe_allow_html=True)
        perimeter_se = st.number_input("", key="perimeter_se", placeholder="Enter value", label_visibility="collapsed")
        st.markdown('<div class="range-text">✓ Typical benign range: 1.0 - 4.0</div>', unsafe_allow_html=True)

        st.markdown('<div class="input-label orange-dot">Area SE</div>', unsafe_allow_html=True)
        area_se = st.number_input("", key="area_se", placeholder="Enter value", label_visibility="collapsed")
        st.markdown('<div class="range-text">✓ Typical benign range: 10.0 - 40.0</div>', unsafe_allow_html=True)

        st.markdown('<div class="input-label blue-dot">Fractal Dimension SE</div>', unsafe_allow_html=True)
        fractal_dimension_se = st.number_input("", key="fractal_dimension_se", placeholder="Enter value", label_visibility="collapsed")
        st.markdown('<div class="range-text">✓ Typical benign range: 0.001 - 0.008</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="input-label blue-dot">Smoothness SE</div>', unsafe_allow_html=True)
        smoothness_se = st.number_input("", key="smoothness_se", placeholder="Enter value", label_visibility="collapsed")
        st.markdown('<div class="range-text">✓ Typical benign range: 0.002 - 0.010</div>', unsafe_allow_html=True)

        st.markdown('<div class="input-label blue-dot">Compactness SE</div>', unsafe_allow_html=True)
        compactness_se = st.number_input("", key="compactness_se", placeholder="Enter value", label_visibility="collapsed")
        st.markdown('<div class="range-text">✓ Typical benign range: 0.005 - 0.040</div>', unsafe_allow_html=True)

        st.markdown('<div class="input-label blue-dot">Concavity SE</div>', unsafe_allow_html=True)
        concavity_se = st.number_input("", key="concavity_se", placeholder="Enter value", label_visibility="collapsed")
        st.markdown('<div class="range-text">✓ Typical benign range: 0.005 - 0.050</div>', unsafe_allow_html=True)

        st.markdown('<div class="input-label blue-dot">Concave Points SE</div>', unsafe_allow_html=True)
        concave_points_se = st.number_input("", key="concave_points_se", placeholder="Enter value",                        label_visibility="collapsed")
        st.markdown('<div class="range-text">✓ Typical benign range: 0.002 - 0.020</div>', unsafe_allow_html=True)

        st.markdown('<div class="input-label blue-dot">Symmetry SE</div>', unsafe_allow_html=True)
        symmetry_se = st.number_input("", key="symmetry_se", placeholder="Enter value", label_visibility="collapsed")
        st.markdown('<div class="range-text">✓ Typical benign range: 0.010 - 0.030</div>', unsafe_allow_html=True)


# ---------------------------
# Worst Values Section (Collapsible)
# ---------------------------
with st.expander("⚠️ Worst Values", expanded=False):
    st.markdown(
        '<div class="helper-text-red"><span class="info-icon-red">⚠</span> <strong>Highest (worst) measurement values recorded.</strong></div>',
        unsafe_allow_html=True)

    col1, col2 = st.columns(2, gap="medium")

    with col1:
        st.markdown('<div class="input-label blue-dot">Radius Worst</div>', unsafe_allow_html=True)
        radius_worst = st.number_input("", key="radius_worst", placeholder="Enter value", label_visibility="collapsed")
        st.markdown('<div class="range-text">✓ Typical benign range: 9.0 - 17.0</div>', unsafe_allow_html=True)

        st.markdown('<div class="input-label blue-dot">Texture Worst</div>', unsafe_allow_html=True)
        texture_worst = st.number_input("", key="texture_worst", placeholder="Enter value", label_visibility="collapsed")
        st.markdown('<div class="range-text">✓ Typical benign range: 12.0 - 30.0</div>', unsafe_allow_html=True)

        st.markdown('<div class="input-label orange-dot">Perimeter Worst</div>', unsafe_allow_html=True)
        perimeter_worst = st.number_input("", key="perimeter_worst", placeholder="Enter value", label_visibility="collapsed")
        st.markdown('<div class="range-text">✓ Typical benign range: 60.0 - 120.0</div>', unsafe_allow_html=True)

        st.markdown('<div class="input-label orange-dot">Area Worst</div>', unsafe_allow_html=True)
        area_worst = st.number_input("", key="area_worst", placeholder="Enter value", label_visibility="collapsed")
        st.markdown('<div class="range-text">✓ Typical benign range: 250.0 - 900.0</div>', unsafe_allow_html=True)

        st.markdown('<div class="input-label blue-dot">Fractal Dimension Worst</div>', unsafe_allow_html=True)
        fractal_dimension_worst = st.number_input("", key="fractal_dimension_worst", placeholder="Enter value", label_visibility="collapsed")
        st.markdown('<div class="range-text">✓ Typical benign range: 0.06 - 0.10</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="input-label blue-dot">Smoothness Worst</div>', unsafe_allow_html=True)
        smoothness_worst= st.number_input("", key="smoothness_worst", placeholder="Enter value", label_visibility="collapsed")
        st.markdown('<div class="range-text">✓ Typical benign range: 0.09 - 0.15</div>', unsafe_allow_html=True)

        st.markdown('<div class="input-label blue-dot">Compactness Worst</div>', unsafe_allow_html=True)
        compactness_worst = st.number_input("", key="compactness_worst", placeholder="Enter value", label_visibility="collapsed")
        st.markdown('<div class="range-text">✓ Typical benign range: 0.05 - 0.30</div>', unsafe_allow_html=True)

        st.markdown('<div class="input-label blue-dot">Concavity Worst</div>', unsafe_allow_html=True)
        concavity_worst = st.number_input("", key="concavity_worst", placeholder="Enter value", label_visibility="collapsed")
        st.markdown('<div class="range-text">✓ Typical benign range: 0.00 - 0.35</div>', unsafe_allow_html=True)

        st.markdown('<div class="input-label blue-dot">Concave Points Worst</div>', unsafe_allow_html=True)
        concave_points_worst = st.number_input("", key="concave_points_worst", placeholder="Enter value", label_visibility="collapsed")
        st.markdown('<div class="range-text">✓ Typical benign range: 0.00 - 0.10</div>', unsafe_allow_html=True)

        st.markdown('<div class="input-label blue-dot">Symmetry Worst</div>', unsafe_allow_html=True)
        symmetry_worst = st.number_input("", key="symmetry_worst", placeholder="Enter value", label_visibility="collapsed")
        st.markdown('<div class="range-text">✓ Typical benign range: 0.20 - 0.35</div>', unsafe_allow_html=True)




# ---------------------------
# Submit Buttons
# ---------------------------
st.markdown("<br>", unsafe_allow_html=True)
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    submitted = st.button("Submit for Diagnosis", use_container_width=True, key="submit_btn")

# ---------------------------
# Result Processing
# ---------------------------
if submitted:
    input_dict = {
        "radius_mean": radius_mean,
        "texture_mean": texture_mean,
        "perimeter_mean": perimeter_mean,
        "area_mean": area_mean,
        "smoothness_mean": smoothness_mean,
        "compactness_mean": compactness_mean,
        "concavity_mean": concavity_mean,
        "concave_points_mean": concave_points_mean,
        "symmetry_mean": symmetry_mean,
        "fractal_dimension_mean": fractal_dimension_mean,

        "radius_se": radius_se,
        "texture_se": texture_se,
        "perimeter_se": perimeter_se,
        "area_se": area_se,
        "smoothness_se": smoothness_se,
        "compactness_se": compactness_se,
        "concavity_se": concavity_se,
        "concave_points_se": concave_points_se,
        "symmetry_se": symmetry_se,
        "fractal_dimension_se": fractal_dimension_se,

        "radius_worst": radius_worst,
        "texture_worst": texture_worst,
        "perimeter_worst": perimeter_worst,
        "area_worst": area_worst,
        "smoothness_worst": smoothness_worst,
        "compactness_worst": compactness_worst,
        "concavity_worst": concavity_worst,
        "concave_points_worst": concave_points_worst,
        "symmetry_worst": symmetry_worst,
        "fractal_dimension_worst": fractal_dimension_worst,
    }

    X_input = np.array([[input_dict[f] for f in FEATURE_ORDER]])

    # Check if most fields are empty (0 or default value)
    non_zero_count = np.count_nonzero(X_input)
    total_fields = X_input.size

    if non_zero_count < total_fields * 0.5:  # Less than 50% filled
        st.markdown("""
           <div style="background: #fff3cd; border: 2px solid #ffc107; border-radius: 12px; padding: 20px; margin: 20px 0; text-align: center;">
               <div style="font-size: 36px; margin-bottom: 10px;">⚠️</div>
               <div style="font-size: 18px; font-weight: 700; color: #856404; margin-bottom: 8px;">Incomplete Data</div>
               <div style="font-size: 14px; color: #856404;">
                   Please fill in all diagnostic measurements for accurate diagnosis.<br>
                   Currently only <strong>{}/{}</strong> fields are filled.
               </div>
           </div>
           """.format(non_zero_count, total_fields), unsafe_allow_html=True)
    else:
        # Proceed with prediction
        X_scaled = scaler.transform(X_input)
        prediction = model.predict(X_scaled)[0]
        probability = model.predict_proba(X_scaled)[0]

        # Debug: Show raw probability scores
        benign_prob = probability[0]
        malignant_prob = probability[1]

        if prediction == 1:
            st.markdown(f"""
            <div style="background: #ffffff; border-radius: 15px; padding: 30px; margin: 30px auto; max-width: 600px; box-shadow: 0 6px 20px rgba(0, 0, 0, 0.12); border: 1px solid #e8e8e8;">
                <div style="text-align: center; padding: 25px; border-radius: 12px; background: linear-gradient(135deg, #ffebee 0%, #ffcdd2 100%); border: 2px solid #ef5350;">
                    <div style="font-size: 48px; margin-bottom: 15px;">⚠️</div>
                    <div style="font-size: 28px; font-weight: 800; margin-bottom: 10px; color: #c62828;">Malignant Diagnosis</div>
                    <div style="font-size: 18px; font-weight: 600; margin-bottom: 15px; opacity: 0.9; color: #d32f2f;">Confidence: {probability[1] * 100:.2f}%</div>
                    <div style="font-size: 15px; line-height: 1.6; opacity: 0.85; color: #b71c1c;">This result indicates a high likelihood of malignancy based on clinical features. Please consult an oncologist or qualified healthcare professional for confirmation and further evaluation.</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div style="background: #ffffff; border-radius: 15px; padding: 30px; margin: 30px auto; max-width: 600px; box-shadow: 0 6px 20px rgba(0, 0, 0, 0.12); border: 1px solid #e8e8e8;">
                <div style="text-align: center; padding: 25px; border-radius: 12px; background: linear-gradient(135deg, #e8f5e9 0%, #c8e6c9 100%); border: 2px solid #66bb6a;">
                    <div style="font-size: 48px; margin-bottom: 15px;">✅</div>
                    <div style="font-size: 28px; font-weight: 800; margin-bottom: 10px; color: #2e7d32;">Benign Diagnosis</div>
                    <div style="font-size: 18px; font-weight: 600; margin-bottom: 15px; opacity: 0.9; color: #388e3c;">Confidence: {probability[0] * 100:.2f}%</div>
                    <div style="font-size: 15px; line-height: 1.6; opacity: 0.85; color: #1b5e20;">This result suggests a low likelihood of malignancy.Continue regular screening and follow your physician’s advice.</div>
                </div>
            </div>
            """, unsafe_allow_html=True)