# 🌍 Travel Buddy Voice AI - Marco

A voice-powered AI travel companion. Speak your travel question → Marco listens, thinks, and talks back!

---

## 📐 Architecture (The Pipeline)

```
🎙️  Microphone / Audio File
        ↓
  [ asr.py ]   — Whisper ASR: audio → text
        ↓
  [ llm.py ]   — Claude LLM: text → travel advice
        ↓
  [ tts.py ]   — OpenAI TTS: text → speech audio
        ↓
  🔊  Speaker / Saved MP3
```

---

## 🗂️ File Structure

```
voice-ai-travel-buddy/
├── app.py           # Main pipeline — ties all modules together
├── asr.py           # ASR: records/loads audio, sends to Whisper
├── llm.py           # LLM: sends transcript to Claude, gets response
├── tts.py           # TTS: converts text to MP3 via OpenAI TTS
├── audio_utils.py   # Records from mic, plays audio, saves files
├── requirements.txt # All Python dependencies
├── .env.example     # Template for API keys (copy → .env)
└── README.md        # You're reading it!
```

---

## 🔧 Setup

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/voice-ai-travel-buddy.git
cd voice-ai-travel-buddy
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

> **macOS users**: You may also need `brew install portaudio` for microphone support.

### 3. Add your API keys
```bash
cp .env.example .env
# Edit .env and add your real keys
```

You need:
- `OPENAI_API_KEY` — for Whisper ASR + TTS ([get one here](https://platform.openai.com))
- `ANTHROPIC_API_KEY` — for Claude LLM ([get one here](https://console.anthropic.com))

---

## 🚀 Usage

### Record from microphone (default 5 seconds)
```bash
python app.py
```

### Use an existing audio file
```bash
python app.py --file my_question.wav
```

### Record for longer
```bash
python app.py --duration 10
```

### Save response without playing it
```bash
python app.py --no-play
```

---

## 💡 Concepts Covered

| Concept | Where | What it does |
|--------|-------|--------------|
| **ASR** (Automatic Speech Recognition) | `asr.py` | Converts spoken words to text using OpenAI Whisper |
| **LLM** (Large Language Model) | `llm.py` | Generates intelligent responses using Anthropic Claude |
| **TTS** (Text-to-Speech) | `tts.py` | Converts response text to natural speech audio |
| **Audio I/O** | `audio_utils.py` | Microphone recording + speaker playback using sounddevice |
| **Pipeline Orchestration** | `app.py` | Connects all modules in the right order |
| **Environment Variables** | `.env` | Securely stores API keys, never hardcoded |
| **Multi-turn Conversation** | `llm.py` | Conversation history passed to LLM each turn |

---

## 🗣️ Example Interaction

```
You say:  "What should I eat in Bangkok?"

Marco:    "Bangkok is a street food paradise — don't miss pad thai 
           from a street cart near Khao San Road, or try boat noodles 
           at the floating markets. Avoid tourist-priced restaurants 
           near major temples!"
```

---

## 📦 Dependencies Explained

- **`openai`** — Whisper API (ASR) + TTS API
- **`anthropic`** — Claude API (LLM)  
- **`sounddevice`** — Microphone recording & audio playback
- **`soundfile`** — Reading/writing audio files
- **`numpy`** — Handling raw audio data arrays
- **`python-dotenv`** — Loading `.env` API keys safely

---

## ⚠️ Notes

- The `.env` file is in `.gitignore` — **never commit your API keys**
- Generated audio files are saved to `output/` (also gitignored)
- Marco uses `claude-opus-4-5` for smart responses and `whisper-1` + `tts-1` for voice
