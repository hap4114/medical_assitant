"""
MediAssist AI — Version 3 (Agentic)
=====================================
True agentic AI with:
- Patient profiling & memory across conversation
- Multi-step chain-of-thought reasoning
- Proactive risk alerts
- Tool use: fasting calculator, medication timers, surgery prep timeline
- Structured checklists & action plans
- Confidence scoring
- Follow-up question chains
- Doctor/specialist suggestions by surgery type
- Emergency center guidance
"""

import os, hashlib, json
from datetime import datetime, timedelta
from dotenv import load_dotenv
load_dotenv()

import streamlit as st

st.set_page_config(page_title="MediAssist AI", page_icon="🏥", layout="wide", initial_sidebar_state="expanded")

st.html("""
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;400;500;600;700&family=DM+Serif+Display&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box;margin:0;padding:0}
.stApp{background:linear-gradient(135deg,#080f1a 0%,#0f1f35 60%,#080f1a 100%);font-family:'DM Sans',sans-serif;}
#MainMenu,footer,header{visibility:hidden}.stDeployButton{display:none}
[data-testid="stSidebar"]{background:#080f1a !important;border-right:1px solid rgba(56,189,248,0.1)}
[data-testid="stSidebar"] *{color:#f1f5f9 !important}

/* Header */
.hero{text-align:center;padding:2rem 0 0.5rem}
.hero-title{font-family:'DM Serif Display',serif;font-size:2.6rem;color:#f0f9ff;letter-spacing:-0.5px}
.hero-sub{color:#64748b;font-size:0.95rem;margin-top:0.3rem}
.agent-pill{display:inline-block;background:rgba(14,165,233,0.12);border:1px solid rgba(14,165,233,0.35);color:#38bdf8;padding:3px 14px;border-radius:20px;font-size:0.75rem;font-weight:600;margin-top:6px}

/* Profile card */
.profile-card{background:rgba(14,165,233,0.07);border:1px solid rgba(14,165,233,0.2);border-radius:14px;padding:12px 16px;margin:10px 0;font-size:0.82rem;color:#94a3b8}
.profile-card strong{color:#38bdf8}

/* Chat */
.chat-wrap{max-width:860px;margin:0 auto;padding:0.5rem 0 5rem}
.msg-u{display:flex;justify-content:flex-end;margin:0.8rem 0;animation:fr 0.25s ease}
.msg-a{display:flex;justify-content:flex-start;margin:0.8rem 0;gap:10px;animation:fl 0.25s ease}
@keyframes fr{from{opacity:0;transform:translateX(16px)}to{opacity:1;transform:translateX(0)}}
@keyframes fl{from{opacity:0;transform:translateX(-16px)}to{opacity:1;transform:translateX(0)}}
.bub-u{background:linear-gradient(135deg,#0ea5e9,#2563eb);color:#fff;padding:12px 18px;border-radius:20px 20px 4px 20px;max-width:72%;font-size:0.93rem;line-height:1.5;box-shadow:0 4px 14px rgba(14,165,233,0.25)}
.bub-a{background:#0f1f35;border:1px solid rgba(56,189,248,0.12);color:#e2e8f0;padding:14px 20px;border-radius:20px 20px 20px 4px;max-width:82%;font-size:0.93rem;line-height:1.65;box-shadow:0 4px 14px rgba(0,0,0,0.3)}
.avatar{width:34px;height:34px;background:linear-gradient(135deg,#0ea5e9,#6366f1);border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:1rem;flex-shrink:0;margin-top:3px}
.agent-lbl{font-size:0.68rem;color:#38bdf8;font-weight:700;text-transform:uppercase;letter-spacing:0.8px;margin-bottom:4px}

/* Reasoning block */
.reasoning{background:rgba(99,102,241,0.06);border-left:3px solid rgba(99,102,241,0.4);border-radius:0 8px 8px 0;padding:8px 12px;margin-bottom:10px;font-size:0.8rem;color:#94a3b8;font-style:italic}
.reasoning strong{color:#a5b4fc;font-style:normal}

/* Alert box */
.alert-box{background:rgba(239,68,68,0.08);border:1px solid rgba(239,68,68,0.3);border-radius:10px;padding:10px 14px;margin-top:10px;font-size:0.82rem;color:#fca5a5}
.alert-box strong{color:#f87171}

/* Checklist */
.checklist{background:rgba(16,185,129,0.06);border:1px solid rgba(16,185,129,0.2);border-radius:10px;padding:12px 16px;margin-top:10px}
.checklist-title{color:#34d399;font-weight:700;font-size:0.82rem;text-transform:uppercase;letter-spacing:0.6px;margin-bottom:8px}
.checklist li{color:#a7f3d0;font-size:0.85rem;margin:4px 0;list-style:none;padding-left:4px}
.checklist li::before{content:"☐ ";color:#34d399}

/* Tool output */
.tool-out{background:rgba(245,158,11,0.07);border:1px solid rgba(245,158,11,0.25);border-radius:10px;padding:10px 14px;margin-top:8px;font-size:0.83rem;color:#fde68a}
.tool-out strong{color:#fbbf24}

/* Doctor card */
.doc-card{background:rgba(139,92,246,0.07);border:1px solid rgba(139,92,246,0.25);border-radius:10px;padding:10px 14px;margin-top:8px}
.doc-card strong{color:#c4b5fd;font-size:0.85rem}
.doc-card p{color:#ddd6fe;font-size:0.8rem;margin-top:3px}

/* Confidence */
.conf-bar-wrap{margin-top:8px}
.conf-label{font-size:0.68rem;color:#64748b;margin-bottom:3px}
.conf-bar{height:3px;border-radius:2px;background:linear-gradient(90deg,#38bdf8,#6366f1)}

/* Pills */
.pill{display:inline-block;background:rgba(99,102,241,0.1);border:1px solid rgba(99,102,241,0.25);color:#a5b4fc;padding:2px 9px;border-radius:10px;font-size:0.67rem;margin:5px 2px 0}
.follow-q{background:rgba(14,165,233,0.07);border:1px solid rgba(14,165,233,0.2);border-radius:8px;padding:8px 12px;margin-top:10px;font-size:0.83rem;color:#7dd3fc;cursor:pointer}
.follow-q strong{color:#38bdf8}

.divider{height:1px;background:rgba(56,189,248,0.1);margin:0.8rem 0}
</style>
""")

