import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env
load_dotenv()


class Settings:
    """
    Application Configuration
    """

    # ==========================================
    # Application
    # ==========================================
    APP_NAME = "Autonomous AI Agent"
    APP_VERSION = "1.0.0"

    # ==========================================
    # Paths
    # ==========================================
    BASE_DIR = Path(__file__).resolve().parent.parent.parent

    OUTPUT_FOLDER = BASE_DIR / "app" / "generated_docs"
    OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

    # ==========================================
    # Retry Configuration
    # ==========================================
    MAX_RETRIES = int(os.getenv("MAX_RETRIES", "2"))

    # ==========================================
    # Gemini Configuration (Primary LLM)
    # ==========================================
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

    if not GEMINI_API_KEY:
        raise ValueError(
            "GEMINI_API_KEY is missing. Please add it to your .env file."
        )

    GEMINI_MODEL = os.getenv(
        "GEMINI_MODEL",
        "gemini-2.5-flash"
    )

    # ==========================================
    # Ollama Configuration (Fallback LLM)
    # ==========================================
    OLLAMA_MODEL = os.getenv(
        "OLLAMA_MODEL",
        "llama3.2:3b"
    )

    OLLAMA_HOST = os.getenv(
        "OLLAMA_HOST",
        "http://localhost:11434"
    )


settings = Settings()