from dotenv import load_dotenv
import os
from google import genai
from google.genai import types
import time

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

# Create a chat session — the SDK manages history internally
chat_session = client.chats.create(
    model="gemini-2.5-flash-lite",
    config=types.GenerateContentConfig(
        system_instruction="""
        You are a DevOps assistant named DevBot.
        You specialize in Docker and Kubernetes.
        You give practical, command-focused answers.
        Always show exact commands when relevant.
        """,
        temperature=0.3,
        max_output_tokens=400
    )
)

print("=== Chat Session Demo ===\n")

# Now just call .send_message() — history is handled automatically
questions = [
    "How do I check running Docker containers?",
    "What command did you first give me in this conversation?",
    # ↑ Again testing memory — it should recall 'docker ps'
]

for question in questions:
    print(f"YOU    : {question}")

    try:

        response = chat_session.send_message(question)
        print(f"DevBot : {response.text}")
    except Exception as e:
        print(f"Error: {e}")
        time.sleep(10) # Wait longer if an error occurs
        continue

    # You can inspect the managed history anytime
    
    print(f"[Session history: {len(chat_session.get_history())} messages]\n")
    print("─" * 60)

    # Add the delay at the end of each loop iteration
    print("Waiting 4 seconds to respect rate limits...")
    time.sleep(4) 