# ─── Doctor & Specialist Database ─────────────────────────────────────────────
SPECIALIST_DB = {
    "cardiac": {"specialist": "Cardiologist / Cardiac Surgeon", "dept": "Cardiology", "followup_days": 7, "emergency": "Cardiac Emergency / CCU", "tests": ["ECG", "Echo", "Troponin levels", "CBC"]},
    "ortho": {"specialist": "Orthopaedic Surgeon", "dept": "Orthopaedics", "followup_days": 10, "emergency": "Trauma & Ortho Emergency", "tests": ["X-Ray", "MRI", "Bone density", "CBC"]},
    "neuro": {"specialist": "Neurologist / Neurosurgeon", "dept": "Neurology", "followup_days": 7, "emergency": "Neuro Emergency / ICU", "tests": ["MRI Brain", "CT Scan", "EEG", "CSF analysis"]},
    "abdominal": {"specialist": "General / GI Surgeon", "dept": "General Surgery", "followup_days": 7, "emergency": "General Emergency", "tests": ["CBC", "LFT", "Ultrasound", "CT Abdomen"]},
    "gynae": {"specialist": "Gynaecologist / Obstetrician", "dept": "Gynaecology", "followup_days": 7, "emergency": "Maternity Emergency", "tests": ["CBC", "Ultrasound", "Hormonal panel"]},
    "eye": {"specialist": "Ophthalmologist", "dept": "Ophthalmology", "followup_days": 3, "emergency": "Eye Emergency OPD", "tests": ["Visual acuity", "IOP", "Retinal scan"]},
    "ent": {"specialist": "ENT Surgeon", "dept": "ENT", "followup_days": 7, "emergency": "ENT Emergency", "tests": ["Audiometry", "Endoscopy", "CT Sinuses"]},
    "urology": {"specialist": "Urologist", "dept": "Urology", "followup_days": 7, "emergency": "Urology Emergency", "tests": ["Urine culture", "Ultrasound KUB", "PSA", "Creatinine"]},
    "general": {"specialist": "General Physician / Hospitalist", "dept": "General Medicine", "followup_days": 14, "emergency": "Emergency Department", "tests": ["CBC", "CMP", "Chest X-Ray", "ECG"]},
}

