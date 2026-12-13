"""Build the vector store: python scripts/ingest.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from carecrew.rag import ingest  # noqa: E402

print(f"Ingested {ingest()} chunks.")
