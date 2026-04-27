# ArogyaMitra AI - Presentation Blueprint
**Solution Challenge 2026 India**

---

## Slide 1: Title Slide
**ArogyaMitra AI**  
*Health-Friend AI: Vernacular, Multimodal Healthcare Triage Assistant*  
**Theme:** Google Build with AI - Solution Challenge 2026 India

---

## Slide 2: Team Details
- **Team Name:** InnovateIndia AI
- **Team Leader Name:** [Your Name]
- **Problem Statement:** Rural and semi-urban populations in India lack accessible, preliminary healthcare guidance due to severe doctor shortages and language barriers. This leads to delayed treatments for critical issues and overcrowded tertiary hospitals for minor ailments.

---

## Slide 3: Brief About Your Solution
**ArogyaMitra AI** is a vernacular, multimodal healthcare triage platform powered by Google Gemini and deployed on Google Cloud. 

It acts as an accessible first point of contact for patients. Users can speak their symptoms in local Indian languages or upload images (e.g., a skin rash or an old handwritten prescription). The system uses **Gemini 1.5 Pro Vision** to analyze the inputs, provides an easy-to-understand preliminary assessment in the user's native language, and directs them to the nearest public health facility based on the severity of the symptoms.

---

## Slide 4: Opportunities
- **How different is it from any of the other existing ideas?**  
  Unlike standard symptom checkers (like WebMD) which require English literacy and medical vocabulary, ArogyaMitra is voice-first and vernacular. It uses Multimodal AI (vision + text) so users can just point their camera at a problem rather than trying to explain it.
- **How will it be able to solve the problem?**  
  It bridges the doctor-patient ratio gap by handling preliminary triage. It prevents unnecessary hospital visits for minor ailments (advising OTC or home care) while acting as an early warning system for severe issues, guiding patients to immediate care.
- **USP of the proposed solution:**  
  Zero-typing UI, native language processing, seamless integration of Gemini Vision for physical symptom analysis, and localized routing to Indian Primary Health Centres (PHCs).

---

## Slide 5: Features Offered
1. **Multilingual Voice Assistant:** Speech-to-text in 10+ Indian languages using GCP Speech API, processed by Gemini Pro.
2. **Multimodal Symptom Analysis:** Upload photos of wounds, rashes, or medical reports; analyzed by Gemini 1.5 Pro.
3. **Medical Document OCR:** Extracts data from messy, handwritten past prescriptions to build patient history.
4. **Intelligent Triage Engine:** Classifies cases into Safe, Observe, or Urgent.
5. **Smart Routing:** Integrates with Google Maps API to locate the nearest PHC or pharmacy.

---

## Slide 6: Process Flow Diagram
*(Insert this Mermaid flowchart into your presentation)*

```mermaid
graph TD
    A[User Speaks/Uploads Image in App] --> B(GCP Cloud Run Backend)
    B --> C{Data Type?}
    C -->|Voice| D[GCP Speech-to-Text API]
    C -->|Image/Text| E[Google Gemini Pro Vision API]
    D --> E
    E --> F[AI Triage & Classification]
    F --> G[(GCP Cloud SQL - Save History)]
    F --> H[Google Maps API - Find Clinic]
    H --> I[Generate Vernacular Response]
    I --> J[Output to User via Text/Audio]
```

---

## Slide 7: Wireframes / Mock Diagrams
1. **Screen 1 (Home):** A large microphone button in the center. Text: "आपकी तबीयत कैसी है?" (How are you feeling?). An "Upload Photo" icon.
2. **Screen 2 (Processing):** Simple Google-colored loading animation.
3. **Screen 3 (Result):** 
   - **AI Assessment:** "Based on the image, this appears to be a mild fungal infection." (In Hindi/local language).
   - **Action:** "Please visit the local pharmacy."
   - **Map Card:** Shows Google Map snippet of nearest medical store.

---

## Slide 8: Architecture Diagram
*(Insert this Mermaid flowchart into your presentation)*

```mermaid
graph LR
    subgraph Client
        UI[Flutter App / Streamlit Web UI]
    end
    
    subgraph Google Cloud Platform
        API[API Gateway]
        Run[Cloud Run - FastAPI Backend]
        Storage[(Cloud Storage)]
        DB[(Cloud SQL - PostgreSQL)]
    end
    
    subgraph Google AI
        Gemini[Vertex AI / Gemini 1.5 Pro]
    end
    
    subgraph External APIs
        Maps[Google Maps API]
    end
    
    UI --> API
    API --> Run
    Run --> Gemini
    Run --> Storage
    Run --> DB
    Run --> Maps
```

---

## Slide 9: Technologies Used
- **Cloud Deployment:** Google Cloud Platform (Cloud Run, Cloud Build)
- **Google AI Models:** Vertex AI, Gemini 1.5 Pro (Text & Multimodal)
- **Backend:** Python, FastAPI, LangChain
- **Frontend:** Flutter / Dart (Mobile) & Streamlit (Web Prototype)
- **Database & Storage:** Google Cloud SQL (PostgreSQL), Google Cloud Storage, Firebase Auth
- **APIs:** Google Maps API, Google Cloud Translation / Speech-to-Text

---

## Slide 10: Estimated Implementation Cost
**Cost to run MVP (First 1,000 users): Effectively $0 (Leveraging GCP Free Tier)**
- **Cloud Run:** First 2 million requests/month free.
- **Cloud Storage:** 5GB standard storage free.
- **Vertex AI (Gemini):** Free tier available for prototype development.
- **Maps API:** $200 free monthly credit (covers ~28,000 map loads).
- **Scale estimate:** For 10,000 monthly active users post-MVP, approx. $15 - $25/month.

---

## Slide 11: Snapshots of the MVP
*(Insert screenshots of the running Streamlit app here. It features a clean UI where users can type/upload images and receive triage responses.)*

---

## Slide 12: Additional Details / Future Development
- **ABHA Integration:** Integrating with the Ayushman Bharat Health Account (India's digital health ID) to push records directly to the government database.
- **Edge AI / Offline Mode:** Deploying smaller, quantized versions of Gemini Nano directly onto Android devices to work without internet access.
- **WhatsApp Bot Integration:** Making the service accessible via a WhatsApp number to bypass the need for app installation completely.

---

## Slide 13: Links
- **GitHub:** https://github.com/[yourusername]/ArogyaMitra-BuildWithAI
- **Video:** [YouTube Link]
- **MVP/Live Prototype:** [Google Cloud Run URL]
