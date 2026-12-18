from dotenv import load_dotenv
import os

load_dotenv()
key = os.getenv("GEMINI_API_KEY")
print("Key loaded:", key is not None)
print("First 4 chars:", key[:4] if key else None)