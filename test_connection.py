from gemini_client import client, MODEL_NAME
 
response = client.models.generate_content(
    model=MODEL_NAME,
    contents="Say hello in one sentence and confirm you are working."
)
 
print("Gemini says:", response.text)