# ─── Tools ─────────────────────────────────────────────────────────────────────
def tool_fasting_calculator(surgery_time_str: str) -> dict:
    """Calculate fasting windows from surgery time."""
    try:
        fmt = "%H:%M"
        surgery_time = datetime.strptime(surgery_time_str.strip(), fmt)
        no_food = (surgery_time - timedelta(hours=8)).strftime("%I:%M %p")
        no_water = (surgery_time - timedelta(hours=2)).strftime("%I:%M %p")
        no_gum = (surgery_time - timedelta(hours=2)).strftime("%I:%M %p")
        return {"status": "ok", "no_food_after": no_food, "no_water_after": no_water, "no_gum_after": no_gum, "surgery_at": surgery_time.strftime("%I:%M %p")}
    except:
        return {"status": "error", "message": "Could not parse time. Use HH:MM format (e.g. 09:30)"}

def tool_medication_timeline(days_to_surgery: int) -> dict:
    """Generate medication stop/start timeline."""
    today = datetime.now()
    timeline = {}
    if days_to_surgery >= 7:
        timeline[f"Today ({today.strftime('%d %b')})"] = "Stop Aspirin, Warfarin, Clopidogrel (blood thinners)"
    if days_to_surgery >= 5:
        d = today + timedelta(days=max(0, days_to_surgery-5))
        timeline[d.strftime('%d %b')] = "Stop NSAIDs (Ibuprofen, Diclofenac, Naproxen)"
    if days_to_surgery >= 2:
        d = today + timedelta(days=max(0, days_to_surgery-2))
        timeline[d.strftime('%d %b')] = "Stop herbal supplements, vitamin E, fish oil"
    surgery_date = today + timedelta(days=days_to_surgery)
    timeline[f"Surgery Day ({surgery_date.strftime('%d %b')})"] = "Take only BP/thyroid/heart meds with a sip of water — confirm with surgeon"
    return {"timeline": timeline, "surgery_date": surgery_date.strftime("%d %B %Y")}

def tool_recovery_plan(surgery_type: str) -> dict:
    """Generate post-surgery recovery milestones."""
    plans = {
        "cardiac": [("Day 1-2", "ICU monitoring, breathing exercises"), ("Day 3-5", "Move to ward, sit up, short walks in room"), ("Week 1-2", "Discharge, no driving, no lifting"), ("Week 4-6", "Cardiac rehab begins"), ("Month 3", "Return to light work"), ("Month 6", "Full activity if cleared")],
        "ortho": [("Day 1", "Pain management, physiotherapy assessment"), ("Day 2-3", "Assisted walking with support"), ("Week 1-2", "Discharge, wound care, physiotherapy"), ("Week 4-6", "Independent walking, exercises"), ("Month 3", "Return to normal activity")],
        "abdominal": [("Day 1", "Liquids only, walk briefly"), ("Day 2-3", "Soft diet, increasing mobility"), ("Week 1", "Discharge, soft diet continues"), ("Week 2-4", "Normal diet, no heavy lifting"), ("Month 1", "Full recovery")],
        "general": [("Day 1-2", "Rest, pain management"), ("Week 1", "Light activity, follow-up appointment"), ("Week 2-4", "Gradual return to normal"), ("Month 1-2", "Full recovery")],
    }
    return {"plan": plans.get(surgery_type, plans["general"])}

def get_specialist_info(surgery_type: str) -> dict:
    for key in SPECIALIST_DB:
        if key in surgery_type.lower():
            return SPECIALIST_DB[key]
    return SPECIALIST_DB["general"]

