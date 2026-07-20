import time

from llm.gemini import ask_gemini
from llm.groq import ask_groq


MAX_RETRIES = 3
RETRY_DELAY = 2   # seconds


def generate_response(prompt):

    start_time = time.time()

    # -----------------------------
    # Try Gemini First
    # -----------------------------
    for attempt in range(1, MAX_RETRIES + 1):

        try:

            print(f"\nTrying Gemini... Attempt {attempt}")

            response = ask_gemini(prompt)

            end_time = time.time()

            print("Gemini Success")
            print(f"Response Time : {end_time - start_time:.2f} seconds")

            return {
                "status": True,
                "model": "Gemini",
                "response": response,
                "attempts": attempt,
                "response_time": round(end_time - start_time, 2)
            }

        except Exception as e:

            print(f"Gemini Failed (Attempt {attempt})")
            print("Reason :", e)

            if attempt < MAX_RETRIES:

                print(f"Retrying in {RETRY_DELAY} seconds...\n")

                time.sleep(RETRY_DELAY)

    # -----------------------------
    # Gemini Completely Failed
    # -----------------------------

    print("\nSwitching to Groq...\n")

    try:

        response = ask_groq(prompt)

        end_time = time.time()

        print("Groq Success")
        print(f"Total Response Time : {end_time - start_time:.2f} seconds")

        return {
            "status": True,
            "model": "Groq",
            "response": response,
            "attempts": MAX_RETRIES,
            "response_time": round(end_time - start_time, 2)
        }

    except Exception as e:

        end_time = time.time()

        print("Groq also Failed")

        return {
            "status": False,
            "model": "None",
            "response": str(e),
            "attempts": MAX_RETRIES,
            "response_time": round(end_time - start_time, 2)
        }