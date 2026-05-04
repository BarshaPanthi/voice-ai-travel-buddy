"""
asr.py - Automatic Speech Recognition (ASR) Module
Converts audio (microphone or file) → text using OpenAI Whisper API
"""

import os
from openai import OpenAI  # OpenAI SDK also connects to Whisper

def transcribe_audio(audio_path: str) -> str:
    """
    Send an audio file to Whisper ASR and return the transcribed text.

    Args:
        audio_path: Path to the .wav or .mp3 file to transcribe

    Returns:
        Transcribed text as a string
    """
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    with open(audio_path, "rb") as audio_file:
        response = client.audio.transcriptions.create(
            model="whisper-1",        # OpenAI's Whisper model
            file=audio_file,
            language="en"             # Force English; remove for auto-detect
        )

    transcript = response.text
    print(f"[ASR] Transcribed: {transcript}")
    return transcript
