
# Text To Speech Module
from elevenlabs.client import ElevenLabs
from voice.config import (
    ELEVENLABS_API_KEY,
    VOICE_ID,
    MODEL_ID,
)

import os
import uuid

# Create ElevenLabs Client


client = ElevenLabs(
    api_key=ELEVENLABS_API_KEY
)

# Audio Folder

AUDIO_FOLDER = "voice/audio"

os.makedirs(AUDIO_FOLDER, exist_ok=True)

# Generate Speech

def text_to_speech(text):
    """
    Converts text into speech and
    saves it as an MP3 file.

    Returns:
        Path of generated MP3
        OR None if TTS fails.
    """

    try:

        # Reduce credit usage
        text = text[:100]

        filename = f"{uuid.uuid4()}.mp3"

        filepath = os.path.join(
            AUDIO_FOLDER,
            filename
        )

        audio_stream = client.text_to_speech.convert(
            voice_id=VOICE_ID,
            model_id=MODEL_ID,
            text=text
        )

        with open(filepath, "wb") as f:
            for chunk in audio_stream:
                if chunk:
                    f.write(chunk)

        return filepath

    except Exception as e:

        print("\n========== ELEVENLABS ERROR ==========")
        print(type(e).__name__)
        print(e)
        print("======================================\n")

        # Continue interview without audio
        return None