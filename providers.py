import config

import requests
from google import genai

# for chatgpt
# from openai import OpenAi



# for chatgpt
def ask_openai():
    pass


# for gemini(i have the key)
def ask_gemini(message):
    """Send one message to Gemini and return the answer as text"""
    client = genai.Client(api_key = config.GEMINI_API_KEY )

    response = client.models.generate_content(
        model = config.GEMINI_MODEL,
        contents = message,
        config = {"system_instruction": config.SYSTEM_PROMPT},
    )

    return response.text

# for ollama
def ask_ollama(message):
    """Send one message to a model running locally in Ollama"""
    try:
        response = requests.post(
                config.OLLAMA_BASE_URL+"/api/chat",
                json={
                    "model": config.OLLAMA_MODEL,
                    "messages":[
                        {"role":"system", "content":config.SYSTEM_PROMPT},
                        {"role":"user","content":message}
                    ],
                    "stream": False,
                },
                timeout=120,
            )
    except requests.exceptions.ConnectionError:
        raise RuntimeError(
            "cant reach ollama"
        )
    
    response.raise_for_status()
    return response.json()["message"]["content"]
    