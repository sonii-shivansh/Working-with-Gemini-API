from dotenv import load_dotenv
import os
from google import genai
from google.genai import types

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

# ── APPROACH 1: System prompt via config (cleanest way in Gemini) ──
response = client.models.generate_content(
    model="gemini-2.5-flash-lite",

    # The system_instruction is the "director" —
    # it sits outside the conversation and governs everything
    config=types.GenerateContentConfig(
        system_instruction="""
        You are a senior Java developer with 15 years of experience.
        When answering questions:
        - Always compare concepts to Java equivalents
        - Use technical terminology
        - Keep answers concise and practical
        - Format code with proper indentation
        """,
        temperature=0.3,
        max_output_tokens=1000
    ),

    # This is the user's actual message
    contents="What is a Python decorator?"

)

print("=== With Java Dev System Prompt ===")
print(response.text)

response2 = client.models.generate_content(
    model="gemini-2.5-flash-lite",
    contents="What is a Python decorator?"
)

print("\n=== Without System Prompt ===")
print(response2.text)