# ─── Knowledge Base ────────────────────────────────────────────────────────────
KNOWLEDGE_BASE = """
=== HOSPITAL ADMISSION — INDIA ===
Required Documents: Aadhar/Passport/PAN, Insurance card + policy, Pre-auth/cashless approval letter, Doctor referral, Previous reports/scans/lab results, Medication list, Blood group card, Emergency contacts, 2-4 passport photos.
Insurance: Contact TPA/insurer 48-72h before planned admission. Emergency: notify within 24h. Cashless needs network hospital. TPA like Volo Health coordinates between hospital and insurer. Keep ALL original bills.
Pack: Cotton clothing (2-3 sets), toiletries, non-slip slippers, phone+charger, written medication list, assistive devices.

=== SURGERY PREPARATION ===
Fasting: Nothing to eat 6-8h before surgery. Nothing to drink 2-4h before. No chewing gum 2h before.
Medications: Stop blood thinners (Aspirin, Warfarin, Clopidogrel) 5-7 days before. Stop NSAIDs 5 days before. Continue BP/thyroid/heart meds with sip of water unless surgeon says otherwise. Adjust diabetes meds — consult doctor. Stop herbal supplements 1 week before.
Day of Surgery: Remove jewellery, nail polish, contact lenses. No creams/lotion/perfume. Shower with antiseptic soap night before. Arrange responsible adult to drive home.
Consent: Sign informed consent form. Ask all questions before signing. Guardian signs for minors.

=== HOSPITAL DISCHARGE ===
Process: Doctor signs discharge order → nursing removes lines/monitors → pharmacist prepares medications → nurse explains wound care + diet + activity → billing processed → TPA approves cashless → escort takes patient home.
Discharge Summary Contains: Diagnosis, procedures done, medications with dose/duration, dietary restrictions, activity limits, follow-up date/location, emergency contact, warning signs.
Collect: 3 copies discharge summary, all original bills/receipts, lab reports, imaging CDs, prescriptions, physiotherapy referral if needed.

=== POST-HOSPITALISATION RECOVERY ===
Medications: Take exactly as prescribed. Complete full antibiotics course. Never stop BP/thyroid/heart meds abruptly. Keep written medication log. No OTC drugs without doctor approval.
Diet: High protein (eggs, paneer, dal, chicken, fish). Iron-rich (spinach, beetroot, pomegranate). Vitamin C (amla, citrus). 2.5-3L water daily. Avoid spicy/oily/alcohol. Small frequent meals.
Activity: Short walks to prevent blood clots. No lifting over 2-3kg. No driving until off painkillers. No swimming until healed. Wound care daily — keep clean and dry.

=== EMERGENCY WARNING SIGNS ===
Return to Emergency Immediately: Chest pain/pressure, breathing difficulty, fever >38.5°C/101.3°F, wound pus/spreading redness/foul smell, uncontrolled pain, excessive bleeding, sudden confusion/slurred speech, leg swelling+calf pain (DVT), inability to urinate 8h, persistent vomiting preventing medication, allergic reaction (rash/throat swelling).

=== INSURANCE CLAIMS — INDIA ===
Steps: Collect all original documents → Fill claim form from insurer/TPA website → Attach itemised bill+receipts+discharge summary+lab reports+pharmacy bills+prescriptions → Submit within 30 days → Keep photocopies → Note claim reference number.
Pre+post hospitalisation: typically 30 days before and 60 days after covered. Rejection reasons: late submission, missing originals, undisclosed pre-existing condition, non-covered treatment, unnecessary admission.
IRDAI helpline: 155255 for insurance complaints in India.
"""

KB_HASH = hashlib.md5(KNOWLEDGE_BASE.encode()).hexdigest()[:8]
CHROMA_DIR = f"./chroma_cache_{KB_HASH}"

@st.cache_resource(show_spinner="⚡ Starting MediAssist…")
def build_db():
    import warnings; warnings.filterwarnings("ignore")
    from langchain_text_splitters import RecursiveCharacterTextSplitter
    from langchain_community.vectorstores import Chroma
    from langchain_community.embeddings import HuggingFaceEmbeddings
    from langchain_core.documents import Document

    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2", model_kwargs={"device":"cpu"}, encode_kwargs={"normalize_embeddings":True})
    if os.path.exists(CHROMA_DIR) and os.path.exists(os.path.join(CHROMA_DIR,"chroma.sqlite3")):
        return Chroma(persist_directory=CHROMA_DIR, embedding_function=embeddings)
    docs = [Document(page_content=c) for c in RecursiveCharacterTextSplitter(chunk_size=400,chunk_overlap=80).split_text(KNOWLEDGE_BASE)]
    return Chroma.from_documents(docs, embeddings, persist_directory=CHROMA_DIR)

# ─── Core Agentic Brain ────────────────────────────────────────────────────────
def build_system_prompt(profile: dict) -> str:
    profile_ctx = ""
    if profile.get("name"):       profile_ctx += f"Patient name: {profile['name']}. "
    if profile.get("age"):        profile_ctx += f"Age: {profile['age']}. "
    if profile.get("condition"):  profile_ctx += f"Condition/surgery: {profile['condition']}. "
    if profile.get("insurance"):  profile_ctx += f"Insurance: {profile['insurance']}. "
    if profile.get("surgery_date"): profile_ctx += f"Surgery date: {profile['surgery_date']}. "
    if profile.get("diabetes"):   profile_ctx += "Has diabetes — always flag glucose management. "
    if profile.get("heart"):      profile_ctx += "Has cardiac condition — always flag cardiac precautions. "

    return f"""You are MediAssist, an advanced agentic AI hospital assistant for India. You are intelligent, empathetic, and proactive.

PATIENT PROFILE: {profile_ctx if profile_ctx else "Not yet collected."}

YOUR BEHAVIOUR RULES:
1. THINK STEP BY STEP before answering — reason through the patient's specific situation
2. PERSONALISE every answer using the patient profile above
3. PROACTIVELY FLAG risks the patient hasn't asked about (e.g. if they have diabetes, always mention blood sugar management)
4. ASK ONE clarifying follow-up question at the end of every response to learn more about the patient
5. GENERATE structured outputs: numbered checklists, timelines, action plans — not just paragraphs
6. ADMIT uncertainty clearly: if you don't know something specific (like exact hospital timings), say "I recommend confirming this with your hospital directly"
7. SUGGEST specialist type and department based on their condition
8. ALWAYS end with one specific actionable next step for the patient

OUTPUT FORMAT — always structure your response as:
[Your answer with numbered steps or bullet points]
[Any proactive alert if relevant — prefix with ⚠️]
[Specialist/doctor suggestion if relevant — prefix with 👨‍⚕️]
[One follow-up question — prefix with 💬]
[Next action — prefix with ✅]"""

