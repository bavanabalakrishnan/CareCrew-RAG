import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data" / "diagnostics"
CHROMA_DIR = os.getenv("CHROMA_DIR", str(ROOT / "chroma_db"))
LLM_MODEL = os.getenv("LLM_MODEL", "gpt-4o-mini")

DISCLAIMER = (
    "This tool gives general information only and is NOT a substitute for "
    "professional medical advice, diagnosis or treatment. Consult a qualified "
    "doctor, and seek emergency care for severe or urgent symptoms."
)
