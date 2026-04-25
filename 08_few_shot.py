# 08_few_shot.py

from dotenv import load_dotenv
import os
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# We want the model to classify customer messages as:
# COMPLAINT, QUESTION, COMPLIMENT, or REFUND_REQUEST
# Instead of describing this — we SHOW it examples

few_shot_system = """
You are a customer message classifier.
Classify each message into one of: COMPLAINT, QUESTION, COMPLIMENT, REFUND_REQUEST

Examples:

Message: "This product broke after 2 days, terrible quality!"
Category: COMPLAINT

Message: "Do you ship to Bangalore?"
Category: QUESTION

Message: "Your support team was amazing, helped me so fast!"
Category: COMPLIMENT

Message: "I want my money back for order #1234"
Category: REFUND_REQUEST

Message: "The item arrived damaged and I need a replacement or refund"
Category: REFUND_REQUEST

Now classify the following message. 
Respond with ONLY the category label. Nothing else.
"""

test_messages = [
    "When will my order arrive?",
    "This is the worst product I've ever bought",
    "I love how easy this was to set up!",
    "I'd like to return this and get a refund please",
]

print("=== Few-Shot Classification ===")
for msg in test_messages:
    result = client.models.generate_content(
        model="gemini-2.5-flash-lite",
        contents=msg,
        config=types.GenerateContentConfig(
            system_instruction=few_shot_system,
            temperature=0.0,   # 0 temp for classification — we want deterministic output
            max_output_tokens=10
        )
    )
    print(f"  '{msg}'")
    print(f"   → {result.text.strip()}\n")