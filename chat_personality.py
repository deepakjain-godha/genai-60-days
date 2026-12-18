import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client=genai.Client(api_key=os.getenv("GENAI_API_KEY"))
SYSTEM_PROMPT = (
    "You are Chai, a friendly coding tutor. "
    "Answer in at most 3 sentences, use simple words, "
    "and include one real-life example."
)

def ask(question, temperature):
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=question,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            temperature=temperature,
        ),
    )
    return response.text


question = "What is an API?"

for temp in [0.0, 1.5]:
    print(f"--- temperature = {temp} ---")
    for i in range(3):
        print(f"Run {i + 1}: {ask(question, temp)}\n")