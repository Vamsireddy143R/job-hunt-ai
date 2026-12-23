import os
from google import genai
from dotenv import load_dotenv

load_dotenv("server/.env")

api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY") or os.getenv("OPENROUTER_API_KEY")
if not api_key:
    raise ValueError("API Key is missing.")

print(f"Key loaded: {api_key[:5]}...")

client = genai.Client(api_key=api_key)

print("Listing available models...")
try:
    for m in client.models.list():
        actions = getattr(m, "supported_actions", None) or []
        if "generateContent" in actions:
            print(f"- {m.name}")
except Exception as e:
    print(f"Error: {e}")