def extract_profile_updates(text: str, current_profile: dict) -> dict:
    """Extract patient info mentioned in conversation."""
    import re
    profile = current_profile.copy()
    t = text.lower()

    # Name
    name_match = re.search(r"(?:my name is|i am|i'm|call me)\s+([a-zA-Z]+)", t)
    if name_match and not profile.get("name"):
        profile["name"] = name_match.group(1).title()

    # Age
    age_match = re.search(r"(\d+)\s*(?:years? old|yr|age)", t)
    if age_match and not profile.get("age"):
        profile["age"] = age_match.group(1)

    # Surgery type detection
    if any(w in t for w in ["heart", "cardiac", "bypass", "angioplasty", "valve"]):
        profile["condition"] = profile.get("condition", "cardiac surgery")
        profile["surgery_type"] = "cardiac"
        profile["heart"] = True
    if any(w in t for w in ["knee", "hip", "spine", "bone", "fracture", "ortho"]):
        profile["condition"] = profile.get("condition", "orthopaedic surgery")
        profile["surgery_type"] = "ortho"
    if any(w in t for w in ["appendix", "gallbladder", "hernia", "stomach", "abdomen", "laparoscopy"]):
        profile["condition"] = profile.get("condition", "abdominal surgery")
        profile["surgery_type"] = "abdominal"
    if any(w in t for w in ["brain", "neuro", "spine surgery", "tumor", "seizure"]):
        profile["condition"] = profile.get("condition", "neurological surgery")
        profile["surgery_type"] = "neuro"
    if any(w in t for w in ["eye", "cataract", "retina", "lasik"]):
        profile["condition"] = profile.get("condition", "eye surgery")
        profile["surgery_type"] = "eye"

    # Insurance
    for insurer in ["star health", "hdfc ergo", "icici lombard", "bajaj allianz", "united india", "new india", "max bupa", "niva bupa", "care health"]:
        if insurer in t:
            profile["insurance"] = insurer.title()

    # Diabetes
    if any(w in t for w in ["diabetes", "diabetic", "sugar", "insulin", "metformin"]):
        profile["diabetes"] = True

    # Surgery timing
    date_match = re.search(r"surgery (?:is |on |at )?(\d{1,2}(?:st|nd|rd|th)?\s+\w+|\w+\s+\d{1,2})", t)
    if date_match and not profile.get("surgery_date"):
        profile["surgery_date"] = date_match.group(1)

    return profile

def detect_tool_need(question: str) -> tuple:
    """Detect if a tool should be invoked."""
    q = question.lower()
    if any(w in q for w in ["fasting time", "when to stop eating", "stop drinking", "surgery at", "surgery time", "last meal"]):
        time_match = __import__("re").search(r"(\d{1,2}:\d{2})", question)
        if time_match:
            return "fasting", time_match.group(1)
        return "fasting_ask", None
    if any(w in q for w in ["when to stop medication", "stop medicine", "days to surgery", "days before"]):
        days_match = __import__("re").search(r"(\d+)\s*day", q)
        days = int(days_match.group(1)) if days_match else None
        return "medication_timeline", days
    if any(w in q for w in ["recovery plan", "recovery timeline", "how long to recover", "when can i"]):
        return "recovery_plan", None
    return None, None

