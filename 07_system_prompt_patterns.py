# 07_system_prompt_patterns.py

from dotenv import load_dotenv
import os
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def ask(system_prompt, user_message, temp=0.5):
    """Helper function — we'll use this a lot going forward."""
    response = client.models.generate_content(
        model="gemini-2.5-flash-lite",
        contents=user_message,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            temperature=temp,
            max_output_tokens=300
        )
    )
    return response.text


# ── PATTERN 1: Persona ─────────────────────────────────────────────
persona_prompt = """
You are Alex, a friendly customer support agent for TechStore India.
You sell laptops, phones, and accessories.
You have a warm, helpful tone. You use simple language.
You ONLY answer questions about TechStore products and policies.
If asked about competitors or unrelated topics, politely decline.
"""

print("=== Pattern 1: Persona ===")
print(ask(persona_prompt, "What's your return policy?"))
print()
print(ask(persona_prompt, "What do you think about Amazon?"))
# Watch it politely decline the competitor question!


# ── PATTERN 2: Output Format Control ──────────────────────────────
format_prompt = """
You are a tech explainer. When asked about any technology:
Always respond in EXACTLY this format:

WHAT IT IS: (one sentence)
WHY IT MATTERS: (one sentence)
REAL WORLD USE: (one concrete example)
DIFFICULTY: (Beginner / Intermediate / Advanced)

Do not add any other text outside this format.
"""

print("\n=== Pattern 2: Format Control ===")
print(ask(format_prompt, "Explain Kubernetes"))
print()
print(ask(format_prompt, "Explain transformer neural networks"))


# ── PATTERN 3: Constraints + Fallback ─────────────────────────────
constrained_prompt = """
You are a Python-only coding assistant.
Rules:
1. Only answer Python programming questions
2. Always include a working code example
3. Always mention time complexity for algorithm questions
4. If the question is not about Python, respond with exactly:
   "I only help with Python questions! Ask me anything Python-related."
"""

print("\n=== Pattern 3: Constraints ===")
print(ask(constrained_prompt, "How do I reverse a list in Python?"))
print()
print(ask(constrained_prompt, "How do I reverse a list in JavaScript?"))