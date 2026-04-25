from dotenv import load_dotenv
import os
from google import genai
from google.genai import types

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

# Build conversation history manually as Content objects
# This is EXACTLY what a chatbot does under the hood —
# it keeps appending to this list and sends the full history every time

conversation_history = [
    types.Content(
        role="user",
        parts=[types.Part(text="Hi! What programming language should I learn first?")]
    ),
    types.Content(
        role="model",
        parts=[types.Part(text="Great question! I'd recommend Python. It has clean syntax, massive community support, and is used everywhere — web, data science, AI, automation.")]
    ),
    types.Content(
        role="user",
        parts=[types.Part(text="Why Python over Java?")]
    )
    # Notice — we're NOT including the model's response to the last message yet.
    # That's what we're ASKING the model to generate right now.
]

response = client.models.generate_content(
    model="gemini-2.5-flash-lite",
    contents=conversation_history,
    config=types.GenerateContentConfig(
        system_instruction="You are a friendly programming mentor. Give honest, direct advice.",
        temperature=0.5,
        max_output_tokens=200
    )
)

print("Model's response to 'Why Python over Java?':")
print(response.text)

# ── KEY INSIGHT ──────────────────────────────────────────────────────
# The model saw the FULL conversation context before answering.
# It knows the person already chose to learn programming,
# and that Python was already recommended.
# That's why it can give a CONTEXTUAL answer — not a generic one.
# This is called "context window" — the model sees everything you send.