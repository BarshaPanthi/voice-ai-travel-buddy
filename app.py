"""
app.py - Travel Buddy Voice AI — Main Application
Pipeline: Microphone/File → ASR → LLM → TTS → Speaker/File

Usage:
  python app.py                     # Record from mic (5 seconds)
  python app.py --file my_audio.wav # Use existing audio file
  python app.py --duration 10       # Record for 10 seconds
  python app.py --no-play           # Save response but don't play it
"""

import os
import sys
import argparse
from dotenv import load_dotenv

# Load API keys from .env file FIRST before importing modules
load_dotenv()

from audio_utils import record_audio, play_audio, save_audio
from asr import transcribe_audio
from llm import generate_response
from tts import text_to_speech

# ─── Paths ──────────────────────────────────────────────────────────────────
RECORDING_PATH = "output/recording.wav"
RESPONSE_AUDIO_PATH = "output/response.mp3"


def run_pipeline(audio_source: str = None, duration: int = 5, play: bool = True):
    """
    Execute the full Voice AI pipeline end-to-end.

    Step 1: Get audio (record or load file)
    Step 2: ASR  — audio → text
    Step 3: LLM  — text  → response text
    Step 4: TTS  — response text → audio
    Step 5: Play or save the response audio
    """

    print("\n🌍 Travel Buddy Voice AI — Marco is ready!\n")
    print("=" * 50)

    # ── STEP 1: Audio Input ──────────────────────────────
    if audio_source:
        print(f"[App] Loading audio from file: {audio_source}")
        audio_path = audio_source
    else:
        audio_path = record_audio(duration=duration, output_path=RECORDING_PATH)

    # ── STEP 2: ASR (Speech → Text) ─────────────────────
    print("\n[App] Step 2: Transcribing speech...")
    transcript = transcribe_audio(audio_path)

    if not transcript.strip():
        print("[App] ⚠️  No speech detected. Try again.")
        return

    # ── STEP 3: LLM (Text → Response) ───────────────────
    print("\n[App] Step 3: Generating Marco's response...")
    response_text, _ = generate_response(transcript)

    # ── STEP 4: TTS (Response → Audio) ──────────────────
    print("\n[App] Step 4: Converting response to speech...")
    response_audio = text_to_speech(response_text, output_path=RESPONSE_AUDIO_PATH)

    # ── STEP 5: Play or Save ─────────────────────────────
    if play:
        print("\n[App] Step 5: Playing Marco's reply...")
        play_audio(response_audio)
    else:
        print(f"\n[App] Step 5: Response saved to {response_audio} (playback skipped)")

    print("\n" + "=" * 50)
    print(f"✅ Done!\n  You said : {transcript}")
    print(f"  Marco said: {response_text}\n")


def main():
    parser = argparse.ArgumentParser(description="Travel Buddy Voice AI")
    parser.add_argument("--file", type=str, help="Path to an existing audio file")
    parser.add_argument("--duration", type=int, default=5, help="Recording duration (seconds)")
    parser.add_argument("--no-play", action="store_true", help="Skip audio playback")
    args = parser.parse_args()

    run_pipeline(
        audio_source=args.file,
        duration=args.duration,
        play=not args.no_play
    )


if __name__ == "__main__":
    main()
