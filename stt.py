import speech_recognition as sr
 
def listen_and_convert() -> str:
    recognizer = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            print("Listening... please speak now.")
            audio = recognizer.listen(source, timeout=8, phrase_time_limit=15)
            print("Audio captured, processing...")  # NEW
    except sr.WaitTimeoutError:
        print("DEBUG: Timed out — no speech detected at all.")  # NEW
        return ""
    except OSError:
        return "ERROR: No microphone found. Check your microphone is connected."
 
    try:
        text = recognizer.recognize_google(audio)
        return text
    except sr.UnknownValueError:
        print("DEBUG: Audio captured but couldn't be understood.")  # NEW
        return ""
    except sr.RequestError as e:
        print(f"DEBUG: RequestError: {e}")  # NEW
        return "ERROR: Could not reach the speech recognition service. Check your internet."