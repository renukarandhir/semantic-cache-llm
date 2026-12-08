
import os
import time

from dotenv import load_dotenv
from google import genai
from google.genai import errors

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found in .env")

client = genai.Client(api_key=api_key)

MODEL_NAME = "gemini-3.8-flash"


def generate_answer(question, max_retries=3):

    for attempt in range(max_retries):

        try:
            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=question
            )

            return response.text

        except errors.ServerError as e:

            if attempt == max_retries - 1:
                raise

            wait_time = 2 ** attempt

            print(f"Temporary server error: {e}")
            print(f"Retrying in {wait_time} seconds...")

            time.sleep(wait_time)
