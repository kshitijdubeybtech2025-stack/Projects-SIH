import pyttsx3
 
def speak(text: str):
    """Converts text into spoken audio through the computer speakers."""
    engine = pyttsx3.init()
    engine.setProperty("rate", 165)   # speaking speed
    engine.setProperty("volume", 1.0)
    engine.say(text)
    engine.runAndWait()
    engine.stop()