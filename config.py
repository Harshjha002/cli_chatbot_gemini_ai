import os
from dotenv import load_dotenv

load_dotenv()

PROVIDER = os.getenv("LLM_PROVIDER", "gemini")

SYSTEM_PROMPT = os.getenv(
    "SYSTEM_PROMPT",
    "You are a helpful AI assistant."
)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash-lite")

OLLAMA_BASE_URL = os.getenv(
    "OLLAMA_BASE_URL",
    "http://localhost:11434"
)

OLLAMA_MODEL = os.getenv(
    "OLLAMA_MODEL",
    "mistral:latest"
)

# print("DEBUG .env GEMINI_MODEL:", os.getenv("GEMINI_MODEL"))
# print("DEBUG CONFIG GEMINI_MODEL:", GEMINI_MODEL)
# print("DEBUG ENV FILE:", os.path.abspath(".env"))