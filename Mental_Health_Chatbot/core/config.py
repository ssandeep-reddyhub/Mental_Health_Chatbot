import os
from pathlib import Path
from dotenv import load_dotenv

# Loads variables from a .env file (in the project root) into the
# process environment. If the .env file doesn't exist, this simply
# does nothing (no error) - useful for production environments where
# real OS env vars are set instead.
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")
API_KEY = os.getenv("GROQ_API_KEY", "")
MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")

if not API_KEY:
    raise ValueError(
        "GROQ_API_KEY is not set. Please create a .env file in your "
        "project root (see .env) with:\n\n"
        "    GROQ_API_KEY=your_actual_groq_api_key_here\n"
    )
