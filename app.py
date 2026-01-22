import streamlit as st
import numpy as np
import joblib

# --------------------------------------------------
# Load Model and Scaler
# --------------------------------------------------
model = joblib.load("model/breast_cancer_model.pkl")
scaler = joblib.load("model/scaler.pkl")

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------
st.set_page_config(
    page_title="Breast Cancer Prediction System",
    layout="centered"
)

# --------------------------------------------------
# Title and Description
# --------------------------------------------------
st.title("Breast Cancer Prediction System")
st.write("""
This application predicts whether a breast tumor is **Benign** or **Malignant**
based on selected diagnostic features.

⚠️ **Disclaimer:** This system is strictly for educational purposes and must not
be used as a medical diagnostic tool.
""")

# --------------------------------------------------
# Sidebar Inputs
# --------------------------------------------------
st.sidebar.header("Enter Tumor Features")

radius_mean = st.sidebar.number_input(
    "Radius Mean", min_value=0.0, max_value=50.0, value=14.0
)

texture_mean = st.sidebar.number_input(
    "Texture Mean", min_value=0.0, max_value=50.0, value=19.0
)

perimeter_mean = st.sidebar.number_input(
    "Perimeter Mean", min_value=0.0, max_value=200.0, value=90.0
)

area_mean = st.sidebar.number_input(
    "Area Mean", min_value=0.0, max_value=3000.0, value=650.0
)

smoothness_mean = st.sidebar.number_input(
    "Smoothness Mean", min_value=0.0, max_value=1.0, value=0.10
)

# --------------------------------------------------
# Prediction Logic
# --------------------------------------------------
if st.button("Predict Tumor Type"):
    input_data = np.array([
        [radius_mean, texture_mean, perimeter_mean, area_mean, smoothness_mean]
    ])

    input_scaled = scaler.transform(input_data)
    prediction = model.predict(input_scaled)

    if prediction[0] == 1:
        st.success("🟢 Prediction Result: **Benign Tumor**")
    else:
        st.error("🔴 Prediction Result: **Malignant Tumor**")
