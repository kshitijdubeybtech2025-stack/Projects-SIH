import json
import os
from gemini_client import client, MODEL_NAME
 
RECORD_FIELDS = [
    "patient_name", "age", "chief_complaint", "duration",
    "location", "severity", "associated_symptoms",
    "past_medical_history", "current_medications", "allergies"
]
 
EXTRACTION_PROMPT = """
You will be given a conversation transcript between an AI and a patient.
Extract the following fields as a JSON object using exactly these keys:
patient_name, age, chief_complaint, duration, location, severity,
associated_symptoms, past_medical_history, current_medications, allergies.
 
If a field was never mentioned, use null for that field.
Return ONLY the JSON object. No explanation. No markdown formatting.
 
Transcript:
{transcript}
"""
 
def extract_record(transcript_text: str) -> dict:
    """Asks Gemini to turn the transcript into structured fields."""
    prompt = EXTRACTION_PROMPT.format(transcript=transcript_text)
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
        config={"response_mime_type": "application/json"}
    )
    try:
        data = json.loads(response.text)
    except json.JSONDecodeError:
        # Fallback: if Gemini's output could not be parsed, return empty fields
        data = {field: None for field in RECORD_FIELDS}
    # Make sure every expected field always exists, even if Gemini skipped one
    for field in RECORD_FIELDS:
        data.setdefault(field, None)
    return data
 
def save_record_json(record: dict, filename="patient_record.json"):
    folder = "records"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, filename)
    with open(path, "w") as f:
        json.dump(record, f, indent=4)
    return path