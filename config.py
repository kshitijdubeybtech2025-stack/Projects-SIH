import os
from dotenv import load_dotenv
 
# This reads the .env file and loads the key as an environment variable
load_dotenv()
 
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
 
if not GEMINI_API_KEY:
    raise ValueError(
        "GEMINI_API_KEY not found. Check that your .env file exists "
        "and contains GEMINI_API_KEY=your_key"
    )