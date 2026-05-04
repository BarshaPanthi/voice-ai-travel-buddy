"""
llm.py - using OpenAI GPT instead of Claude (one key only)
"""
import os
from openai import OpenAI

SYSTEM_PROMPT = """You are Marco, a friendly AI travel buddy.
Help with food, safety, local tips, and hidden gems.
Keep replies to 2-3 sentences — they will be spoken aloud."""

def generate_response(user_text: str, conversation_history: list = None) -> tuple:
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    messages += conversation_history or []
    messages.append({"role": "user", "content": user_text})

    response = client.chat.completions.create(
        model="gpt-4o-mini",   
        max_tokens=300,
        messages=messages
    )

    reply = response.choices[0].message.content
    conversation_history = conversation_history or []
    conversation_history.append({"role": "user", "content": user_text})
    conversation_history.append({"role": "assistant", "content": reply})
    return reply, conversation_history