# ===========================
# Voice Configuration
# ===========================

import os
from dotenv import load_dotenv

load_dotenv()

# ElevenLabs API Key
ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY")

# Default Voice
VOICE_ID = "8B4NaVbxLb8XjIpxTfC9"

# Latest multilingual model
MODEL_ID = "eleven_multilingual_v2"