import streamlit as st
import requests

# Constants
API_URL = "http://localhost:8080/triage/"

st.set_page_config(page_title="ArogyaMitra AI", page_icon="🏥", layout="centered")

st.title("🏥 ArogyaMitra AI")
st.subheader("Your Vernacular, Multimodal Healthcare Triage Assistant")

st.markdown("""
Welcome to **ArogyaMitra AI**! Tell us how you are feeling or upload a photo of your symptoms (like a skin rash or a prescription). 
We use Google's advanced Gemini AI to provide a preliminary assessment and guide you on the next steps.
""")

# Input form
with st.form("triage_form", clear_on_submit=False):
    symptoms = st.text_area("Describe your symptoms (in English, Hindi, Tamil, etc.):", placeholder="मुझे कल रात से बुखार है और सिर दर्द हो रहा है...")
    image_file = st.file_uploader("Upload an image of your symptom or medical report (Optional)", type=["jpg", "jpeg", "png"])
    
    submit = st.form_submit_button("Analyze Symptoms")

if submit:
    if not symptoms and not image_file:
        st.warning("Please describe your symptoms or upload an image.")
    else:
        with st.spinner("ArogyaMitra AI is analyzing your symptoms..."):
            try:
                # Prepare data for multipart/form-data request
                data = {}
                if symptoms:
                    data["symptoms_text"] = symptoms
                
                files = {}
                if image_file:
                    files["image"] = (image_file.name, image_file.getvalue(), image_file.type)
                
                response = requests.post(API_URL, data=data, files=files if files else None)
                
                if response.status_code == 200:
                    result = response.json()
                    if result.get("success"):
                        st.success("Analysis Complete!")
                        st.markdown("### 🩺 AI Triage Result:")
                        st.write(result["triage_result"])
                    else:
                        st.error(result.get("triage_result", "Failed to analyze."))
                else:
                    st.error(f"Error connecting to backend: {response.text}")
            except Exception as e:
                st.error(f"An error occurred: {e}")

st.markdown("---")
st.caption("Disclaimer: ArogyaMitra is an AI assistant, not a doctor. Please consult a qualified medical professional for serious health concerns.")