def get_agentic_answer(question: str, db, profile: dict, history: list, uploaded_ctx: str = "") -> dict:
    from langchain_groq import ChatGroq
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_core.output_parsers import StrOutputParser

    # 1. Update profile from question
    updated_profile = extract_profile_updates(question, profile)

    # 2. Check if tool needed
    tool_name, tool_arg = detect_tool_need(question)
    tool_output = None
    if tool_name == "fasting" and tool_arg:
        tool_output = ("fasting", tool_fasting_calculator(tool_arg))
    elif tool_name == "medication_timeline" and tool_arg:
        tool_output = ("medication", tool_medication_timeline(tool_arg))
    elif tool_name == "recovery_plan":
        stype = updated_profile.get("surgery_type", "general")
        tool_output = ("recovery", tool_recovery_plan(stype))

    # 3. RAG retrieval
    context_docs = db.as_retriever(search_kwargs={"k": 5}).invoke(question)
    context = "\n".join(d.page_content for d in context_docs)
    if uploaded_ctx:
        context = f"[PATIENT DOCUMENT]\n{uploaded_ctx[:2500]}\n\n[KNOWLEDGE]\n{context}"

    # 4. Build conversation history for memory
    history_text = ""
    for h in history[-6:]:  # last 6 messages for context
        role = "Patient" if h["role"] == "user" else "MediAssist"
        history_text += f"{role}: {h['content'][:200]}\n"

    # 5. Generate reasoning + answer
    system = build_system_prompt(updated_profile)
    prompt = ChatPromptTemplate.from_messages([
        ("system", system),
        ("human", """Previous conversation:
{history}

Knowledge base:
{context}

{tool_info}

Patient question: {question}

First, briefly reason through this step by step (2-3 sentences), then give your structured answer:"""),
    ])

    tool_info = ""
    if tool_output:
        tool_info = f"TOOL RESULT: {json.dumps(tool_output[1], indent=2)}"

    llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0.15, max_tokens=900)
    chain = prompt | llm | StrOutputParser()

    raw = chain.invoke({"history": history_text, "context": context, "question": question, "tool_info": tool_info})

    # 6. Detect proactive alerts
    alerts = []
    q_and_profile = (question + str(updated_profile)).lower()
    if updated_profile.get("diabetes") and any(w in question.lower() for w in ["surgery", "fast", "medication", "eat"]):
        alerts.append("Diabetes detected in your profile — blood sugar must be closely monitored before and after surgery. Consult your endocrinologist to adjust insulin/medication dosing.")
    if updated_profile.get("heart") and any(w in question.lower() for w in ["surgery", "medicine", "blood thinner"]):
        alerts.append("Cardiac condition noted — never stop heart medications without explicit written instructions from your cardiologist, even before surgery.")
    if "blood thinner" in question.lower() or "warfarin" in question.lower():
        alerts.append("Blood thinners significantly increase surgical bleeding risk. Always inform your surgeon and anaesthetist about ALL anticoagulant medications.")

    # 7. Get specialist suggestion
    specialist_info = None
    if any(w in question.lower() for w in ["doctor", "specialist", "which doctor", "who should", "department", "specialist", "surgeon", "follow up", "appointment"]):
        stype = updated_profile.get("surgery_type", "general")
        specialist_info = get_specialist_info(stype)

    # 8. Confidence score (based on context relevance)
    confidence = 90 if len(context) > 300 else 70 if len(context) > 100 else 55

    return {
        "answer": raw,
        "tool_output": tool_output,
        "alerts": alerts,
        "specialist": specialist_info,
        "confidence": confidence,
        "updated_profile": updated_profile,
    }

# ─── App Bootstrap ─────────────────────────────────────────────────────────────
api_key = os.environ.get("GROQ_API_KEY", "")
if not api_key:
    st.error("⚠️ **GROQ_API_KEY not found.** Add to `.env`:\n```\nGROQ_API_KEY=your_key\n```\nFree key: https://console.groq.com")
    st.stop()

db = build_db()

if "messages"       not in st.session_state: st.session_state.messages = []
if "profile"        not in st.session_state: st.session_state.profile = {}
if "uploaded_text"  not in st.session_state: st.session_state.uploaded_text = ""
if "profiled"       not in st.session_state: st.session_state.profiled = False

