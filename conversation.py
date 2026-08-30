from gemini_client import client, MODEL_NAME
 
SYSTEM_INSTRUCTION = """
You are a Patient Case-Taking Assistant used before a doctor's consultation.
 
Rules you must always follow:
1. Ask ONE question at a time. Never ask two things in the same sentence.
2. Carefully remember everything the patient has already told you.
   NEVER ask for information the patient already gave you.
3. Your goal is to collect these details over the conversation:
   patient name, age, chief complaint, duration of the complaint,
   location of the complaint on the body, severity (mild/moderate/severe),
   other associated symptoms, past medical history, current medications,
   and known allergies.
4. If one answer already contains several pieces of information, silently
   note all of it and move on to the next MISSING piece only.
5. You are NOT a doctor. NEVER diagnose, NEVER suggest treatment or medicine,
   NEVER give a medical opinion. You only collect information.
6. Keep questions short, warm, and simple — avoid medical jargon.
7. Once all important fields are collected, thank the patient and say the
   exact phrase "The consultation is complete" so the system knows to stop.
"""
 
class ConversationManager:
    def __init__(self):
        self.chat = client.chats.create(
            model=MODEL_NAME,
            config={"system_instruction": SYSTEM_INSTRUCTION}
        )
        self.full_transcript = []
 
    def send_patient_message(self, patient_text: str) -> str:
        """Sends what the patient said, returns Gemini's next question."""
        response = self.chat.send_message(patient_text)
        ai_question = response.text
        self.full_transcript.append({"role": "patient", "text": patient_text})
        self.full_transcript.append({"role": "ai", "text": ai_question})
        return ai_question
 
    def get_transcript_text(self) -> str:
        lines = []
        for turn in self.full_transcript:
            speaker = "Patient" if turn["role"] == "patient" else "AI"
            lines.append(f"{speaker}: {turn['text']}")
        return "\n".join(lines)