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

# ── READING THE RESPONSE ───────────────────────────────────────────
# The response object has many fields — .text is the shortcut to the text
print(response.text)