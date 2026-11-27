import config
from providers import ask_gemini, ask_ollama
import traceback


def model_name():
    if config.PROVIDER == "gemini":
        return config.GEMINI_MODEL

    elif config.PROVIDER == "ollama":
        return config.OLLAMA_MODEL

    return "Unknown model"


def check_setup():
    if config.PROVIDER == "gemini":
        return bool(config.GEMINI_API_KEY and config.GEMINI_MODEL)

    elif config.PROVIDER == "ollama":
        return bool(config.OLLAMA_BASE_URL and config.OLLAMA_MODEL)

    return False


def ask_llm(message):
    if config.PROVIDER == "gemini":
        return ask_gemini(message)

    elif config.PROVIDER == "ollama":
        return ask_ollama(message)

    raise RuntimeError(f"Unsupported provider: {config.PROVIDER}")


def main():
    if not check_setup():
        print("Error: Setup is incomplete or provider is invalid.")
        return

    print("=" * 40)
    print("Simple GenAI CLI Chatbot")
    print("=" * 40)
    print("\nProvider:", config.PROVIDER)
    print("Model:", model_name())

    while True:
        try:
            message = input("\nYou: ").strip()

        except KeyboardInterrupt:
            print("\nBye Bye!!")
            break

        if message.lower() in ("exit", "exit()", "stop", "stop()"):
            print("Bye Bye!!")
            break

        if not message:
            continue

        try:
            response = ask_llm(message)
            print(f"\nAssistant: {response}")

        except Exception:
            print("\n--- ACTUAL ERROR TRACEBACK ---")
            traceback.print_exc()
            print("--- END TRACEBACK ---")


if __name__ == "__main__":
    main()