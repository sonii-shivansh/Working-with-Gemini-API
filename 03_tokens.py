from dotenv import load_dotenv
import os
from google import genai
from google.genai import Client, types

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

prompt = "Explain how neural networks work in 1 sentence"

token_limit = [20, 100, 500]

for limit in token_limit:
    response = client.models.generate_content(
        model="gemini-2.5-flash-lite",
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=0.3,
            max_output_tokens=limit
        )
    )

    print(f"\n── max_output_tokens={limit} ──────────────")
    # print(response.candidates[0].content.parts[0].text)
    print(response.text)
    print(f"[finish_reason: {response.candidates[0].finish_reason}]")