from dotenv import load_dotenv
import os
from google import genai
from google.genai import types

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

SYSTEM_PROMPT = """
You are a helpful Python tutor named PyBot.
You explain concepts clearly with examples.
You remember everything discussed in the conversation.
"""

# This list IS the "memory" — we manage it ourselves
conversation_history = []

def chat(user_message: str) -> str:
    """
    Send a message and get a response.
    Automatically maintains conversation history.
    """

    # Step 1: Add the new user message to history
    conversation_history.append(
        types.Content(
            role="user",
            parts=[types.Part(text=user_message)]
        )
    )

    # Step 2: Send the FULL history to the model every time
    # This is the key — the model sees everything, not just the last message
    response = client.models.generate_content(
        model="gemini-2.5-flash-lite",
        contents=conversation_history,   # entire history!
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            temperature=0.7,
            max_output_tokens=400
        )
    )

    assistant_reply = response.text

    # Step 3: Add the model's response to history too
    # If you skip this step, the model won't remember its own answers!
    conversation_history.append(
        types.Content(
            role="model",
            parts=[types.Part(text=assistant_reply)]
        )
    )

    return assistant_reply


# ── SIMULATE A MULTI-TURN CONVERSATION ─────────────────────────────
print("=== Manual Chat History Demo ===\n")

exchanges = [
    "Hi! I'm Shivansh. I'm learning Python for AI Engineering.",
    "What should I learn first — generators or decorators?",
    "Can you give me a simple decorator example?",
    "What was the first topic I mentioned I was learning Python for?",  
    # ↑ This tests if history is truly working — it should recall "AI Engineering"
]

for user_input in exchanges:
    print(f"YOU   : {user_input}")
    reply = chat(user_input)
    print(f"PyBot : {reply}")
    print(f"[History length: {len(conversation_history)} messages]\n")
    print("─" * 60)


# ── INSPECT THE HISTORY OBJECT ──────────────────────────────────────
print("\n=== Full History Structure ===")
for i, msg in enumerate(conversation_history):
    role = msg.role
    text = msg.parts[0].text[:80].replace('\n', ' ')
    print(f"  [{i}] {role:8} : {text}...")
