# import requests
# import os

# OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# def call_llm(prompt: str, model: str):
#     r = requests.post(
#         "https://api.openai.com/v1/chat/completions",
#         headers={
#             "Authorization": f"Bearer {OPENAI_API_KEY}",
#             "Content-Type": "application/json"
#         },
#         json={
#             "model": model,
#             "messages": [{"role": "user", "content": prompt}],
#             "temperature": 0.7
#         },
#         timeout=60
#     )
#     r.raise_for_status()
#     return r.json()["choices"][0]["message"]["content"]


# def generate_script(idea: str, model: str, minutes: int):
#     prompt = f"""
# Create a {minutes}-minute high-retention faceless YouTube script.

# Topic: {idea}

# Rules:
# - Strong hook
# - Simple language
# - Storytelling
# - No emojis
# - No headings
# - Natural narration
# """
#     return call_llm(prompt, model)


# def generate_description(script: str, model: str):
#     prompt = f"""
# Create:
# 1. SEO optimized YouTube description
# 2. 5 hashtags
# 3. Pinned comment text

# Script:
# {script[:2500]}
# """
#     return call_llm(prompt, model)

import os
from google import genai
import dotenv

dotenv.load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise EnvironmentError("GEMINI_API_KEY not set")

client = genai.Client(api_key=GEMINI_API_KEY)


def call_llm(prompt: str, model: str):
    response = client.models.generate_content(
        model=model,
        contents=prompt,
        config={
            "temperature": 0.7,
            "max_output_tokens": 4096
        }
    )
    return response.text


def generate_script(idea: str, model: str, minutes: int):
    prompt = f"""
Create a {minutes}-minute high-retention faceless YouTube narration script.

Topic: {idea}

Rules:
- Strong hook in first 5 seconds
- Simple spoken English
- Storytelling tone
- No emojis
- No headings
- No disclaimers
- Sound natural when read aloud
"""
    return call_llm(prompt, model)


def generate_description(script: str, model: str):
    prompt = f"""
Create:
1. SEO-optimized YouTube description (first 2 lines keyword-rich)
2. 5 hashtags
3. One pinned comment

Script:
{script[:2500]}
"""
    return call_llm(prompt, model)
