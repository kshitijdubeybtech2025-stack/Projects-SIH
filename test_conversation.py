from conversation import ConversationManager
 
convo = ConversationManager()
 
print("AI: Hello, can you tell me your name and what problem brings you here today?")
 
while True:
    patient_text = input("You: ")
    if patient_text.lower() == "quit":
        break
    reply = convo.send_patient_message(patient_text)
    print("AI:", reply)
    if "consultation is complete" in reply.lower():
        break