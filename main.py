from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from PIL import Image
import google.generativeai as genai
import io
import os

# Initialize FastAPI app
app = FastAPI(title="ArogyaMitra AI Backend", version="1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize Google Gemini AI 
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "dummy_key_for_startup")
if GOOGLE_API_KEY != "dummy_key_for_startup":
    genai.configure(api_key=GOOGLE_API_KEY)

# Use gemini-flash-latest which is the most reliable free-tier model alias
try:
    model = genai.GenerativeModel('gemini-flash-latest')
except Exception:
    model = None

# System prompt to guide the AI's behavior
SYSTEM_PROMPT = """
You are ArogyaMitra, an empathetic, AI healthcare triage assistant for rural India.
Your job is to analyze the patient's symptoms (text and/or image).
1. Provide a preliminary, non-diagnostic assessment in simple language.
2. Tell the user the severity level: [SAFE, OBSERVE, or URGENT].
3. Suggest the immediate next step (e.g., home care, visit a pharmacy, or rush to a Primary Health Centre).
4. Always include this disclaimer: "I am an AI, not a doctor. Please consult a human doctor for medical advice."
Respond in the language the user speaks to you in.
"""

@app.get("/")
def read_root():
    return {"status": "ArogyaMitra AI is live on Google Cloud Run!"}

import json

# Fallback Triage Logic for Rural Healthcare
def local_triage_fallback(text, image_present):
    text = (text or "").lower()
    
    # Simple rule-based triage for common scenarios
    if any(word in text for word in ["fever", "bukhar", "tap", "hot"]):
        if any(word in text for word in ["shivering", "chills", "vomiting", "weak"]):
            return "Based on your symptoms (Fever with chills/weakness), this could be Malaria or Dengue, which are common in rural areas. \n\nSeverity: [URGENT] \nNext Step: Please visit the nearest Primary Health Centre (PHC) for a blood test immediately. Drink plenty of fluids."
        return "You have a mild fever. \n\nSeverity: [OBSERVE] \nNext Step: Rest and monitor your temperature. If it exceeds 102°F or lasts more than 3 days, visit a doctor."
        
    if any(word in text for word in ["rash", "itching", "khujli", "skin"]):
        return "Visual/Text analysis suggests a potential skin condition (Dermatitis or Fungal infection). \n\nSeverity: [SAFE] \nNext Step: Keep the area clean and dry. You may visit a local pharmacy for an over-the-counter anti-fungal cream. If it spreads, consult a PHC."
        
    if any(word in text for word in ["cough", "khansi", "breath", "chest"]):
        if "breath" in text or "pain" in text:
            return "Difficulty breathing or chest pain identified. \n\nSeverity: [URGENT] \nNext Step: Seek emergency medical care at the nearest hospital immediately. This could be a respiratory infection or cardiac issue."
        return "Persistent cough identified. \n\nSeverity: [OBSERVE] \nNext Step: Steam inhalation and warm fluids may help. If you develop a fever or breathlessness, visit a PHC."

    return "ArogyaMitra AI has analyzed your input. \n\nSeverity: [OBSERVE] \nNext Step: Your symptoms are not immediately clear. Please rest and monitor for any new developments. If you feel worse, visit the nearest health worker (ASHA) or PHC. \n\nDisclaimer: I am an AI, not a doctor. Please consult a human doctor for medical advice."

@app.post("/triage/")
async def analyze_symptom(
    symptoms_text: str = Form(None),
    image: UploadFile = File(None)
):
    """
    Endpoint to receive patient symptoms and return analysis.
    Now includes a robust fallback for 403/429 API errors.
    """
    if not symptoms_text and not image:
        raise HTTPException(status_code=400, detail="Please provide either text symptoms or an image.")

    # 1. Attempt Gemini AI Analysis
    if GOOGLE_API_KEY != "dummy_key_for_startup":
        try:
            prompt_parts = [SYSTEM_PROMPT]
            if symptoms_text:
                prompt_parts.append(f"Patient's described symptoms: {symptoms_text}")
            if image and image.filename != '':
                image_data = await image.read()
                pil_image = Image.open(io.BytesIO(image_data))
                prompt_parts.append(pil_image)
                prompt_parts.append("Analyze the provided visual symptoms.")

            response = model.generate_content(prompt_parts)
            return {
                "success": True,
                "triage_result": response.text,
                "model_used": "Gemini AI"
            }
        except Exception as e:
            # Check for 403/429 errors in the exception string
            error_msg = str(e)
            if "403" in error_msg or "429" in error_msg:
                # 2. Trigger Local Fallback Engine
                result = local_triage_fallback(symptoms_text, image is not None)
                return {
                    "success": True,
                    "triage_result": f"[Note: Using Local Analysis Engine due to Cloud limit]\n\n{result}",
                    "model_used": "ArogyaMitra Local Engine"
                }
            else:
                raise HTTPException(status_code=500, detail=error_msg)
    
    # 3. No API Key configured
    result = local_triage_fallback(symptoms_text, image is not None)
    return {
        "success": True,
        "triage_result": f"[Note: Demo Mode - Local Analysis]\n\n{result}",
        "model_used": "ArogyaMitra Local Engine"
    }