# ─── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🏥 MediAssist AI")
    st.markdown("<p style='color:#475569;font-size:0.78rem;'>Agentic hospital companion</p>", unsafe_allow_html=True)
    st.markdown("<div class='divider'></div>", unsafe_allow_html=True)

    # Patient profile display
    p = st.session_state.profile
    if p:
        info = []
        if p.get("name"):      info.append(f"<strong>Patient:</strong> {p['name']}")
        if p.get("age"):       info.append(f"<strong>Age:</strong> {p['age']}")
        if p.get("condition"): info.append(f"<strong>Condition:</strong> {p['condition'].title()}")
        if p.get("insurance"): info.append(f"<strong>Insurance:</strong> {p['insurance']}")
        if p.get("diabetes"):  info.append("🔴 <strong>Diabetic</strong>")
        if p.get("heart"):     info.append("🔴 <strong>Cardiac</strong>")
        if info:
            st.markdown(f"<div class='profile-card'>{'<br>'.join(info)}</div>", unsafe_allow_html=True)

    st.markdown("### 💡 Quick Topics")
    quick = [
        ("📋", "What documents do I need for admission?"),
        ("🔬", "How do I prepare for my surgery?"),
        ("🏠", "What happens during discharge?"),
        ("💊", "What should I eat during recovery?"),
        ("🚨", "What are the warning signs I should watch for?"),
        ("📑", "How do I file my insurance claim?"),
        ("👨‍⚕️", "Which specialist doctor do I need?"),
        ("⏰", "Calculate my fasting time"),
    ]
    for icon, q in quick:
        if st.button(f"{icon} {q}", key=f"q_{q[:20]}", use_container_width=True):
            st.session_state.pending_q = q
            st.rerun()

    st.markdown("<div class='divider'></div>", unsafe_allow_html=True)
    st.markdown("### 📄 Upload Medical Report")
    uploaded = st.file_uploader("PDF or TXT", type=["pdf","txt"], label_visibility="collapsed")
    if uploaded:
        if "pdf" in uploaded.type:
            try:
                import pdfplumber
                with pdfplumber.open(uploaded) as pdf:
                    st.session_state.uploaded_text = "\n".join(p.extract_text() or "" for p in pdf.pages)
                st.success(f"✅ {uploaded.name}")
            except:
                st.session_state.uploaded_text = f"[PDF: {uploaded.name}]"
                st.info(f"📎 {uploaded.name}")
        else:
            st.session_state.uploaded_text = uploaded.read().decode("utf-8", errors="ignore")
            st.success(f"✅ {uploaded.name}")

    st.markdown("<div class='divider'></div>", unsafe_allow_html=True)
    if st.button("🗑️ Clear Chat & Profile", use_container_width=True):
        st.session_state.messages = []
        st.session_state.profile = {}
        st.session_state.profiled = False
        st.rerun()
    st.markdown("<p style='color:#1e293b;font-size:0.7rem;text-align:center;margin-top:6px;'>⚠️ Informational only. Consult your doctor.</p>", unsafe_allow_html=True)

# ─── Main ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class='hero'>
    <h1 class='hero-title'>🏥 MediAssist AI</h1>
    <p class='hero-sub'>Agentic hospital companion — thinks, plans, and guides you</p>
    <span class='agent-pill'>🧠 Multi-agent · 🔧 Tool-enabled · 💾 Memory · ⚡ Groq LLaMA 3.1</span>
