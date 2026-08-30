import sqlite3
 
DB_NAME = "patients.db"
 
def init_db():
    """Creates the table the first time the program runs. Safe to call every time."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS patient_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_name TEXT,
            age TEXT,
            chief_complaint TEXT,
            duration TEXT,
            location TEXT,
            severity TEXT,
            associated_symptoms TEXT,
            past_medical_history TEXT,
            current_medications TEXT,
            allergies TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()
 
def save_record_sqlite(record: dict):
    """Inserts one completed patient record as a new row."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO patient_records
        (patient_name, age, chief_complaint, duration, location, severity,
         associated_symptoms, past_medical_history, current_medications, allergies)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        record.get("patient_name"), record.get("age"), record.get("chief_complaint"),
        record.get("duration"), record.get("location"), record.get("severity"),
        record.get("associated_symptoms"), record.get("past_medical_history"),
        record.get("current_medications"), record.get("allergies")
    ))
    conn.commit()
    conn.close()
 
def get_all_records():
    """Optional helper: fetch every saved patient as a list, useful for a history page."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM patient_records ORDER BY created_at DESC")
    rows = cursor.fetchall()
    conn.close()
    return rows