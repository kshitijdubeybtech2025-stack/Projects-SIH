from google import genai
from config import GEMINI_API_KEY
 
# One shared client used everywhere in the project
client = genai.Client(api_key=GEMINI_API_KEY)
 
# The Gemini model we are using throughout this project
MODEL_NAME = "gemini-3.6-flash"