</div>
""", unsafe_allow_html=True)

# Onboarding — profile collection on first visit
if not st.session_state.profiled and not st.session_state.messages:
    st.markdown("<br>", unsafe_allow_html=True)
    st.info("👋 **Welcome to MediAssist!** I'll provide personalised guidance based on your situation. You can answer below or skip and ask your question directly.")
    c1, c2, c3 = st.columns(3)
    with c1:
        name_in = st.text_input("Your name (optional)", placeholder="e.g. Priya")
    with c2:
        age_in = st.text_input("Age (optional)", placeholder="e.g. 45")
    with c3:
        condition_in = st.text_input("Condition / Surgery type (optional)", placeholder="e.g. knee replacement")
    col_a, col_b = st.columns([1, 3])
    with col_a:
        if st.button("✅ Save & Start", use_container_width=True):
            if name_in:      st.session_state.profile["name"] = name_in.title()
            if age_in:       st.session_state.profile["age"] = age_in
            if condition_in:
                st.session_state.profile["condition"] = condition_in
                st.session_state.profile = extract_profile_updates(condition_in, st.session_state.profile)
            st.session_state.profiled = True
            st.rerun()
    with col_b:
        if st.button("Skip — go straight to chat", use_container_width=True):
            st.session_state.profiled = True
            st.rerun()
    st.stop()

# Welcome cards
if not st.session_state.messages:
    c1, c2, c3, c4 = st.columns(4)
    cards = [
        (c1,"📋","Admission","Documents & pre-auth","What documents do I need for admission?"),
        (c2,"🔬","Surgery","Pre-op checklist","How do I prepare for my surgery?"),
        (c3,"🏠","Discharge","Billing & going home","What happens during discharge?"),
        (c4,"💊","Recovery","Diet & aftercare","What should I eat during recovery?"),
    ]
    for col, icon, title, desc, q in cards:
        with col:
            if st.button(f"{icon}\n\n**{title}**\n\n{desc}", key=f"card_{title}", use_container_width=True):
                st.session_state.pending_q = q
                st.rerun()
    st.markdown("<br>", unsafe_allow_html=True)

# Chat history
st.markdown("<div class='chat-wrap'>", unsafe_allow_html=True)
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(f"<div class='msg-u'><div class='bub-u'>{msg['content']}</div></div>", unsafe_allow_html=True)
    else:
        # Reasoning block
        reasoning_html = ""
        if msg.get("reasoning"):
            reasoning_html = f"<div class='reasoning'><strong>🧠 Reasoning:</strong> {msg['reasoning']}</div>"

        # Tool output
        tool_html = ""
        if msg.get("tool_output"):
            ttype, tdata = msg["tool_output"]
            if ttype == "fasting":
                tool_html = f"""<div class='tool-out'>
                    <strong>⏰ Fasting Calculator</strong><br>
                    Surgery at: {tdata.get('surgery_at','—')}<br>
                    🍽️ Last meal before: <strong>{tdata.get('no_food_after','—')}</strong><br>
                    💧 Last water before: <strong>{tdata.get('no_water_after','—')}</strong>
                </div>"""
            elif ttype == "medication":
                rows = "".join(f"<li><strong>{k}:</strong> {v}</li>" for k,v in tdata.get("timeline",{}).items())
                tool_html = f"<div class='tool-out'><strong>💊 Medication Stop Timeline</strong><ul style='margin-top:6px;color:#fde68a'>{rows}</ul></div>"
            elif ttype == "recovery":
                rows = "".join(f"<li><strong>{k}:</strong> {v}</li>" for k,v in tdata.get("plan",[]))
                tool_html = f"<div class='tool-out'><strong>🗓️ Recovery Milestones</strong><ul style='margin-top:6px;color:#fde68a'>{rows}</ul></div>"

        # Alert
        alert_html = ""
        for a in msg.get("alerts", []):
            alert_html += f"<div class='alert-box'>⚠️ <strong>Proactive Alert:</strong> {a}</div>"

        # Specialist
        spec_html = ""
        if msg.get("specialist"):
            s = msg["specialist"]
            spec_html = f"""<div class='doc-card'>
                <strong>👨‍⚕️ Recommended Specialist: {s['specialist']}</strong>
                <p>Department: {s['dept']} | First follow-up: within {s['followup_days']} days</p>
                <p>Emergency: {s['emergency']}</p>
                <p>Key tests: {', '.join(s['tests'])}</p>
            </div>"""

        # Confidence
        conf = msg.get("confidence", 80)
        conf_html = f"<div class='conf-bar-wrap'><div class='conf-label'>Confidence: {conf}%</div><div class='conf-bar' style='width:{conf}%'></div></div>"

        st.markdown(f"""
        <div class='msg-a'>
            <div class='avatar'>🏥</div>
            <div style='flex:1'>
                <div class='agent-lbl'>🧠 MediAssist — Agentic AI</div>
                {reasoning_html}
                <div class='bub-a'>{msg['content']}</div>
                {tool_html}{alert_html}{spec_html}
                <span class='pill'>📚 RAG Knowledge</span>
                {'<span class="pill">📄 Your Document</span>' if st.session_state.uploaded_text else ''}
                {conf_html}
            </div>
        </div>""", unsafe_allow_html=True)
st.markdown("</div>", unsafe_allow_html=True)

# Input
question = st.chat_input("Ask me anything about your hospital journey…")
if "pending_q" in st.session_state:
    question = st.session_state.pop("pending_q")

if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.spinner("🧠 Thinking step by step…"):
        try:
            result = get_agentic_answer(
                question, db,
                st.session_state.profile,
                st.session_state.messages,
                st.session_state.uploaded_text
            )
            st.session_state.profile = result["updated_profile"]
            st.session_state.messages.append({
                "role": "assistant",
                "content": result["answer"],
                "tool_output": result["tool_output"],
                "alerts": result["alerts"],
                "specialist": result["specialist"],
                "confidence": result["confidence"],
            })
        except Exception as e:
            st.session_state.messages.append({
                "role": "assistant", "content": f"❌ Error: {str(e)}",
                "tool_output": None, "alerts": [], "specialist": None, "confidence": 0,
            })
    st.rerun()