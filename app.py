import streamlit as st
from conversation import ConversationManager
from patient_record import extract_record, save_record_json
from database import init_db, save_record_sqlite
from stt import listen_and_convert
from tts import speak
 
st.set_page_config(page_title="Patient Case-Taking Assistant", layout="wide")
init_db()
 
# --- Keep the conversation alive between button clicks ---
if "convo" not in st.session_state:
    st.session_state.convo = ConversationManager()
    st.session_state.messages = []
    st.session_state.record = {}
    st.session_state.started = False
    st.session_state.finished = False
 
st.title("🩺 Patient Case-Taking Assistant")
st.caption("This tool collects information for the doctor. It does not diagnose.")
 
col1, col2 = st.columns([2, 1])
 
with col1:
    st.subheader("Conversation")
 
    if not st.session_state.started:
        if st.button("▶ Start Consultation", type="primary"):
            opening = (
                "Hello, I am your case-taking assistant. "
                "Can you tell me your name and what problem brings you here today?"
            )
            st.session_state.messages.append(("AI", opening))
            speak(opening)
            st.session_state.started = True
            st.rerun()
 
    for speaker, text in st.session_state.messages:
        if speaker == "AI":
            st.markdown(f"🤖 **AI:** {text}")
        else:
            st.markdown(f"🗣️ **Patient:** {text}")
 
    if st.session_state.started and not st.session_state.finished:
        if st.button("🎤 Speak Now"):
            patient_text = listen_and_convert()
 
            if patient_text.startswith("ERROR"):
                st.error(patient_text)
            elif not patient_text:
                st.warning("Could not hear you clearly. Please try again.")
            else:
                st.session_state.messages.append(("Patient", patient_text))
 
                ai_question = st.session_state.convo.send_patient_message(patient_text)
                st.session_state.messages.append(("AI", ai_question))
                speak(ai_question)
 
                transcript = st.session_state.convo.get_transcript_text()
                st.session_state.record = extract_record(transcript)
 
                if "consultation is complete" in ai_question.lower():
                    save_record_json(st.session_state.record)
                    save_record_sqlite(st.session_state.record)
                    st.session_state.finished = True
                    st.success("Consultation complete. Record saved.")
            st.rerun()
 
    if st.session_state.finished:
        st.success("✅ This consultation has ended. Refresh the page to start a new patient.")
 
with col2:
    st.subheader("📋 Live Patient Case Record")
    if st.session_state.record:
        for field, value in st.session_state.record.items():
            label = field.replace("_", " ").title()
            st.write(f"**{label}:** {value if value else '—'}")
    else:
        st.info("No information collected yet. Click Start Consultation.")