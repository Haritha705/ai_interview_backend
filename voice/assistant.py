import config
from litellm import completion

from voice.stt import speech_to_text
from voice.tts import text_to_speech


class VoiceAssistant:

    async def converse(self, audio_path: str):

        # STEP 1
        transcript = await speech_to_text(audio_path)

        # STEP 2
        response = completion(
            model="gemini/gemini-2.5-flash",
            messages=[
                {
                    "role": "system",
                    "content": """
You are a professional AI Interviewer.

Be polite.

Ask interview questions.

Give short feedback.

Never answer unrelated questions.
"""
                },
                {
                    "role": "user",
                    "content": transcript
                }
            ]
        )

        ai_text = response.choices[0].message.content

        # STEP 3
        audio_output = "data/audio_output/reply.mp3"

        await text_to_speech(ai_text, audio_output)

        return {
            "transcript": transcript,
            "response": ai_text,
            "audio": audio_output
        }