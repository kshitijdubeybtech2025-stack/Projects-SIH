from conversation import ConversationManager
from patient_record import extract_record, save_record_json
from database import init_db, save_record_sqlite
from stt import listen_and_convert
from tts import speak
 
def run_console_demo():
    init_db()
    convo = ConversationManager()
 
    opening_question = (
        "Hello, I am your case-taking assistant. "
        "Can you tell me your name and what problem brings you here today?"
    )
    print("AI:", opening_question)
    speak(opening_question)
 
    max_turns = 12  # safety limit so the loop can never run forever
    for turn_number in range(max_turns):
        patient_text = listen_and_convert()
 
        if patient_text.startswith("ERROR"):
            print(patient_text)
            speak("Sorry, I had a technical problem. Please try speaking again.")
            continue
 
        if not patient_text:
            print("Didn't catch that clearly.")
            speak("Sorry, I didn't catch that. Could you say it again?")
            continue
 
        print("Patient:", patient_text)
 
        ai_question = convo.send_patient_message(patient_text)
        print("AI:", ai_question)
        speak(ai_question)
 
        # Update the structured record after every answer, not just at the end
        transcript = convo.get_transcript_text()
        record = extract_record(transcript)
        print("Current record so far:", record)
 
        if "consultation is complete" in ai_question.lower():
            save_record_json(record)
            save_record_sqlite(record)
            print("Saved final record. Consultation finished.")
            break
    else:
        # Safety fallback if 12 turns passed without the AI finishing naturally
        transcript = convo.get_transcript_text()
        record = extract_record(transcript)
        save_record_json(record)
        save_record_sqlite(record)
        print("Reached maximum turns. Saved record as-is.")
 
if __name__ == "__main__":
    run_console_demo()