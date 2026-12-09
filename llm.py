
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

    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")

    total_start_time = time.perf_counter()

    for attempt in range(max_retries):

        attempt_start_time = time.perf_counter()

        try:

            print("\n================================")
            print(f"Gemini API Attempt: {attempt + 1}")
            print("================================")

            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=question
            )

            attempt_time = (
                time.perf_counter() - attempt_start_time
            )

            total_time = (
                time.perf_counter() - total_start_time
            )

            print("\nGemini API Response Successful!")
            print(f"Attempt Response Time: {attempt_time:.2f} seconds")
            print(f"Total Gemini Time: {total_time:.2f} seconds")

            # Check whether Gemini returned an answer

            if not response.text:

                raise ValueError(
                    "Gemini returned an empty response."
                )

            return response.text

        except errors.ServerError as e:

            attempt_time = (
                time.perf_counter() - attempt_start_time
            )

            print("\nTemporary Gemini Server Error!")
            print(f"Error: {e}")
            print(f"Attempt Duration: {attempt_time:.2f} seconds")

            # Stop after maximum retry attempts

            if attempt == max_retries - 1:

                total_time = (
                    time.perf_counter() - total_start_time
                )

                print("\nMaximum retry attempts reached.")
                print(f"Total Time: {total_time:.2f} seconds")

                raise

            # Exponential backoff

            wait_time = 2 ** (attempt + 1)

            print(
                f"Retry Attempt: {attempt + 1}/{max_retries - 1}"
            )

            print(
                f"Retrying in {wait_time} seconds..."
            )

            time.sleep(wait_time)


