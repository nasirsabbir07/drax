import os
from pathlib import Path

from dotenv import load_dotenv

# Load environment variables
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

# General App Settings
APP_NAME = os.getenv("APP_NAME", "drax")
DEBUG = os.getenv("DEBUG", "true").lower() == "true"

# Paths
DATA_DIR = BASE_DIR / "data"  # temp files, audio, logs
LOGS_DIR = BASE_DIR / "logs"  # interaction logs
MODELS_DIR = Path(os.getenv("MODELS_DIR", "E:/Github/nasir/LLM_Models"))  # LLM model storage

# Audio Settings
MIC_RATE = int(os.getenv("MIC_RATE", 16000))  # sample rate for recording
MIC_CHANNELS = int(os.getenv("MIC_CHANNELS", 1))
TTS_RATE = int(os.getenv("TTS_RATE", 180))  # pyttsx3 speech rate

# LLM Settings
LLM_MODEL = os.getenv("LLM_MODEL", "mistral")
OLLAMA_PATH = os.getenv("OLLAMA_PATH", "C:/Users/ASUS/AppData/Local/Programs/Ollama/ollama.exe")

# Wake Word / Hotkey
WAKE_WORD = os.getenv("WAKE_WORD", "jarvis")

# Ensure directories exist
for directory in [DATA_DIR, LOGS_DIR, MODELS_DIR]:
    directory.mkdir(parents=True, exist_ok=True)
