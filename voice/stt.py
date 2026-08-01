from groq import Groq
import tempfile
import os

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def speech_to_text(audio_bytes):

    with tempfile.NamedTemporaryFile(
        suffix=".webm",
        delete=False
    ) as f:

        f.write(audio_bytes)
        temp_file = f.name

    with open(temp_file, "rb") as audio_file:

        transcript = client.audio.transcriptions.create(
            file=audio_file,
            model="whisper-large-v3",
            response_format="text"
        )

    os.remove(temp_file)

    return transcript