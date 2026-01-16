import streamlit as st
import base64

# ---------------------------
# Page config
# ---------------------------
st.set_page_config(page_title="BreastPath Pro", layout="centered")

# ---------------------------
# Load CSS
# ---------------------------
with open("assets/breast_path_pro_style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ---------------------------
# Load images as base64
# ---------------------------
def load_image_base64(path):
    with open(path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode()

learn_img = load_image_base64("images/download.jpg")
risk_img = load_image_base64("images/ScoreCard.png")
awareness_img = load_image_base64("images/awareness.png")

# ---------------------------
# Title
# ---------------------------
st.markdown("""
<h1 class="main-title">
BreastPath Pro
</h1>
""", unsafe_allow_html=True)


st.markdown("""
<p class="subtitle-text">
An AI-assisted tool to help assess breast cancer risk and promote early awareness<br> Learn about breast health or get a personalized risk score in minutes</br>
<span class="highlight-text">
Guiding users through awareness, screening, and clinical evaluation pathways
</span>
</p>
""", unsafe_allow_html=True)

# ---------------------------
# CTA Cards
# ---------------------------
st.markdown(f"""
<div class="cta-container">

  <!-- Learn Card -->
  <a href="Breast_Cancer_Awareness" target="_self" style="text-decoration: none;">
      <div class="cta-card">
          <img src="data:image/jpeg;base64,{learn_img}" />
          <div class="cta-text learn">Learn</div>
      </div>
  </a>

  <!-- Risk Score Card -->
  <a href="Risk_Screening" target="_self" style="text-decoration: none;">
      <div class="cta-card">
          <img src="data:image/png;base64,{risk_img}" />
          <div class="cta-text risk">Get Your Risk Score</div>
      </div>
  </a>

</div>

<!-- Bottom Image -->
<div class="bottom-image-container">
    <img src="data:image/png;base64,{awareness_img}" class="bottom-image"/>
</div>
""", unsafe_allow_html=True)


