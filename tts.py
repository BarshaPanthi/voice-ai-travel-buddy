"""
tts.py - Text-to-Speech (TTS) Module
Converts text → spoken audio using OpenAI TTS API
"""

import os
from pathlib import Path
from openai import OpenAI

def text_to_speech(text: str, output_path: str = "output/response.mp3") -> str:
    """
    Convert text to an MP3 audio file using OpenAI TTS.

    Args:
        text: The text to speak aloud
        output_path: Where to save the generated audio file

    Returns:
        Path to the saved audio file
    """
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    # Make sure the output folder exists
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)

    response = client.audio.speech.create(
        model="tts-1",          # tts-1 = fast; tts-1-hd = higher quality
        voice="echo",           # Voices: alloy, echo, fable, onyx, nova, shimmer
        input=text
    )

    # Stream the audio bytes directly to a file
    response.stream_to_file(output_path)
    print(f"[TTS] Audio saved to: {output_path}")
    return output_path
