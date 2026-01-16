import streamlit as st
import base64
from PIL import Image


st.set_page_config(
    page_title="Breast Cancer Awareness",
    layout="centered"
)


# ---------------------------
# Load CSS for Learn page
# ---------------------------
with open("assets/app.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)



# ---------------------------
# Page Title
# ---------------------------
st.header("📹 Self-Exam Video: Breast Cancer Awareness")


st.markdown("""
<div class="intro-text">
<p>Early detection can save lives. Knowing the symptoms and performing regular <b>self-exams</b>
can help detect breast cancer <b> at an early stage</b>.</p>
</div>
""", unsafe_allow_html=True)


# ---------------------------
# Load local image as base64
# ---------------------------
def load_image_base64(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()

circle_image = load_image_base64("images/tap_button.jpg")  # your local image
# ---------------------------
# Video URL
# ---------------------------
video_url = "https://youtu.be/-ygucOBbKJA?si=odATRyQMC2vLi0DY"

st.markdown(f"""
<div class="play-button-container">
    <a href="{video_url}" target="_blank">
        <div class="play-button">
            <img src="data:image/png;base64,{circle_image}" class="circle-img"/>
        </div>
    </a>
</div>
""", unsafe_allow_html=True)
#  -------------------------------------
 # TAP TO START VIDEO TEXT
# ------------------------------------

st.markdown("""
<div class="tap-hand">
    <p><b>Tap to play the video</b></p>
</div>
""", unsafe_allow_html=True)


# ---------------------------
# Symptom Section and Image
# ---------------------------
st.markdown('<div class="symptom-section">', unsafe_allow_html=True)
col1, col2 = st.columns([1, 2], gap="large")  # text | image

with col1:
    st.markdown("""
    <div class="symptom-text">
        <h2>Symptoms</h2>
        <ul>
            <li>Lump in the breast or underarm</li>
            <li>Change in the breast shape or skin</li>
            <li>Dimpling or puckering of the skin</li>
            <li>Nipple discharge or pain</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.image(
        "images/signs.png",
        width=550
    )
st.markdown('</div>', unsafe_allow_html=True)

# ---------------------------
# Image below symptom text
# ---------------------------
img = Image.open("images/self-exam.jpg")
img = img.resize((650, 300))  # width=200px, height=300px
# st.image(img)

st.markdown("""
<div style="padding-top:80px;">
</div>
""", unsafe_allow_html=True)
st.image(img)
#-------------------------------
 # Warning Text
 #-----------------------------
st.markdown("""
<div class="alert-box">
⚠️ <strong>If you notice a lump</strong>, nipple discharge, skin dimpling,
persistent pain, or any unusual change in your breast,
<strong>consult a doctor immediately.</strong>
</div>
""", unsafe_allow_html=True)

# --------------------------------
# Check your risk score
#---------------------------------
st.markdown("""
<div class="risk-score-button">
    <a href="Risk_Screening" target="_self">
        Check Your Risk Score →
    </a>
</div>
""", unsafe_allow_html=True)




