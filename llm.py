
import os
import time

from dotenv import load_dotenv
from google import genai
from google.genai import errors

# ==========================================
# 1. LOAD ENVIRONMENT VARIABLES
# ==========================================

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found in .env")

# ==========================================
# 2. INITIALIZE GEMINI CLIENT
# ==========================================

client = genai.Client(api_key=api_key)

MODEL_NAME = "gemini-3.8-flash"


# ==========================================
# 3. GENERATE ANSWER WITH RETRY LOGIC
# ==========================================

def generate_answer(question, max_retries=3):

    for attempt in range(max_retries):

        try:

            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=question
            )

            # Check whether Gemini returned an answer
            if not response.text:
                raise ValueError("Gemini returned an empty response.")

            return response.text

        except errors.ServerError as e:

            # Stop after maximum retry attempts
            if attempt == max_retries - 1:
                print("Gemini server unavailable after maximum retries.")
                raise

            # Exponential backoff: 2, 4 seconds
            wait_time = 2 ** (attempt + 1)

            print(f"Temporary Gemini server error: {e}")
            print(f"Retry attempt {attempt + 1}/{max_retries - 1}")
            print(f"Retrying in {wait_time} seconds...")

            time.sleep(wait_time)
