"""
audio_utils.py - Audio Utilities Module
Handles: recording from microphone, playing audio, saving files
"""

import os
import wave
import time
import tempfile
import threading
import sounddevice as sd
import soundfile as sf
import numpy as np
from pathlib import Path

# Recording settings
SAMPLE_RATE = 16000    # 16kHz — ideal for Whisper ASR
CHANNELS = 1           # Mono microphone
DTYPE = "int16"        # 16-bit audio


def record_audio(duration: int = 5, output_path: str = "output/recording.wav") -> str:
    """
    Record audio from the default microphone for a fixed duration.

    Args:
        duration: How many seconds to record
        output_path: Where to save the .wav file

    Returns:
        Path to saved .wav file
    """
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)

    print(f"[Audio] 🎙️  Recording for {duration} seconds... Speak now!")
    frames = sd.rec(
        int(duration * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=CHANNELS,
        dtype=DTYPE
    )
    sd.wait()  # Block until recording finishes
    print("[Audio] ✅ Recording complete.")

    # Save as .wav
    with wave.open(output_path, "w") as wf:
        wf.setnchannels(CHANNELS)
        wf.setsampwidth(2)           # 2 bytes = 16-bit
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(frames.tobytes())

    print(f"[Audio] Saved to: {output_path}")
    return output_path


def play_audio(file_path: str) -> None:
    """
    Play a .wav or .mp3 audio file through the default speakers.

    Args:
        file_path: Path to the audio file to play
    """
    print(f"[Audio] 🔊 Playing: {file_path}")
    data, samplerate = sf.read(file_path)
    sd.play(data, samplerate)
    sd.wait()  # Block until playback finishes
    print("[Audio] ✅ Playback done.")


def save_audio(source_path: str, dest_path: str) -> str:
    """
    Copy an audio file to a new location (e.g., to archive responses).

    Args:
        source_path: Original file path
        dest_path: Destination file path

    Returns:
        dest_path
    """
    import shutil
    Path(dest_path).parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source_path, dest_path)
    print(f"[Audio] Saved copy to: {dest_path}")
    return dest_path
