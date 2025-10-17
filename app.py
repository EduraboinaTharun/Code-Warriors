import streamlit as st
from utils.api_client import analyze_text

st.title("💊 AI Medical Prescription Verifier")

user_input = st.text_area("Enter prescription text:")
age = st.number_input("Patient Age", min_value=1, max_value=120, value=40)

if st.button("Analyze"):
    with st.spinner("Analyzing..."):
        result = analyze_text(user_input, age)
    st.subheader("Extracted Drug Info")
    st.json(result["extracted"])
    st.subheader("Potential Interactions")
    st.json(result["interactions"])
    st.subheader("Dosage Recommendations")
    st.json(result["dosages"])
    st.subheader("Alternative Medications")
    st.json(result["alternatives"])
