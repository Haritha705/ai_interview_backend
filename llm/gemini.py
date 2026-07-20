import google.generativeai as genai

from config import GEMINI_API_KEY


# ---------------------------------------
# Configure Gemini
# ---------------------------------------

genai.configure(api_key=GEMINI_API_KEY)


# ---------------------------------------
# Load Gemini Model
# ---------------------------------------

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)


# ---------------------------------------
# Gemini Function
# ---------------------------------------

def ask_gemini(prompt: str):

    """
    Generates response using Gemini with Streaming.
    Returns complete response.
    """

    try:

        response = model.generate_content(

            prompt,

            stream=True

        )

        final_response = ""

        print("\n========== Gemini Streaming ==========\n")

        for chunk in response:

            if hasattr(chunk, "text") and chunk.text:

                print(chunk.text, end="", flush=True)

                final_response += chunk.text

        print("\n\n========== Stream Completed ==========\n")

        return final_response

    except Exception as e:

        raise Exception(
            f"Gemini Error : {str(e)}"
        )


# ---------------------------------------
# Testing
# ---------------------------------------

if __name__ == "__main__":

    prompt = input("Enter Prompt : ")

    answer = ask_gemini(prompt)

    print("\n\nFinal Response:\n")

    print(answer)