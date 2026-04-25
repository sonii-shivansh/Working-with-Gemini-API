
# Working with Gemini API

A practical, step-by-step guide to mastering the Gemini API using the modern `google-genai` Python SDK. This repository serves as a foundational learning path for building Generative AI applications, agentic systems, and AI-powered SaaS products. 

It breaks down core concepts starting from a basic API connection all the way to complex multi-turn chatbot conversations.

## 🚀 Prerequisites

Before running the scripts, ensure you have:
* Python 3.9+ installed
* An API Key from [Google AI Studio](https://aistudio.google.com/)

## 🛠️ Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone <your-repo-url>
   cd Working-with-Gemini-API
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install the required dependencies:**
   ```bash
   pip install google-genai python-dotenv
   ```

4. **Configure your environment variables:**
   Create a `.env` file in the root directory and add your Gemini API key:
   ```env
   GEMINI_API_KEY=your_actual_api_key_here
   ```
   *(Note: The `.env` file is included in the `.gitignore` to ensure your API keys are never accidentally committed to version control.)*

## 📂 Repository Structure & Learning Path

The scripts in this repository are numbered sequentially to guide you through the core capabilities of the Gemini API.

* **`01_first_call.py`**: The "Hello World" of the Gemini API. Demonstrates how to initialize the client and make a basic content generation request using the `gemini-3-flash-preview` model.
* **`01b_inspect_response.py`**: A deep dive into the response object. Learn how to extract the generated text, view multiple candidates, check the `finish_reason` (e.g., STOP, MAX_TOKENS, SAFETY), and monitor token usage for cost tracking.
* **`02_temperature.py`**: Explores the `temperature` parameter using `GenerateContentConfig`. Understand how to control the model's creativity and randomness.
* **`03_tokens.py`**: Demonstrates the impact of the `max_output_tokens` limit on model responses and how to handle cut-off outputs.
* **`04_combined_params.py`**: Combines `temperature`, `top_p`, `top_k`, and token limits to create custom generation profiles (Conservative, Balanced, Creative). 
* **`05_roles_basics.py`**: Introduces `system_instruction`—the "director" of the prompt. Learn how to govern the model's behavior and assign it a specific persona (e.g., a Senior Java Developer).
* **`06_roles_multiturn.py`**: Simulates a chatbot under the hood. Demonstrates how to build and maintain an active context window by passing a list of `types.Content` objects to simulate a multi-turn conversation.

## 🧠 Key Concepts Covered

* **`genai.Client`**: Establishing the main connection to the API.
* **`GenerateContentConfig`**: Passing detailed execution parameters to the model.
* **Context Windows**: Passing conversation history back to the model so it can maintain memory of previous interactions.
* **Token Management**: Tracking input and output tokens to optimize costs and performance.
