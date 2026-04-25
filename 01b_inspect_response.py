from dotenv import load_dotenv   # loads variables from .env file
import os                        # to read environment variables
from google import genai         # Gemini SDK

# Load the .env file so os.environ can see our API key
load_dotenv()

# Read the key from environment
api_key = os.getenv("GEMINI_API_KEY")

# Create the client — this is your "connection" to Gemini's API
# Think of it like creating a database connection in Spring Boot
client = genai.Client(api_key=api_key)


response = client.models.generate_content(
    model="gemini-3-flash-preview",
    contents="Explain what a REST API is in 3 sentences."
)

# Let's explore what the response object actually contains:

print("=== THE TEXT (what you usually want) ===")
print(response.text)

print("\n=== CANDIDATES (can be multiple responses!) ===")
# The model can generate multiple candidate responses
# By default you get 1, but you can request more
for i, candidate in enumerate(response.candidates):
    print(f"Candidate {i}: {candidate.content.parts[0].text[:100]}...")

print("\n=== FINISH REASON (why did the model stop?) ===")
# STOP = completed naturally
# MAX_TOKENS = hit the token limit (response was cut off!)
# SAFETY = content filter triggered
print(response.candidates[0].finish_reason)

print("\n=== TOKEN USAGE (this is what costs money!) ===")
print(f"Input tokens  (your prompt)   : {response.usage_metadata.prompt_token_count}")
print(f"Output tokens (model response): {response.usage_metadata.candidates_token_count}")
print(f"Total tokens                  : {response.usage_metadata.total_token_count}")