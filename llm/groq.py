from groq import Groq

from config import GROQ_API_KEY


# ---------------------------------------
# Configure Groq
# ---------------------------------------

client = Groq(

    api_key=GROQ_API_KEY

)


# ---------------------------------------
# Groq Function
# ---------------------------------------

def ask_groq(prompt: str):

    """
    Generates response using Groq with Streaming.
    Returns complete response.
    """

    try:

        completion = client.chat.completions.create(

            model="llama-3.3-70b-versatile",

            messages=[

                {
                    "role": "user",
                    "content": prompt
                }

            ],

            stream=True

        )

        final_response = ""

        print("\n========== Groq Streaming ==========\n")

        for chunk in completion:

            if chunk.choices:

                delta = chunk.choices[0].delta

                if delta.content:

                    print(delta.content, end="", flush=True)

                    final_response += delta.content

        print("\n\n========== Stream Completed ==========\n")

        return final_response

    except Exception as e:

        raise Exception(
            f"Groq Error : {str(e)}"
        )


# ---------------------------------------
# Testing
# ---------------------------------------

if __name__ == "__main__":

    prompt = input("Enter Prompt : ")

    answer = ask_groq(prompt)

    print("\n\nFinal Response:\n")

    print(answer)