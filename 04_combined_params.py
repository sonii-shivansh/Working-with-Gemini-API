from dotenv import load_dotenv
import os
from google import genai
from google.genai import types

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

prompt = "Give me a one-line tagline for an AI startup."

configs = [
    # Profile name,  temp,  top_p, top_k
    ("Conservative",  0.2,   0.8,   20),
    ("Balanced",      0.7,   0.9,   40),
    ("Creative",      1.2,   1.0,   100),
]

for name, temp, top_p, top_k in configs:
    print(f"\n══ Profile: {name} (temp={temp}, top_p={top_p}, top_k={top_k}) ══")
    for i in range(3):
        response = client.models.generate_content(
            model="gemini-2.5-flash-lite",
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=temp,
                top_p=top_p,
                top_k=top_k,
                max_output_tokens=60
            )
        )
        print(f"  Run {i+1}: {response.text.strip()}")